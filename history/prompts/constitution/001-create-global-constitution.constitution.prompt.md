---
id: 001
title: Create Global Constitution for Evolution of Todo
stage: constitution
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /sp.constitution
labels: ["constitution", "governance", "sdd", "phases"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - history/prompts/constitution/001-create-global-constitution.constitution.prompt.md
tests:
  - null
---

## Prompt

/sp.constitution create a single global constitution for the entire "Evolution of Todo" project covering phase 1 through phase5.                                                                                                                This constitution must define:                                                                                            1.Spec-Driven Development as mandatory                                                                                   *no agent may write code without approved and tasks                                                            *All work must follow:Constitution -> Specs-> Plan -> Tasks -> Implement                                            2.Agent Behavior Rules                                                                                                 *no manual coding by humans                                                                                         *no feature invention                                                                                                   *no deviation from approved specifications                                                                       *refinement must occur at spec level,not code level.                                                                  3.phase Governance                                                                                                                                                    *each phase is strictly scoped by its specification                                                                                                                 *future-phase features must never leak into earlire phases                                                                                    *architecture may evolve through updated specs and plan                                                                           4.Technology Constraints                                                                                                       *python for backend                                                                                       *nextjs for frontend (later phases)                                                             *fastapi,sqlmodel,neon db                                                                                                   *openai agents sdk,mcp                                                                                                           *docker,kubernetes,kafka,dapr(later phases)                                                                                                                    5.Quality Principles                                                              *clean architecture                                                                                                                                 *stateless services where required                                                                                                                                                                                            *clear separation of concerns                                                                             *cloud-native readiess                                                                                                                       This constitution must remain stable across all phases and act as the supreme governing document for all agents.

## Response snapshot

Created comprehensive global constitution at `.specify/memory/constitution.md` covering:

1. **Spec-Driven Development (SDD) - MANDATORY**: Established the "Iron Law" - no agent may write code without approved spec and tasks. Defined canonical workflow: Constitution → Spec → Plan → Tasks → Implement with explicit approval gates.

2. **Agent Behavior Rules**: Documented prohibited actions (no manual coding, no feature invention, no spec deviation, no code-level refinement) and required behaviors (spec/plan/task verification, change propagation through specs).

3. **Phase Governance**: Defined Phase 1-5 scope boundaries, feature leakage prevention rules, and architecture evolution process through specs/plans/ADRs.

4. **Technology Constraints**: Documented full stack by phase - Python/FastAPI/SQLModel/Neon for backend, Next.js/Tailwind for frontend (Phase 3+), OpenAI Agents SDK/MCP for AI, Docker/Kubernetes/Kafka/Dapr for infrastructure (Phase 5).

5. **Quality Principles**: Established clean architecture layers, separation of concerns, stateless services requirement, cloud-native readiness criteria, testing requirements (80% coverage), and code quality standards.

6. **Governance**: Constitution authority, amendment process, conflict resolution hierarchy, compliance verification, ADR requirements.

7. **Phase Feature Matrix**: Clear table showing which features belong to which phases.

## Outcome

- Impact: Supreme governing document created for all agents and phases
- Tests: N/A - constitution document
- Files: 1 created (.specify/memory/constitution.md)
- Next prompts: Create Phase 1 spec, define feature specs following SDD workflow
- Reflection: Constitution establishes clear boundaries and workflow that all agents must follow unconditionally

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Apply constitution to Phase 1 spec creation
