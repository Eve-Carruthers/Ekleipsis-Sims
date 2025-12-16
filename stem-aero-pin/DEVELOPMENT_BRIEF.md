# STEM-Racing Car Aerodynamic-Optimiser & Rule-Compliant Generator ("Pin")

## 1. Vision Statement
"Give every STEM-Racing team a one-click cloud pin that ingests real Formula-1 CFD & wind-tunnel data, learns from past world champions, respects the current official rule book, and automatically outputs the fastest legal car together with interactive aero-visuals, lap-time & speed predictions."

## 2. Primary Objectives (OKRs)

| Objective (WHAT) | Key Results (HOW we'll know) |
| --- | --- |
| Generate rule-legal CAD that wins | a) ≥ 95% of geometries pass automated rule check vs 2025 STEM-Racing regs.<br>b) On 2024 world-finals track model, predicted ET* ≤ 1.090 s (top-10 historical benchmark). |
| Predict aero numbers accurately | a) Cd error ≤ 5% vs CFD on 20 hold-out legacy cars.<br>b) Cl error ≤ 8%. |
| Run in < 60 s on laptop | a) End-to-end "idea→mesh→Cd/Cl→lap-time" ≤ 1 min on 8-core laptop GPU. |
| Exploit F1 know-how | a) ≥ 3 historic F1 aero data-sets ingested (2020-24).<br>b) Transfer-learning improves baseline by ≥ 4% Cd reduction. |

*ET = Elapsed Time on 20 m F1-in-Schools straight.

## 3. Functional Requirements

| ID | Requirement | MoSCoW |
| --- | --- | --- |
| F1 | Import STEM-Racing 2025 rule PDF & auto-extract numeric limits (max length, width, mass, wing span, ground clearance, wheelbase, CO₂ canister spec, etc.). | M |
| F2 | Import open-source F1 CFD / wind-tunnel database (CSV + STL): ≥ 500 simulations (Cd, Cl, Cm, surface pressures). | M |
| F3 | Import 3-D scans & performance data of previous world-finalist cars (2018-24). | S |
| F4 | Parametric CAD kernel that can vary: nose length, cockpit position, main-wing profiles (single / dual element), gurney height, diffuser angle, wheel-fairing radius, ride height, boat-tail slice angle. | M |
| F5 | Automatic meshing + CFD surrogate: Graph-Neural-Network or CNN trained on F1 data, predicts Cd, Cl, Cm in < 2 s for any new STL. | M |
| F6 | Rule-check engine: flag illegal features in real-time (colour overlay on CAD). | M |
| F7 | Multi-objective optimiser (NSGA-II or Bayesian): minimise Cd, maximise stability (Clf/Clr balance), keep inside rule hyper-volume. | M |
| F8 | 1-D lap-time simulation: use drag & downforce maps, 8 g launch from CO₂ canister, 20 m straight, wheel-friction model, output ET & speed trace. | M |
| F9 | Interactive 3-D post-processor: streamlines, surface Cp, wake iso-surface, boundary-layer transition dots. | S |
| F10 | Export: STL for 3-D printing, STEP for machining, DXF for laser-cut wings, BOM with estimated mass & CoG. | M |
| F11 | Cloud "pin" packaging: desktop installer + optional web demo (WebAssembly for CAD viewer, REST API for surrogate). | C |

## 4. Non-Functional Requirements

| Topic | Target |
| --- | --- |
| Latency | Surrogate inference ≤ 0.2 s; optimisation convergence ≤ 45 s on RTX-3060. |
| Accuracy | ± 5% Cd vs high-fidelity CFD (Star-CCM+, 20 M cells, k-ω SST). |
| Repeatability | Same seed → same geometry & metrics (deterministic). |
| Extensibility | New rule version = upload new PDF only; no code change. |
| Usability | 14-year-old student can go from login → optimised car in ≤ 10 clicks. |
| Licensing | Surrogate must not redistribute proprietary F1 raw data; use learned weights only. |

## 5. Architecture Overview

```
┌-------------┐     ┌-------------┐     ┌-------------┐
│ Rule Parser │ --> │ Parametric  │ --> │ Surrogate   │
│ (Python)    │     │ CAD (OCCT)  │     │ CFD (PyG)   │
└-----┬-------┘     └-----┬-------┘     └-----┬-------┘
      │                  │                  │
      ▼                  ▼                  ▼
┌-------------┐     ┌-------------┐     ┌-------------┐
│ Optimiser   │ <-- │ Mesh & STL  │ <-- │ Visualiser  │
│ (Optuna)    │     │ (Gmsh)      │     │ (Three.js)  │
└-----┬-------┘     └-------------┘     └-------------┘
      │
      ▼
┌-------------┐
│ Lap-Time    │
│ Simulator   │
│ (Python)    │
└-------------┘
```

- All modules exposed behind REST/GraphQL so teachers can script assignments.
- Dockerised for Windows, macOS, Linux; offline mode once surrogate downloaded.

## 6. Data Sources & IP Strategy

| Source | Content | Access Route | IP Status |
| --- | --- | --- | --- |
| F1-Architects open data set | 550 M-cell CFD, 2019-22 cars | Kaggle & AWS registry | Academic licence |
| Neural-Concept NCS sample | 200 F1 geometries + Cd/Cl | Request academic subset | OK for surrogate training [^5^] |
| Ansys STEM-Racing course | Sample STL & CFD files | Free after registration [^1^] | OK to redistribute derivatives |
| F1-ins-Schools archive | Winner photos, ET, mass | Public forum, GrabCAD | OK if anonymised |
| 2025 Official Rules | PDF on f1inschools.com | Scrape + manual check | OK to parse facts |

## 7. Surrogate-Model Specification
- Type: Geodesic CNN (rotation & translation invariant).
- Input: 50 k vertex STL, normals & curvature.
- Output: Cd, Cl, Clf, Clr, % flow-separation area.
- Training size: 2 000 CFD runs (augmented via rotations & length scaling within legal range).
- Loss: Mean-relative-error + physics penalty (|Clf−Clr|>0.1 add 5 %).
- Deployment: ONNX → run in browser via ONNX-JS for instant what-if slider feedback.

## 8. Optimisation Workflow
1. Seed = baseline 2024 world-finalist STL.
2. Generate Latin-Hypercube of 128 geometries (CAD params).
3. Evaluate with surrogate → Pareto front (Cd vs stability).
4. Rule-check each Pareto member → prune illegal.
5. Run lap-time sim on legal set → rank by ET.
6. Present top-3 designs to user with confidence bars.
7. Allow manual tweak → immediate surrogate update & re-rank.

## 9. Validation & Test Plan

| Test | Protocol | Pass Criterion |
| --- | --- | --- |
| Unit | 20 legacy cars vs surrogate | Cd error ≤ 5% |
| Regression | Re-run after code change | Delta ET ≤ 0.005 s |
| User | 5 school teams, 2 h workshop | SUS* usability ≥ 80 |
| Track | 3-D print top design, test on official 20 m track | Real ET within 1% of predicted |

*SUS = System Usability Scale.*

## 10. Risk Register

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Surrogate accuracy poor on short STEM-Racing bodies | M | Add 500 STEM-specific CFD to training set. |
| Rule PDF changes yearly | H | Build parametric "rule engine" not hard-coded values. |
| Students over-trust black-box | M | Provide confidence intervals + educational tool-tips. |
| Compute too heavy for cheap laptops | M | Offer cloud GPU fallback; quantise surrogate to FP16. |

## 11. Delivery Roadmap (6-month student project)

| Sprint | Milestone |
| --- | --- |
| 0 | Team formed, Git repo, Ansys & Star-CCM+ academic licences. |
| 1 | Rule parser + parametric CAD working, can spit out 100 legal STLs. |
| 2 | First surrogate trained, Cd error 8%, visualiser alpha. |
| 3 | Optimiser + lap-time sim integrated, end-to-end run < 90 s. |
| 4 | Rule-check visual overlays + export suite (STL, STEP, DXF, BOM). |
| 5 | Usability workshop with 5 school teams; refine UI; SUS ≥ 80. |
| 6 | Cloud pin packaging; ONNX-JS surrogate; offline installer; final track validation. |

