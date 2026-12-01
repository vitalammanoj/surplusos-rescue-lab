from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .demo_data import demo_bundle
from .ledger import InMemoryLedger
from .models import CreateLotRequest, DonationLot, PlanRequest, ScheduleIIRequest
from .optimizer import create_plan
from .policy import evaluate_lot
from .schedule_ii import build_schedule_ii_record

app = FastAPI(
    title="SurplusOS API",
    version="0.1.0",
    description="Evidence-first, policy-aware surplus-food triage and allocation demo. Not a food-safety certification tool.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

LOTS: dict[str, DonationLot] = {}
LEDGER = InMemoryLedger()


@app.get("/health")
def health():
    return {"status": "ok", "service": "surplusos-api", "version": "0.1.0"}


@app.get("/api/demo/{scenario}")
def get_demo(scenario: str):
    if scenario not in {"normal", "missing_evidence", "unsafe_declared", "urgent"}:
        raise HTTPException(status_code=404, detail="Unknown demo scenario")
    return demo_bundle(scenario)


@app.post("/api/lots")
def create_lot(request: CreateLotRequest):
    if request.lot.id in LOTS:
        raise HTTPException(status_code=409, detail="Lot ID already exists")
    LOTS[request.lot.id] = request.lot
    LEDGER.append(request.lot.id, "LOT_CREATED", request.actor, {"food_name": request.lot.food_name, "quantity": request.lot.quantity})
    return {"lot": request.lot, "ledger_event": LEDGER.events[-1]}


@app.get("/api/lots")
def list_lots():
    return list(LOTS.values())


@app.post("/api/lots/{lot_id}/evaluate")
def evaluate_lot_endpoint(lot_id: str):
    lot = LOTS.get(lot_id)
    if lot is None:
        raise HTTPException(status_code=404, detail="Lot not found")
    evaluation = evaluate_lot(lot)
    LEDGER.append(lot_id, "POLICY_EVALUATED", "policy-engine", evaluation.model_dump(mode="json"))
    return evaluation


@app.post("/api/plan")
def plan(request: PlanRequest):
    response = create_plan(request)
    LEDGER.append("PLAN", "PLAN_GENERATED", "dispatch-engine", {
        "algorithm": response.algorithm,
        "solver_status": response.solver_status,
        "total_allocated": response.total_allocated,
        "total_unallocated": response.total_unallocated,
        "allocation_count": len(response.allocations),
    })
    for allocation in response.allocations:
        LEDGER.append(allocation.lot_id, "ALLOCATION_PROPOSED", "dispatch-engine", allocation.model_dump(mode="json"))
    return response


@app.get("/api/ledger")
def ledger_events():
    return LEDGER.events


@app.get("/api/ledger/verify")
def verify_ledger():
    return LEDGER.verify()


@app.post("/api/demo/reset/{scenario}")
def reset_demo(scenario: str):
    if scenario not in {"normal", "missing_evidence", "unsafe_declared", "urgent"}:
        raise HTTPException(status_code=404, detail="Unknown demo scenario")
    bundle = demo_bundle(scenario)
    LOTS.clear()
    LOTS.update({lot.id: lot for lot in bundle["donations"]})
    LEDGER.append("DEMO", "SCENARIO_RESET", "demo-controller", {"scenario": scenario})
    evaluations = [evaluate_lot(lot, bundle["now"]) for lot in bundle["donations"]]
    return {**bundle, "evaluations": evaluations, "notice": "All records are SIMULATED DEMO DATA."}


@app.post("/api/demo/plan/{scenario}")
def run_demo_plan(scenario: str):
    if scenario not in {"normal", "missing_evidence", "unsafe_declared", "urgent"}:
        raise HTTPException(status_code=404, detail="Unknown demo scenario")
    bundle = demo_bundle(scenario)
    request = PlanRequest(**bundle)
    response = create_plan(request)
    LEDGER.append("DEMO_PLAN", "DEMO_PLAN_GENERATED", "demo-controller", {
        "scenario": scenario,
        "algorithm": response.algorithm,
        "solver_status": response.solver_status,
        "total_allocated": response.total_allocated,
    })
    return {"notice": "SIMULATED DEMO DATA", "plan": response}


@app.post("/api/schedule2/draft")
def schedule_ii_draft(request: ScheduleIIRequest):
    record = build_schedule_ii_record(
        request.lot, request.recipient, request.quantity_distributed, request.distribution_date
    )
    LEDGER.append(request.lot.id, "SCHEDULE_II_DRAFT_CREATED", "coordinator", record)
    return record


@app.get("/api/lots/{lot_id}/receipt")
def get_decision_receipt(lot_id: str):
    lot = LOTS.get(lot_id)
    if lot is None:
        raise HTTPException(status_code=404, detail="Lot not found")
    evaluation = evaluate_lot(lot)
    related_events = [event for event in LEDGER.events if event.entity_id == lot_id]
    return {
        "receipt_type": "SURPLUS_DECISION_RECEIPT_DRAFT",
        "lot": lot.model_dump(mode="json"),
        "policy_evaluation": evaluation.model_dump(mode="json"),
        "events": [event.model_dump(mode="json") for event in related_events],
        "ledger_verification": LEDGER.verify(),
        "disclaimer": "Decision-support record only. It is not a food-safety certificate or legal compliance approval.",
    }
