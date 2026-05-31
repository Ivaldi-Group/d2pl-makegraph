# D2PL MakeGraph

Preliminary schema and worked example for the **MakeGraph**, the core data primitive of D2PL (Digital-to-Physical Layer): a part-family-based production foundation model and physical compiler for manufacturing AI.

This repository accompanies Ivaldi Norway AS's submission to the [SPRIND Next Frontier AI Challenge](https://www.sprind.org/en/actions/challenges/next-frontier-ai). It is published as a concrete starting point for reviewers and collaborators - not as a production system.

## What is a MakeGraph?

A MakeGraph is a typed, auditable, uncertainty-aware representation of the **production state** of a physical part: what we know, what we have inferred, what is still missing, what is blocked, and what requires expert review - across intent, evidence, geometry, materials, process, tolerance, supplier route, quote state, risk and production feedback.

The MakeGraph is the canonical output of D2PL. From a MakeGraph, a physical compiler can emit existing industrial outputs (technical data package, RFQ or quote pack, manufacturing build package, inspection plan, work order, digital inventory record, quality or certification dossier) - but only after geometry, process, quality, safety and missing-evidence rules have been checked.

Text models generate text. Image models generate pixels. D2PL generates verified production states from incomplete evidence. The MakeGraph is the data structure that makes that state inspectable.

## Why this exists in public

D2PL's frontier claim is that there is a new computational primitive between intent and manufacturing - a MakeGraph + physical compiler loop - that can take incomplete digital inputs (phone photos, scans, drawings, partial CAD, BOMs, maintenance notes, operator intent) and produce a verified production state ranked, routed and gated for real-world action.

Schemas matter because they make that claim concrete. This repository pins:

- the canonical node groups and their example fields,
- the **status enum** that makes the MakeGraph auditable (`known`, `inferred`, `missing`, `blocked`, `review_required`, `partial`, `conflicting`, `accepted`, `ranked`),
- a worked end-to-end example for a damaged valve handwheel,
- a tiny reference validator so the schema and the example stay honest with each other.

## What's in here

```
schema/
  makegraph.schema.json     # JSON Schema (Draft 2020-12) for a MakeGraph
  makegraph.schema.yaml     # Same schema in YAML for human reading
examples/
  valve_handwheel.json      # Worked example matching the application appendix
  valve_handwheel.yaml      # Same example in YAML for human reading
scripts/
  validate.py               # Minimal validator: schema + example -> pass/fail
LICENSE                     # Apache-2.0
```

## Quick start

```bash
# Requires Python 3.10+ and jsonschema
pip install jsonschema pyyaml

# Validate the worked example against the schema
python scripts/validate.py
```

Expected output:

```
schema:   schema/makegraph.schema.json
example:  examples/valve_handwheel.json
result:   VALID
```

## The 12 node groups

| Node group        | Purpose                                                | Status values                          |
|-------------------|--------------------------------------------------------|----------------------------------------|
| `intent`          | User request, asset context, urgency, desired outcome  | `known`, `inferred`, `missing`         |
| `source_evidence` | Photos, scans, drawings, CAD, ERP text, maintenance    | `known`, `partial`, `conflicting`      |
| `part_family`     | Taxonomy path, governed family, parent fallback        | `ranked`, `accepted`, `review_required`|
| `geometry`        | Key features, interfaces, dimensions, mesh, scan, CAD  | `known`, `inferred`, `missing`, `blocked` |
| `function_service`| Pressure, temperature, fluid, load, environment, duty  | `known`, `inferred`, `missing`         |
| `material`        | Material class, grade, compatibility, substitutes      | `known`, `inferred`, `blocked`         |
| `process_route`   | Machining, additive, casting, forming, repair          | `ranked`, `blocked`, `review_required` |
| `tolerance_qa`    | Critical dimensions, GD&T, inspection steps, tests     | `known`, `inferred`, `missing`         |
| `quote_state`     | RFQ readiness, supplier questions, quote outcome       | `draft`, `sent`, `blocked`, `accepted` |
| `supplier_route`  | Machine fit, certification, geography, capacity, lead  | `ranked`, `blocked`, `accepted`        |
| `risk`            | Safety, certification, missing evidence, substitution  | `low`, `medium`, `high`, `review_required` |
| `feedback`        | Supplier rejection, inspection result, build outcome   | `pass`, `fail`, `revised`              |

Every node group carries:

- `value` (the actual content - flexible),
- `status` (one of the enumerated values above),
- `provenance` (where this came from - source evidence ID, model component, expert reviewer),
- `confidence` (calibrated against expert review, supplier responses and inspection outcomes; in `[0, 1]`).

## Status of this work

This is a **preliminary schema sketch**, version `0.1.0`. It is intentionally narrow: enough structure for reviewers to evaluate the primitive, not enough to constrain Stage 1 design decisions that will surface from real industrial data.

Stage 1 of D2PL is planned to deliver:

1. A **D2PL-Valves benchmark** with 5-8 governed cases.
2. A **versioned MakeGraph schema** with full node and edge definitions.
3. A **minimal reference implementation** for schema validation, example generation and compiler integration.
4. A **technical report or preprint** describing the primitive, scaling hypotheses and evaluation protocol.

This repository represents the seed of (2) and (3).

## Scaling hypotheses

D2PL's scaling claim is that the MakeGraph + physical compiler becomes more useful as the system observes more Part Families and more production feedback:

- **Cross-family transfer** improves as more governed Part Families are added.
- **Compiler acceptance rates** improve as the system sees repeated geometry, material, process and inspection patterns.
- **Missing-evidence prediction** improves with supplier questions, quote rejections and inspection outcomes.
- **Supplier routing** improves as the production capability graph accumulates quote, build and quality feedback.
- **Expert review time** falls as MakeGraphs become more complete and better calibrated.

These are treated as research questions. Stage 1 establishes valve-family baselines; Stage 2 validates or falsifies the scaling behaviour across more families.

## Worked example

`examples/valve_handwheel.json` shows the minimal end-to-end flow described in the application appendix:

> Input: a maintenance engineer uploads a phone photo of a damaged valve handwheel. ERP text says "handwheel for 6-inch isolation valve". A drawing exists, but material and dimensions are incomplete. The operator needs a replacement within 5 days.
>
> Output: a MakeGraph that places the part inside the `Fluid Handling > Valve > Manual Actuation > Handwheel` family, marks the missing evidence (shaft interface dimensions, hub bore, keyway, material grade, operating environment, required finish), produces a draft RFQ blocked until the hub bore and keyway are measured, generates an inspection plan and ranks candidate suppliers.

Run `python scripts/validate.py` to verify the example against the schema.

## What this repository is *not*

- It is **not** a runnable physical compiler. The compiler is a primary research output of Stage 1.
- It is **not** a production foundation model. Training that model is the central technical work of Stage 1.
- It is **not** an attempt to standardise an industrial format. STEP, QIF, GD&T and similar standards remain the integration targets; the MakeGraph is the intermediate representation D2PL uses to reason over them with uncertainty.

## Citation

If you reference this schema, please cite the SPRIND Next Frontier AI submission for D2PL by Ivaldi Norway AS.

## Contact

Espen Sivertsen, Founder and Lab Lead, Ivaldi Norway AS - [ivaldi.com](https://www.ivaldi.com) - [linkedin.com/in/espensivertsen](https://www.linkedin.com/in/espensivertsen)

## License

Apache License 2.0. See [LICENSE](LICENSE).
