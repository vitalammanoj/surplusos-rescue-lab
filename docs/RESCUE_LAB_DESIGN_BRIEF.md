# THE RESCUE LAB — SurplusOS visual design brief

**Status:** Approved visual direction for the UI implementation phase  
**Product:** SurplusOS  
**Experience name:** THE RESCUE LAB  
**Tagline:** Reassemble the system. Rescue the surplus.

## 1. Design intent

THE RESCUE LAB is a Frankenstein-inspired food-rescue operations laboratory. It should create an immediate Kiroween/Frankenstein identity while making the product feel credible to food-redistribution coordinators, NGOs and evaluators.

The visual metaphor is a carefully assembled system: probabilistic AI drafts information, human-reviewed evidence qualifies it, deterministic policy checks govern it, mathematical optimisation proposes allocations, and the Decision Receipt preserves the reasoning.

The Halloween influence is atmosphere, not horror. The product must still look like serious operational software.

## 2. Brand relationship

- **Product name:** SurplusOS
- **Experience / campaign identity:** THE RESCUE LAB
- **Primary lockup:** THE RESCUE LAB — powered by SurplusOS
- **Tagline:** Reassemble the system. Rescue the surplus.

Do not rename the underlying product or make the visual theme obscure what the software does.

## 3. Visual system

### Core palette

| Token | Hex | Use |
|---|---|---|
| Obsidian | `#111916` | Main dark canvas, nav and hero surfaces |
| Lab Surface | `#1C2921` | Cards, work panels and secondary surfaces |
| Lab Green | `#A7D94B` | Brand accent, primary action and selected states |
| Amber | `#E5B85C` | Caution, pending review and attention states |
| Bone White | `#F1F3E9` | Main text and document surfaces |
| Muted Sage | `#AAB9A9` | Secondary text and supporting labels |
| Signal Cyan | `#82C9D0` | Secondary data visualisation accent, used sparingly |
| Critical Red | `#D96B62` | Blocking errors only; never as decorative colour |

Use the palette consistently. Maintain WCAG-conscious contrast and do not communicate a status through colour alone.

### Typography and surfaces

- Use a highly legible sans-serif for application UI and body text.
- Use a restrained technical/mono face only for IDs, timestamps, rule codes, hashes and audit metadata.
- Prefer dense but calm operational layouts, clear hierarchy, crisp borders and modest corner radii.
- Use subtle grid lines, specimen labels, stitched/assembled motifs, barcode-like metadata and scanning cues as supporting decoration.
- Avoid excessive glow, blur, glassmorphism, tiny text and decorative animation that competes with evidence.

## 4. Screen-by-screen direction

### Landing page — cinematic laboratory entrance

- Hero title: **A second life for surplus food.**
- Supporting line: **AI extracts. Evidence qualifies. Policy governs. Mathematics allocates.**
- Primary action: **Open The Pass**.
- Visual: atmospheric industrial laboratory, restrained green illumination, amber indicators and an abstract connected-system motif.
- Make the food-rescue purpose clear within the first viewport. Do not make it look like a horror-game landing page.

### The Pass — operations workspace

- Professional dark operations dashboard; this is where users spend most of their time.
- Show intake queue, evidence status, policy outcome, allocation status and dispatch information.
- Use text labels and icons for READY_FOR_ALLOCATION, NEEDS_INFORMATION and BLOCKED.
- Keep a visible `SIMULATED DEMO DATA` indicator in demonstration mode.

### Donation intake — scanning bench

- Support typed/manual intake even when photo extraction is unavailable.
- Place the source photo and extracted draft side by side where available.
- Highlight low-confidence or missing fields.
- Make it obvious that AI extraction is a draft and needs donor confirmation; AI must never approve a lot.

### Evidence and policy review — inspection station

- Show evidence items with provenance: AI_EXTRACTED, DONOR_CONFIRMED, DONOR_ATTESTED or REVIEWER_CONFIRMED.
- Present rule ID, source type, exact source/clause reference, lifecycle stage, result and explanation.
- Clearly distinguish pre-allocation requirements from handover and post-distribution records.
- Do not imply that a software status certifies food safety or replaces physical inspection.

### Dispatch board — night-shift command centre

- Present feasible allocations, recipient capacity, vehicle assignment and estimated travel information.
- Make the solver status and unallocated reasons explainable.
- Label distance/time values as estimates where appropriate; never imply live GPS if the app does not have it.

### Surplus Decision Receipt — forensic evidence file

- Make this the signature artifact of the product.
- Use a clean document/evidence-file layout with source input, AI draft, human confirmations, policy version, rule outcomes, solver status, allocation, alternatives, lifecycle events and verification status.
- Include a distinct **NOT ASSESSED BY SOFTWARE** section for physical food safety, actual hygiene, cold-chain conditions and other real-world checks the system cannot verify.

## 5. Frankenstein / Halloween expression

Allowed, subtle motifs:
- assembled modules and connected circuitry;
- stitching or seam lines as a metaphor for integration;
- specimen/evidence labels and laboratory tags;
- scan beams, restrained status lights and equipment-inspired panels;
- deep shadows and controlled green/amber lighting on the landing page.

Avoid:
- blood splatter, gore, frightening imagery or horror typography;
- cartoon pumpkins, skulls and novelty Halloween clip-art;
- making food look contaminated or unsafe as a visual joke;
- using green alone to imply that food is safe;
- excessive animated flicker, flashing, shaking or pulsing alerts.

## 6. UX and safety rules that override the theme

1. Evidence, policy outcomes and human responsibility must be more visually prominent than decorative effects.
2. Status labels must always include text; colour and icon are supplemental.
3. `READY_FOR_ALLOCATION` means configured evidence and approval checks are complete. It is not a food-safety certification.
4. The AI-extracted draft must remain visually distinct from donor/reviewer-confirmed evidence.
5. Clearly label simulated data and fixtures. Do not present synthetic results as real impact.
6. Keep keyboard navigation, focus visibility, readable text and responsive layouts.
7. Do not add decorative effects that make the dashboard slower, harder to read or harder to operate.

## 7. Implementation order

1. Complete the evidence lifecycle and policy-gate refactor first.
2. Confirm the end-to-end intake → review → allocation → receipt flows.
3. Create a Kiro Spec for the Rescue Lab design system and frontend implementation.
4. Implement the design in focused increments, beginning with tokens, navigation and The Pass.
5. Capture before/after screenshots and verify desktop and narrow-screen layouts.

This file is a product/design brief prepared before the Kiro implementation session. It is not evidence that Kiro generated or implemented the design.
