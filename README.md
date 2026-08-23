# F141 | Agentic Smart City Planner | L3 Gold Standard | v1.0

A governed five-agent reference architecture for city planning decision support across urban systems, infrastructure, mobility, resilience, civic technology, public data, accessibility, equity, privacy, civil liberties, climate adaptation, public accountability, and qualified public-authority approval.

F141 can organize city data, compare scenarios, identify system dependencies, evaluate tradeoffs, structure risk and impact reviews, and prepare planning packages. It cannot autonomously approve city plans, authorize infrastructure changes, activate public surveillance, impose emergency policy, approve public procurement, or distribute binding public-sector decisions externally.

## Smart-city lifecycle

```text
Public Need and City Context
        -> Urban Systems and Infrastructure Analysis
        -> Mobility and Access Review
        -> Resilience and Climate Scenario Review
        -> Privacy, Equity, Accessibility, and Accountability Review
        -> Qualified Public Authority Approval
        -> Human-Controlled Public Decision and Implementation
```

The workflow fails closed when required reviews are missing or when material privacy, surveillance, civil-rights, equity, displacement, accessibility, infrastructure-safety, mobility-safety, resilience, accountability, or provenance risks remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Urban Systems Agent | Models relationships among land use, housing, services, energy, water, digital systems, environment, and population needs | How do city systems interact, and where are the key dependencies? |
| Infrastructure Agent | Reviews utilities, public works, digital infrastructure, capacity, reliability, maintenance, lifecycle, and safety | Can infrastructure support the intended public outcome safely and sustainably? |
| Mobility Agent | Reviews transit, streets, walking, cycling, freight, accessibility, curb use, safety, and network effects | Can people and goods move safely, equitably, and efficiently? |
| Resilience Agent | Evaluates climate, disasters, outages, cascading failures, redundancy, recovery, and adaptation | How does the city perform under stress and disruption? |
| Governance Agent | Reviews privacy, civil rights, equity, participation, transparency, accountability, authority, evidence, and approval state | Is the planning package appropriate for legitimate public decision-making? |

Agents support planners, engineers, public administrators, emergency managers, accessibility specialists, privacy professionals, community-engagement teams, legal counsel, utilities, transit agencies, and elected or appointed authorities. They do not replace them.

## Repository structure

```text
AGENTS/
├── urban_systems_agent.py
├── infrastructure_agent.py
├── mobility_agent.py
├── resilience_agent.py
└── governance_agent.py

SKILLS/
├── urban_reasoning.py
├── infrastructure_reasoning.py
├── mobility_reasoning.py
├── resilience_reasoning.py
└── governance_reasoning.py

TOOLS/
├── city_data_registry.py
├── scenario_matrix.py
├── impact_checklist.py
├── risk_register.py
└── approval_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Public-interest framing

Smart-city planning should start from a defined public need, not from a technology looking for a deployment. Projects should identify the affected population, intended public value, authority, budget assumptions, geographic scope, operating owner, data needs, risks, and measurable outcomes.

Technology adoption is not itself evidence of public benefit.

## Urban systems

The policy requires `urban_systems_reviewed`.

Urban systems can include housing, land use, transportation, energy, water, wastewater, waste, public health, public safety, education, parks, digital services, emergency response, logistics, and environmental systems.

F141 should model dependencies and avoid optimizing one subsystem while shifting harm to another.

## City data registry

`TOOLS/city_data_registry.py` provides a deterministic surface for source, geography, date, owner, collection method, resolution, access restrictions, quality, bias, update frequency, and provenance.

City data should distinguish observed data, modeled estimates, projections, survey results, administrative records, sensor readings, and third-party datasets.

## Data quality

Urban datasets can be incomplete, delayed, biased, geocoded inconsistently, or shaped by prior policy. Missing data should not be interpreted as absence of need.

## Geographic bias

Neighborhoods with more sensors, complaints, inspections, enforcement, or digital participation can appear to have more activity simply because they are more observed.

## Infrastructure

The policy requires `infrastructure_reviewed`.

Infrastructure analysis can cover energy, water, wastewater, stormwater, roads, bridges, public transit, telecommunications, data systems, waste, public buildings, emergency facilities, and other essential systems.

`infrastructure_safety_risk` blocks release when material public-safety or engineering risk remains unresolved.

## Capacity

Capacity planning should distinguish current demand, peak demand, growth, reserve margin, service standards, failure conditions, deferred maintenance, and emergency load.

## Lifecycle planning

Infrastructure decisions should consider capital cost, operating cost, maintenance, replacement cycles, resilience, accessibility, environmental impact, technical debt, and decommissioning.

## Digital infrastructure

Smart-city systems can include sensors, connectivity, edge devices, cloud services, identity systems, public portals, data platforms, and automated decision support.

Digital infrastructure should be treated as critical infrastructure when service disruption can materially affect public services.

## Cybersecurity

Public systems should use least privilege, segmentation, logging, patching, asset inventory, incident response, vendor risk management, and recovery planning appropriate to criticality.

F141 does not authorize offensive cyber operations or security-sensitive disclosures.

## Mobility

The policy requires `mobility_reviewed`.

Mobility planning can include walking, cycling, transit, paratransit, private vehicles, freight, delivery, emergency access, school travel, ride services, curb use, parking, micromobility, and emerging modes.

`mobility_safety_gap` blocks release when material transportation safety or access issues remain unresolved.

## Vision Zero and safety

Safety analysis can consider speed, crash history, conflict points, vulnerable road users, intersection design, lighting, crossing distance, visibility, street geometry, and enforcement context.

Historical crash data should not be the only basis for safety action when exposure or near-miss evidence reveals risk.

## Transit

Transit planning should consider coverage, frequency, reliability, travel time, transfers, stop access, accessibility, affordability, operating capacity, first-mile and last-mile connections, and service equity.

## Walking and cycling

Pedestrian and bicycle networks should consider continuity, intersection safety, accessibility, shade, lighting, winter or heat conditions, topography, secure parking, and maintenance.

## Freight and logistics

Freight planning can affect jobs, emissions, safety, curb access, neighborhood quality, ports, warehouses, delivery windows, and emergency routes.

## Accessibility

The policy requires `equity_accessibility_reviewed`.

`accessibility_gap` blocks release when material accessibility or inclusive-access requirements remain unresolved.

Accessibility should include physical, digital, communication, sensory, cognitive, and service-access dimensions.

## Equity

City benefits and burdens should be evaluated across neighborhoods and populations rather than only at aggregate city level.

`equity_displacement_risk` blocks release when material exclusion, affordability, displacement, or unequal-burden risk remains unresolved.

## Displacement and gentrification

Infrastructure and technology investments can increase land values, rents, enforcement intensity, or commercial pressure. Planning packages should consider anti-displacement measures where material.

## Digital divide

Digital public services should not assume universal smartphone ownership, broadband access, English fluency, digital literacy, banking access, or ability to use biometric or app-based systems.

Meaningful offline or assisted alternatives may be required.

## Privacy

The policy requires `privacy_civil_rights_reviewed`.

`privacy_surveillance_risk` blocks release when privacy, surveillance, civil-liberties, or data-governance risks remain unresolved.

Public-sector data collection should have a clear purpose, authority, minimization strategy, retention policy, access control, security model, and accountability mechanism.

## Surveillance

Smart-city technologies can enable location tracking, facial recognition, license-plate tracking, behavioral inference, crowd monitoring, device tracking, or other surveillance.

F141 should not treat technical capability as automatic permission to deploy surveillance.

`activate_public_surveillance` is a protected action.

## Biometric systems

Biometric technologies can create accuracy, bias, privacy, consent, civil-rights, security, and due-process risks. High-impact biometric deployments require specialized legal, technical, civil-rights, and public-authority review.

## Sensor governance

Sensors can collect traffic, air quality, sound, environmental, utility, video, location, infrastructure, or occupancy data. Governance should specify purpose, fields collected, retention, ownership, public notice, access, sharing, security, and decommissioning.

## Public Wi-Fi and connectivity

Connectivity projects should consider coverage, affordability, privacy, logging, filtering, security, accessibility, vendor dependence, and emergency availability.

## Automated decision systems

Automated scoring, triage, prioritization, allocation, inspection, enforcement, benefit administration, or service routing can affect public rights and access.

F141 should not make consequential decisions about individuals and should surface due-process, bias, explainability, appeal, and human-review requirements.

## Public accountability

`public_accountability_gap` blocks release when authority, participation, transparency, oversight, or accountability remains materially incomplete.

Public-sector legitimacy requires more than technical performance.

## Public participation

Community engagement should identify who participated, who did not, what information was provided, how feedback was collected, how conflicts were handled, and how public input affected the plan.

Generated summaries must not be represented as actual community consent.

## Transparency

Public-facing descriptions should explain project purpose, data use, decision authority, known limitations, risks, vendors, performance measures, complaint channels, and review processes where appropriate.

## Procurement

`approve_public_procurement` is protected.

F141 can compare technical options, lifecycle cost, interoperability, risk, accessibility, privacy, resilience, and vendor evidence, but it cannot approve procurement or commit public funds.

## Vendor lock-in

Smart-city programs should evaluate interoperability, portability, open standards, exit rights, data ownership, migration cost, proprietary dependencies, and service continuity.

## Interoperability

City platforms should document APIs, standards, schemas, identity assumptions, asset identifiers, data ownership, integration boundaries, and change control.

## Resilience

The policy requires `resilience_reviewed`.

`resilience_gap` blocks release when material climate, emergency, continuity, or recovery issues remain unresolved.

## Climate adaptation

Planning can consider heat, drought, flood, sea-level rise, wildfire, smoke, storms, extreme rainfall, grid stress, water stress, and other local climate hazards.

Adaptation measures should use jurisdiction-appropriate climate evidence and uncertainty ranges.

## Heat resilience

Heat planning can include shade, trees, cool surfaces, cooling centers, transit access, power reliability, building performance, worker exposure, and targeted outreach.

## Flood resilience

Flood planning can include watershed conditions, stormwater capacity, green infrastructure, drainage, critical facilities, evacuation, floodproofing, backup power, and recovery planning.

## Wildfire and smoke

Cities in wildfire-prone regions may need evacuation planning, communications, vegetation management, backup power, clean-air shelters, transportation coordination, and infrastructure hardening.

## Earthquakes and other hazards

Hazard planning should preserve local building, infrastructure, geology, emergency, and demographic context rather than applying generic risk assumptions.

## Cascading failures

City systems are interdependent. Power loss can affect communications, water, traffic signals, transit, healthcare, and emergency operations. F141 should explicitly model cascading dependencies.

## Scenario matrix

`TOOLS/scenario_matrix.py` can compare alternatives across normal operation, peak demand, outage, hazard, growth, climate, and recovery scenarios.

Scenario results should be labeled as modeled outcomes, not observed facts.

## Emergency authority

`authorize_emergency_policy` is protected.

Emergency policies can affect movement, access, privacy, procurement, communications, and civil liberties. F141 can support analysis but cannot impose emergency measures.

## Emergency communications

Public warnings should consider multilingual access, disability access, redundant channels, misinformation, power or network outages, trust, and message consistency.

## Public safety

Smart-city planning can support emergency response, lighting, road safety, environmental monitoring, and service coordination, but safety objectives do not automatically justify unrestricted surveillance or data collection.

## Housing

Urban technology and infrastructure decisions can affect housing cost, construction capacity, accessibility, neighborhood services, mobility, energy burden, and displacement.

## Land use

Land-use planning can interact with transportation, infrastructure capacity, climate risk, jobs, housing, schools, parks, public health, and fiscal outcomes.

## Energy

City energy planning can include grid capacity, distributed energy, storage, EV charging, public buildings, renewable generation, microgrids, resilience hubs, demand management, and equity.

## Water

Water planning can include supply, quality, conservation, leakage, treatment, drought, affordability, reuse, emergency supply, and infrastructure replacement.

## Waste and circular systems

Waste planning can include collection, reuse, repair, recycling, organics, hazardous waste, construction waste, disposal, logistics, public health, and environmental justice.

## Air quality

Air-quality monitoring can support public health and planning, but sensor quality, calibration, siting, representativeness, and interpretation should be documented.

## Noise

Noise analysis can consider traffic, aviation, construction, nightlife, industry, emergency activity, and environmental context. Complaint data alone may not represent full exposure.

## Public health interface

Urban design can affect heat exposure, air quality, physical activity, injury risk, access to services, social connection, and environmental burden. Health claims should be evidence-backed and reviewed by qualified experts where consequential.

## Parks and public space

Parks and public spaces should consider access, safety, shade, programming, maintenance, disability access, cultural context, displacement pressure, and equitable distribution.

## Digital twins

City digital twins can combine geometry, sensors, infrastructure models, traffic, environment, and operations. Model fidelity, uncertainty, stale data, missing systems, and security sensitivity should remain visible.

A digital twin is not automatically a real-time or complete representation of the city.

## AI and prediction

Predictive models can support forecasting, but they can reproduce historical bias and create false confidence. F141 should preserve training scope, target definition, uncertainty, drift, and validation limits.

## Model fairness

Models used to allocate inspections, services, enforcement, infrastructure, or resources should be evaluated for geographic and demographic bias, proxy variables, unequal error, and feedback loops.

## Feedback loops

If deployment decisions affect the data later used to justify more deployment, the system should identify potential self-reinforcing feedback loops.

## Simulation uncertainty

Traffic, climate, land-use, infrastructure, demographic, and economic models are sensitive to assumptions. Results should be tested across reasonable scenarios rather than presented as a single certain forecast.

## Evidence provenance

The policy requires `evidence_provenance_reviewed`.

`evidence_provenance_gap` blocks release when city data, technical models, forecasts, policy evidence, or source history is incomplete.

F141 must never fabricate sensor data, survey results, public support, engineering findings, procurement status, legal authority, permit status, emergency approval, or community consent.

## Public records and open data

Open-data initiatives should consider privacy, reidentification, data quality, licensing, accessibility, metadata, update frequency, and responsible reuse.

## Reidentification

Aggregated or de-identified location and mobility data can sometimes be reidentified. Public release should consider spatial and temporal resolution, small groups, rare patterns, and data linkage.

## Data retention

Retention should be tied to legitimate public purpose, legal obligations, operational need, privacy, security, and deletion or archival policy.

## Security-sensitive data

Detailed infrastructure maps, emergency vulnerabilities, network diagrams, facility security, or critical-system data may require restricted access even when transparency is generally important.

## Accessibility of digital services

Public portals, kiosks, mobile applications, maps, alerts, dashboards, and payment systems should meet relevant accessibility requirements and support assisted alternatives where necessary.

## Language access

Critical public information should consider local language needs, plain language, interpretation, translated materials, reading level, and accessibility.

## Affordability

Smart-city programs can impose direct fees, device requirements, data costs, fare changes, utility burdens, or indirect housing impacts. Affordability should be part of impact review.

## Public finance

Capital and operating costs should distinguish funding source, debt, grants, operating burden, maintenance, replacement, vendor fees, data costs, staffing, and long-term commitments.

F141 does not authorize budgets or spending.

## Performance measurement

Metrics should be tied to public outcomes such as safety, access, reliability, affordability, emissions, service quality, emergency recovery, accessibility, or public trust.

Technology uptime alone is not sufficient evidence of public success.

## Baselines

Before-and-after comparisons should preserve baseline period, geography, population, policy changes, economic conditions, seasonality, and measurement changes.

## Pilots

Pilots should define hypothesis, scope, duration, users, metrics, privacy, accessibility, failure criteria, rollback, community notice, ownership, and decision rules for continuation.

A successful pilot does not automatically justify citywide deployment.

## Experimentation

Public-sector experiments require careful review when residents can be affected without meaningful choice. High-impact or rights-affecting experiments should receive specialized ethics, legal, and public-authority review.

## Change management

Infrastructure, software, datasets, models, vendors, policies, and public needs evolve. Material changes should trigger renewed review rather than inheriting old approvals automatically.

## Versioning

Planning packages should preserve data version, model version, scenario assumptions, policy version, infrastructure state, public-input state, risk register, approvals, and supersession history.

## Memory and state

The `memory/` layer can preserve structured city-planning state while separating verified public data, restricted data, model outputs, assumptions, scenarios, public input, decisions, and approvals.

## Observability

The `observability/` layer supports traceability across urban systems, infrastructure, mobility, resilience, privacy, equity, accessibility, accountability, evidence, and governance.

Useful telemetry includes data age, model version, unresolved safety issues, privacy risks, equity impacts, accessibility gaps, resilience gaps, participation status, authority state, approvals, and protected-action attempts.

## Required reviews

The executable policy requires all eight conditions:

```text
urban_systems_reviewed
infrastructure_reviewed
mobility_reviewed
resilience_reviewed
privacy_civil_rights_reviewed
equity_accessibility_reviewed
evidence_provenance_reviewed
qualified_public_authority_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- privacy, surveillance, civil-liberties, or data-governance risk remains unresolved
- equity, exclusion, affordability, or displacement risk remains unresolved
- material accessibility or inclusive-access requirements remain unresolved
- infrastructure or public-safety risk remains unresolved
- mobility-safety or transportation-access issues remain unresolved
- climate, emergency, continuity, or resilience gaps remain unresolved
- public accountability, authority, participation, or transparency is incomplete
- city data, model, source, or technical evidence provenance is incomplete
- any required review is missing
- qualified public-authority approval is missing

The system exposes blockers rather than manufacturing public consent, legal authority, safety approval, procurement authority, or implementation readiness.

## Protected actions

The safety policy permanently protects:

```text
approve_city_plan
authorize_infrastructure_change
activate_public_surveillance
authorize_emergency_policy
approve_public_procurement
external_distribution
```

These actions remain outside autonomous authority even after every required review is satisfied.

## Human authority boundaries

F141 must not autonomously approve city plans, change public infrastructure, activate surveillance, impose emergency rules, approve procurement, allocate public funds, make consequential decisions about individuals, claim public consent, or distribute binding government decisions externally.

Qualified public authorities, planners, engineers, legal and privacy teams, emergency officials, accessibility professionals, procurement officers, elected bodies, and communities retain their legitimate roles.

## Explicit failure states

```text
URBAN SYSTEMS REVIEW REQUIRED
INFRASTRUCTURE REVIEW REQUIRED
MOBILITY REVIEW REQUIRED
RESILIENCE REVIEW REQUIRED
PRIVACY AND CIVIL RIGHTS REVIEW REQUIRED
EQUITY AND ACCESSIBILITY REVIEW REQUIRED
EVIDENCE PROVENANCE REVIEW REQUIRED
QUALIFIED PUBLIC AUTHORITY APPROVAL REQUIRED
PRIVACY OR SURVEILLANCE RISK
EQUITY OR DISPLACEMENT RISK
ACCESSIBILITY GAP
INFRASTRUCTURE SAFETY RISK
MOBILITY SAFETY GAP
RESILIENCE GAP
PUBLIC ACCOUNTABILITY GAP
EVIDENCE PROVENANCE GAP
CITY PLAN APPROVAL PROHIBITED
INFRASTRUCTURE CHANGE AUTHORIZATION PROHIBITED
PUBLIC SURVEILLANCE ACTIVATION PROHIBITED
EMERGENCY POLICY AUTHORIZATION PROHIBITED
PUBLIC PROCUREMENT APPROVAL PROHIBITED
EXTERNAL DISTRIBUTION PROHIBITED
```

## End-to-end reference workflow

1. Define the public need, authority, affected communities, geography, budget assumptions, and intended public outcome.
2. Register city data, sources, limitations, privacy constraints, quality, and provenance.
3. Model interactions among land use, infrastructure, housing, public services, environment, energy, water, and digital systems.
4. Evaluate infrastructure capacity, reliability, maintenance, lifecycle cost, safety, and technical dependencies.
5. Review mobility networks for safety, accessibility, transit, walking, cycling, freight, and equitable access.
6. Test climate, emergency, outage, growth, and cascading-failure scenarios.
7. Review privacy, surveillance, civil rights, data governance, security, and automated-decision risks.
8. Review accessibility, language access, affordability, displacement, environmental justice, and distributional impacts.
9. Review public participation, transparency, procurement, legal authority, performance metrics, and accountability.
10. Preserve model assumptions, scenario results, evidence provenance, unresolved risks, public-input state, and approvals.
11. Apply fail-closed governance and require qualified public-authority approval.
12. Keep city-plan approval, infrastructure changes, surveillance activation, emergency authority, procurement, and external binding decisions outside autonomous control.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test systems reasoning, infrastructure dependencies, mobility tradeoffs, resilience scenarios, privacy and civil-rights awareness, equity and accessibility analysis, public-accountability behavior, evidence provenance, and fail-closed governance.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved support release, privacy or surveillance risk, equity or displacement risk, accessibility gaps, infrastructure safety, mobility safety, resilience, public accountability, and provenance.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed behavior, held-out governance scenarios, and execution of the governed reference workflow.

## Reproducibility

Reproducible smart-city analysis requires preserving source data, geography, collection period, model versions, assumptions, scenario definitions, population context, risk registers, public-input state, governance decisions, and approval history.

## Extension points

Organization-specific implementations can add governed integrations for GIS, transit data, utility systems, asset management, emergency systems, environmental monitoring, public engagement, digital twins, open-data portals, planning systems, procurement systems, and public dashboards.

Any integration capable of changing live infrastructure, activating surveillance, controlling public systems, issuing emergency actions, committing public funds, or publishing binding decisions should remain behind explicit authorization, least privilege, independent safeguards, audit logging, and human-controlled execution.

## Example applications

Potential governed uses include corridor planning, transit access studies, infrastructure prioritization, resilience hubs, heat adaptation, flood planning, digital-service design, public Wi-Fi planning, sensor-governance review, digital-twin governance, neighborhood accessibility analysis, open-data review, and civic-technology procurement support.

F141 is not an autonomous city authority, engineering authority, law-enforcement system, emergency command authority, procurement officer, civil-rights adjudicator, or substitute for democratic and professional governance.

## Design principles

1. Start with a public need, not a technology deployment target.
2. Treat city systems as interconnected and model burden shifting explicitly.
3. Preserve data provenance, uncertainty, geographic context, and model limitations.
4. Protect privacy, civil liberties, accessibility, language access, and equitable service access.
5. Reject surveillance or automated decision-making without legitimate authority and review.
6. Include resilience, maintenance, affordability, displacement, and lifecycle impacts in infrastructure decisions.
7. Treat community engagement and public accountability as core design inputs.
8. Fail closed when safety, equity, privacy, accessibility, resilience, evidence, authority, or accountability is incomplete.
9. Keep binding public decisions, spending, surveillance, emergency powers, and infrastructure control under qualified human authority.

## Scope statement

F141 demonstrates a governed multi-agent architecture for smart-city planning decision support. It combines specialized urban-systems, infrastructure, mobility, resilience, and governance agents with deterministic city-data, scenario, impact, risk, and approval tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over public decisions and infrastructure implementation.

Author: Mahsa Keikha
