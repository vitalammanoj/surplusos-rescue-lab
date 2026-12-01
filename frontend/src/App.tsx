import { useEffect, useMemo, useState } from 'react';

type Scenario = 'normal' | 'missing_evidence' | 'unsafe_declared' | 'urgent';
type PolicyStatus = 'eligible' | 'needs_information' | 'blocked';

type RuleResult = {
  rule_id: string;
  outcome: 'pass' | 'needs_information' | 'fail';
  message: string;
  legal_reference: string;
};

type PolicyEvaluation = {
  lot_id: string;
  status: PolicyStatus;
  policy_pack: string;
  policy_version: string;
  results: RuleResult[];
};

type Allocation = {
  lot_id: string;
  recipient_id: string;
  recipient_name: string;
  vehicle_id: string;
  vehicle_name: string;
  quantity: number;
  estimated_minutes: number;
  estimated_arrival: string;
  explanation: string;
  score_breakdown: Record<string, number | string>;
};

type Plan = {
  algorithm: string;
  solver_status: string;
  allocations: Allocation[];
  unallocated: { lot_id: string; quantity: number; reason: string }[];
  blocked_or_held: PolicyEvaluation[];
  total_allocated: number;
  total_unallocated: number;
  baseline_nearest_first_allocated: number;
  comparison_note: string;
};

type ApiResponse = { notice: string; plan: Plan };

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000';

const scenarioLabels: Record<Scenario, { title: string; description: string }> = {
  normal: { title: 'Normal dispatch', description: 'A complete, confirmed donation enters the planner.' },
  missing_evidence: { title: 'Evidence missing', description: 'The lot is held until mandatory information is supplied.' },
  unsafe_declared: { title: 'Unsafe declaration', description: 'The hard gate blocks the lot from allocation.' },
  urgent: { title: 'Urgent donation', description: 'A tighter use-by window changes feasible dispatch choices.' },
};

function formatTime(value: string) {
  return new Date(value).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function statusLabel(status: PolicyStatus) {
  if (status === 'eligible') return 'Eligible';
  if (status === 'blocked') return 'Blocked';
  return 'Needs information';
}

export default function App() {
  const [scenario, setScenario] = useState<Scenario>('normal');
  const [data, setData] = useState<ApiResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [apiOnline, setApiOnline] = useState(false);

  async function loadScenario(nextScenario: Scenario) {
    setScenario(nextScenario);
    setLoading(true);
    setError('');
    try {
      const response = await fetch(`${API_BASE}/api/demo/plan/${nextScenario}`, { method: 'POST' });
      if (!response.ok) throw new Error(`API returned ${response.status}`);
      const result = (await response.json()) as ApiResponse;
      setData(result);
      setApiOnline(true);
    } catch (err) {
      setApiOnline(false);
      setError(err instanceof Error ? err.message : 'Unable to connect to the SurplusOS API.');
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void loadScenario('normal');
    // Initial load only; scenario changes are handled by the buttons.
  }, []);

  const blockedCount = data?.plan.blocked_or_held.filter((item) => item.status === 'blocked').length ?? 0;
  const heldCount = data?.plan.blocked_or_held.filter((item) => item.status === 'needs_information').length ?? 0;
  const activeAllocations = data?.plan.allocations.length ?? 0;
  const current = scenarioLabels[scenario];
  const solverName = useMemo(() => {
    const algorithm = data?.plan.algorithm ?? '';
    return algorithm === 'google_ortools_cp_sat' ? 'OR-Tools CP-SAT' : 'Greedy fallback';
  }, [data]);

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand-lockup">
          <div className="brand-mark">S</div>
          <div><div className="brand-name">surplus<span>os</span></div><div className="brand-sub">DISPATCH INTELLIGENCE</div></div>
        </div>
        <div className="workspace-label">WORKSPACE</div>
        <button className="nav-item active"><span className="nav-symbol">▦</span> The Pass <span className="nav-count">01</span></button>
        <button className="nav-item" onClick={() => void loadScenario('normal')}><span className="nav-symbol">◈</span> Decision engine</button>
        <button className="nav-item" onClick={() => void loadScenario('missing_evidence')}><span className="nav-symbol">⊙</span> Evidence review</button>
        <div className="sidebar-bottom">
          <div className="side-status"><span className={apiOnline ? 'live-dot' : 'offline-dot'} />{apiOnline ? 'API connected' : 'API disconnected'}</div>
          <div className="side-foot">KIROWEEN 2026<br/>FRANKENSTEIN TRACK</div>
        </div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div className="crumb">OPERATIONS <span>/</span> THE PASS</div>
          <div className="topbar-right"><span className="demo-pill">SIMULATED DATA</span><span className="user-chip">COORDINATOR <b>↗</b></span></div>
        </header>

        <section className="page-heading">
          <div>
            <div className="eyebrow">SURPLUS FOOD CONTROL ROOM</div>
            <h1>The Pass<span className="heading-period">.</span></h1>
            <p>Evidence first. Feasible dispatch. Every decision accounted for.</p>
          </div>
          <div className="date-panel"><span>DEMO ENVIRONMENT</span><strong>Scenario lab</strong><small>All records are simulated</small></div>
        </section>

        <section className="scenario-strip">
          <div className="scenario-title"><span className="scenario-glyph">◉</span><div><strong>Scenario lab</strong><small>Trigger repeatable decision flows</small></div></div>
          <div className="scenario-buttons">
            {(Object.keys(scenarioLabels) as Scenario[]).map((key) => (
              <button key={key} className={`scenario-button ${scenario === key ? 'selected' : ''}`} onClick={() => void loadScenario(key)} disabled={loading}>
                {scenarioLabels[key].title}
              </button>
            ))}
          </div>
        </section>

        <section className="scenario-caption"><strong>{current.title}</strong><span>{current.description}</span>{loading && <span className="loading-label">Recalculating…</span>}</section>

        {error && <div className="error-banner"><strong>Could not load scenario.</strong> {error}<span> Start the backend using <code>uvicorn app.main:app --reload</code> from the backend folder.</span></div>}

        <section className="metric-grid">
          <Metric label="ALLOCATED QUANTITY" value={data?.plan.total_allocated ?? '—'} unit="units" tone="green" note="Across feasible assignments" />
          <Metric label="UNALLOCATED QUANTITY" value={data?.plan.total_unallocated ?? '—'} unit="units" tone="amber" note="Requires another feasible option" />
          <Metric label="HELD FOR INFORMATION" value={heldCount} unit="lots" tone="blue" note="Missing evidence or review" />
          <Metric label="BLOCKED LOTS" value={blockedCount} unit="lots" tone="red" note="Explicit failed rule" />
        </section>

        <section className="content-grid">
          <div className="panel allocation-panel">
            <div className="panel-head"><div><div className="eyebrow">DISPATCH ENGINE</div><h2>Proposed allocations</h2></div><span className="count-chip">{activeAllocations.toString().padStart(2, '0')} ASSIGNMENTS</span></div>
            <div className="solver-banner"><span className="solver-icon">⌘</span><div><strong>{solverName}</strong><small>{data?.plan.solver_status ?? 'Awaiting plan'}</small></div><span className="engine-tag">{data?.plan.algorithm === 'google_ortools_cp_sat' ? 'CONSTRAINT SOLVER' : 'DEMO FALLBACK'}</span></div>
            {data?.plan.allocations.length ? (
              <div className="allocation-list">
                {data.plan.allocations.map((allocation, index) => (
                  <article className="allocation-card" key={`${allocation.lot_id}-${allocation.recipient_id}-${allocation.vehicle_id}`}>
                    <div className="allocation-index">0{index + 1}</div>
                    <div className="allocation-main"><div className="allocation-route"><strong>{allocation.recipient_name}</strong><span>←</span><small>{allocation.lot_id}</small></div><p>{allocation.explanation}</p><div className="allocation-meta"><span>VEHICLE <b>{allocation.vehicle_name}</b></span><span>EST. TRAVEL <b>{allocation.estimated_minutes} min</b></span><span>ARRIVAL <b>{formatTime(allocation.estimated_arrival)}</b></span></div></div>
                    <div className="allocation-quantity"><strong>{allocation.quantity}</strong><small>UNITS</small></div>
                  </article>
                ))}
              </div>
            ) : <EmptyState title="No allocation produced" description="The engine has held or blocked this lot, or no compatible recipient and vehicle were available." />}
            <div className="panel-foot">Travel time is an approximation using straight-line distance and an assumed average speed—not a road-network ETA.</div>
          </div>

          <div className="panel evidence-panel">
            <div className="panel-head"><div><div className="eyebrow">POLICY FIREWALL</div><h2>Evidence decisions</h2></div><span className="shield-mark">⬡</span></div>
            {data?.plan.blocked_or_held.length ? data.plan.blocked_or_held.map((evaluation) => {
              const failed = evaluation.results.filter((rule) => rule.outcome !== 'pass');
              return <article className="evidence-card" key={evaluation.lot_id}><div className="evidence-top"><strong>{evaluation.lot_id}</strong><span className={`status-pill ${evaluation.status}`}>{statusLabel(evaluation.status)}</span></div><div className="policy-label">{evaluation.policy_pack} · {evaluation.policy_version}</div>{failed.slice(0, 4).map((rule) => <div className="rule-row" key={rule.rule_id}><span className={rule.outcome === 'fail' ? 'rule-fail' : 'rule-pending'}>{rule.outcome === 'fail' ? '×' : '!'}</span><div><strong>{rule.rule_id.replaceAll('_', ' ')}</strong><small>{rule.message}</small></div></div>)}{failed.length > 4 && <small className="more-rules">+ {failed.length - 4} more rule results</small>}</article>;
            }) : <EmptyState title="No held or blocked lots" description="All submitted demo lots passed the current evidence checklist." />}
            <div className="policy-note">AI extraction is a draft only. Human confirmation and coordinator review are required. This tool does not certify food safety.</div>
          </div>
        </section>

        <section className="bottom-grid">
          <div className="panel comparison-panel"><div className="eyebrow">BASELINE CHECK</div><h2>Against nearest-feasible first</h2><div className="comparison-values"><div><strong>{data?.plan.total_allocated ?? '—'}</strong><small>ENGINE ALLOCATION</small></div><div className="comparison-divider">vs</div><div><strong>{data?.plan.baseline_nearest_first_allocated ?? '—'}</strong><small>NEAREST-FIRST BASELINE</small></div></div><p>{data?.plan.comparison_note ?? 'Run a scenario to compare.'}</p></div>
          <div className="panel audit-panel"><div className="eyebrow">TRACEABILITY</div><h2>Decision record</h2><p>Every policy evaluation and proposed plan is recorded in the demo event ledger.</p><div className="audit-status"><span className="live-dot"/> Hash-chain verification available</div><a href={`${API_BASE}/api/ledger/verify`} target="_blank" rel="noreferrer">VERIFY LEDGER <span>↗</span></a></div>
        </section>
        <footer className="footer"><span>SURPLUSOS · DECISION SUPPORT PROTOTYPE</span><span>NOT A FOOD-SAFETY CERTIFICATION · DEMO DATA ONLY</span></footer>
      </main>
    </div>
  );
}

function Metric({ label, value, unit, tone, note }: { label: string; value: string | number; unit: string; tone: string; note: string }) {
  return <article className={`metric-card ${tone}`}><div className="metric-label">{label}</div><div className="metric-number">{value}<small>{unit}</small></div><div className="metric-note">{note}</div></article>;
}

function EmptyState({ title, description }: { title: string; description: string }) {
  return <div className="empty-state"><div className="empty-icon">—</div><strong>{title}</strong><p>{description}</p></div>;
}
