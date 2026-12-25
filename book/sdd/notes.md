# SDD - Specification Driven Development
------
## Requirement Drift
- Silent mutation fo requirements as they pass between product, design, engineering, and testing.

## IKIWISI
- I Know It When I See It
- Stakeholders clarify needs only after seeing working software

## AI Coding Paradox
- AI speeds up 25% of coding phase, leaving 75% understanding and rework efforts

## Three project diseases
- Requirement Drift
- Implementaiton Bias (3 engineers understand 1 PRD 3 different ways)
- Communication overhead

## SDD
- Specification Driven Development
- Methodology where verifiable behavioral specs serve as single source of truth before AI writes code

## Spec Anchored Maturity
- Keeping specifications as living, version-controlled assets that guide every future iterations

## Given When Then - GIVEN-WHEN-THEN
- Preconditions
- Actions
- Testable expected outcomes

---
## SDD principles
- Intent first. What & Why instead of How
- Specs as verifiable contract & Non-Goals
- Executable/Testable scenarios
- Multi step refinement. From specificy - plan - Task - Implement
- Constitutional Guardrails for architecture and security
- Enable bi-directional sync between spec and code
- Full end to end traceability

## Three Maturity Levels
- Level-1: Spec first: Development starts from clear spec
- Level-2: Spec anchored: retaining specs as long term project assets
- Level-3: Spec as source: Human maintain specs, AI generates implementation

---
## Spec
- Source of truth
- Defines how system behaves right now
- In openspec - This lives in `openspec/spec/`

## Change package
- In openspec - This lives in `openspec/changes/<name>/` holding proposal, delta specs, design decisions and tasks

## Delta specs
- Describes behavioral changes like addition, modifications, deletions that can be merged into main spec upon archiving

---
## Open

### Four design philosophies
- Fluid not regid: workflow steps are independent actions. Dependencies act as enablers, never locked gates
- Iterative not waterfall: Update design or spec documents in mid implementation
- Simple not complex: simple commands. Concise config files
- Delta specs: Make modifiying existing systems just as natural as building new features

### Four core principles and artifact DAG
- Every change contains 4 artifacts forming DAG (Direct Acyclic Graph)
- depth-0: proposal.md: high level description of change
- depth-1: spec.md, design.md
- depth-3: tasks.md

### Directory layout
- openspec/spec/ - source of truth
- openspec/changes/ - active workspace
- openspec/changes/archive/ - dated historical record of completed changes

## Core profile
### five daily commands
- /opsx:propose - All 4 Artifacts
- /opsx:apply - Implement Tasks
- /opsx:sync - Merge Delta Spec
- /opsx:archive - Move to history
- /opsx:explore - Anytime codebase research

### expanded six workflow commmands
- /opsx:new - Empty change directory
- /opsx:continue - 1 artifact per step
- /opsx:ff - Fash Forward - fast forward all 4
- /opsx:verify - 3D audit checks
- /opsx:bulk-archive - Archive multiple
- /opsx:onboard - Interactive guide

---
# OpenSpec vs Github Spec-kit and Environment setup

## GreenField vs BrownField
- GreenField is brand new project. 0-to-1 project
- BrownField is existing project. 1-to-N evolution of existing codebase

## Constitution vs Fluid Model
- Spec-kit enforces strict stage gates via constitution.md
- Openspec prioritizes fast Delta spec iteration

## Anthropic compatible Endpoint
- Configuring Claude Code or Codex CLI to route requests through alternative LLM providers cleanly

---
# Installing OpenSpec

## Vocabulary
- openspec init: interactive bootstrap command that creates openspec/. Installs tool specific skills and commands
- Skills vs commands
 - Skills(.claude/skills/) - Instruct the AI how to execute each workflow step
 - Commands(.claude/commands/) - Expose shotcuts to user
- Context and Rules Injection
 - Prompt constraints from `openspec/config.yaml` injected dynamically by openspec instructions without polluting generated output artifacts

---
mkdir todo-app
cd todo-app
/openspec init --tools cursor
/openspec:propose todo-app Build todo application. CRUD operations on each day task. Each task should have status and label. Status and label should have crud operation rather than hard coding

Essential cli tool kit commands:
openspec list
openspec list --specs
openspec show <spec-name>
openspec status --change <name>
openspec validate <name>
openspec archive <name> --yes
openspec list --json
