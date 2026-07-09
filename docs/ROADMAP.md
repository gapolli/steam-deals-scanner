# Roadmap - Steam Deals Scanner

Project progress tracking dashboard and future development milestones.

---

## Overview

| Item | Status |
|------|--------|
| Project Name | Steam Deals Scanner |
| Current Version | 1.3.0 |
| Start Date | 08 Jul 2026 |
| Current Status | Active - Multi-channel alerts live, 11 tests green |
| Next Steps | Version control staging snapshot update |

---

## Current Progress

### Phase 1: Planning and Documentation - COMPLETED

| Task | Status | Observation |
|------|--------|-------------|
| Technical Specification (SPEC.md) | Complete | Updated to align with version 1.3.0 reactive broadcasting rules |
| README.md | Complete | Installation steps and system configuration guidelines |
| TROUBLESHOOTING.md | Complete | Environment, API rate limits, and Supabase error guide |
| API_DOCS.md | Complete | Documented Steam categories and price endpoints contracts |
| ROADMAP.md | Complete | This tracking log dashboard |

### Phase 2: Project Architecture Setup - COMPLETED

| File / Directory | Status | Observation |
|-------------------|--------|------------|
| steam-deals-scanner/ | Created | System root path |
| .github/workflows/scanner.yml | Created | GitHub Actions automated cron definition asset |
| src/ | Created | Implementation source package |
| config/ | Created | Application environment settings mapping |
| docs/ | Created | Markdown knowledge base assets |
| tests/ | Created | Unit and integration testing environment |
| tools/ | Created | Isolated storage directory for helper scripts |
| cache/ | Created | Isolated storage directory for local data |
| logs/ | Created | Isolated storage directory for local execution traces |
| reports/ | Created | Isolated storage directory for generated dashboards |
| .gitignore | Created | Refined filter rules preventing tracking leaks |
| requirements.txt | Created | Application dependencies mapping |
| config/config.yaml | Created | Functional scanner business settings |

### Phase 3: Core Source Code - COMPLETED

| File | Status | Observation |
|------|--------|------------|
| src/__init__.py | Complete | Package entry state tracking |
| src/main.py | Complete | Core runtime execution workflow engine |
| src/fetcher.py | Complete | Outbound HTTP network client configuration |
| src/parser.py | Complete | Data normalizer with safe node parsing logic |
| src/filter.py | Complete | Business rules processor (caps, toggles, mega deals) |
| src/database.py | Complete | Supabase PostgreSQL REST connection interface link |
| src/cache.py | Complete | Filesystem local cache controller engine |
| src/reporter.py | Complete | Multi-format generator (stdout table & html reports) |

### Phase 4: Automated Testing - COMPLETED

| Test Context | Status | Observation |
|--------------|--------|------------|
| venv allocation | Complete | Python environment isolated successfully |
| Dependencies tracking | Complete | Packages synchronized up to version requirements |
| Component entry checks | Complete | Python modules resolve internal relative imports |
| Unit testing suites | Complete | 10 memory mock assertions (`tests/test_scanner.py`) |
| Integration tests | Complete | 1 file structure syntax check (`tests/test_integration.py`) |

### Phase 5: Version Control, Database and Cloud Broadcasting - COMPLETED

| Task | Status | Observation |
|------|--------|-------------|
| LICENSE File Generation | Complete | Created under permissive open-source MIT guidelines |
| Git Initialization | Complete | Repository active and synchronized with remote location |
| Workspace Sanity Purge | Complete | Flushed local logs and accidental report file tracking leaks |
| Environment Secret Binding | Complete | Injected server tokens via secure environment parameters |
| Supabase Row-Level Policy | Complete | Enabled public inserts and updates via RLS constraints |
| Make Scenario Routing | Complete | Real-time broadcast setup for Telegram, Discord, and Slack |

---

## Milestone Timelines

### Completed Benchmarks

| Milestone Target Date | Achieved Objective |
|-----------------------|--------------------|
| 08 Jul 2026 | Technical system specifications (v1.0.0 Architecture Core) |
| 08 Jul 2026 | Base directory organization structure setup |
| 08 Jul 2026 | Dependency constraints and application environment configurations |
| 08 Jul 2026 | Initial modular script builds (`fetcher`, `parser`, `cache`, `reporter`) |
| 08 Jul 2026 | Feature expansions (budget capping, free toggles, mega tags) |
| 08 Jul 2026 | Multi-suite environment test writing (unit & integration coverage) |
| 08 Jul 2026 | Complete structure translation pass to English |
| 08 Jul 2026 | Purged file tracking leaks and added `tools/` helper layout |
| 08 Jul 2026 | Implemented automated single-day schedule rules via GitHub Actions |
| 08 Jul 2026 | Connected relational database persistence layer with Supabase API hooks |
| 08 Jul 2026 | Expanded test framework array coverage to 11 green tests |
| 09 Jul 2026 | Configured event-driven Make (Integromat) routing scenario [v1.3.0] |
| 09 Jul 2026 | Deployed functional real-time bots for Telegram, Discord, and Slack |

### Future Milestones (Phase 4+)

| Objective Feature | Priority | Implementation Abstract |
|-------------------|----------|-------------------------|
| Containerized isolated builds | P2 | Package system footprint via structured Dockerfiles |
| Interactive project wiki logs | P3 | Expand execution guides directly on GitHub assets |

---

## Operational Execution Metrics

| Target Metric | Current System Value | Target Objective Value |
|---------------|----------------------|-------------------------|
| Validated source files | 8 scripts | 8 scripts |
| Code layout density | ~550 lines | ~600 lines |
| Asset documentation files | 5 structures | 5 structures |
| Automated validation points | 11 coverage states | 11 checks |
| Total verification density | 100% green | 100% stable pass |

---

## Publication Verification Checklist

### Pre-Publish States

- [x] Isolated venv framework loaded and confirmed active
- [x] Production system library constraints installed
- [x] Application handles default tasks without syntax faults
- [x] Tests generate sandboxed outputs under `cache/`, `reports/`, and `logs/`
- [x] Open-source MIT license asset file accounted for
- [x] Standalone smoke test tool validates live database write transactions
- [x] Documentation manuals fully reviewed and synchronized

### Post-Publish States

- [x] Target GitHub workspace instance initialized as a public asset
- [x] Staging sanitation rules updated inside `.gitignore` files
- [x] Remote secure workflow secrets deployed for automation pipelines
- [x] Live notifications confirmed on Telegram, Discord, and Slack channels
- [ ] Push synchronization executed to origin target location without errors

---

## Final Validation Guidelines

Environment Verifications:
```bash
python --version
pip list
which python
ls -la
```

Code Integration Verifications:
```bash
python -m src.main --help
python -m pytest
```

Repository Publication Verifications:
```bash
git status
git add .
git commit -m "feat: complete v1.3.0 reactive cloud broadcasting, supabase database sync, and 11 green tests"
```

---

## Risk Parameters & Mitigation Tactics

| Tracked Threat | Severity Impact | Engineering Mitigation Strategy |
|----------------|-----------------|---------------------------------|
| Steam Storefront Unstable | High | Fallback automatically to files found under `cache/` |
| Store API Key Changes | Medium | Structural logging protocols tracking endpoint failures |
| Outbound Network Block | Medium | Implement smart retry loops with exponential backoff delays |
| Database Token Exposure | Critical | Isolate keys away from source tracking via environment params |

---

## Design Decisions

| Choice Target | Dropped Alternative | Technical Rationale |
|---------------|---------------------|----------------------|
| Python 3.9+ Ecosystem | Node.js Platform | Rich built-in library structures handle data sorting efficiently. |
| Synchronous operations | Async requests architecture | Simplifies logic flow while matching local CLI runner performance demands. |
| Local flat JSON caching | SQLite Database storage | Eradicates operational data management dependencies completely. |
| Isolated static directory targets | Integrated web framework | Zero continuous system background processing footprints. |
| REST Database API endpoints | Relational SQL drivers | Eradicates compiling native library constraints in cloud run pipelines. |
| Reactive Make Routing | In-app notification engine | Decouples notification channels from the core Python parser script weight. |

---

## Support Infrastructure

| Access Channel | Specific Use Profile |
|----------------|----------------------|
| GitHub Workspace Issues | Defect identification logs and modification requests |
| GitHub Team Discussions | System capability inquiries and architectural design reviews |

---

## Release Log History

*   **09 Jul 2026** - `v1.3.0` - Implemented event-driven cloud broadcasting via Make (Integromat). Validated live production alerts on Telegram Bot. Structured pipeline integrations for Discord and Slack webhooks. Updated schema configurations for public Row-Level Security policies. Authored by @gapolli.
*   **08 Jul 2026** - `v1.2.0` - Deployed daily automation pipelines on GitHub Actions. Extended database sync mechanisms with cloud Supabase REST structures. Sandboxed testing data across isolated file systems (`cache/`, `reports/`, `logs/`). Expanded test suite coverage array matrix to 11 assertions. Authored by @gapolli.
*   **08 Jul 2026** - `v1.1.0` - Completed structural workspace translation pass to English, extended business parameters (pricing cap thresholds, free toggles, mega tags). Authored by @gapolli.
*   **08 Jul 2026** - `v1.0.0` - Initial project specs and modular structural scripts. Authored by @gapolli.

---
Last update: 09 Jul 2026