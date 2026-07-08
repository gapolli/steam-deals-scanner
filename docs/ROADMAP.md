# Roadmap - Steam Deals Scanner

Project progress tracking dashboard and future development milestones.

---

## Overview

| Item | Status |
|------|--------|
| Project Name | Steam Deals Scanner |
| Current Version | 1.1.0 |
| Start Date | 08 Jul 2026 |
| Current Status | Active - Core codebase translated, features extended, test suite functional |
| Next Steps | Git initialization, Repository publishing |

---

## Current Progress

### Phase 1: Planning and Documentation - COMPLETED

| Task | Status | Observation |
|------|--------|-------------|
| Technical Specification (SPEC.md) | Complete | Updated to align with version 1.1.0 business rules |
| README.md | Complete | Installation steps and system configuration guidelines |
| TROUBLESHOOTING.md | Complete | Environment, API rate limits, and error mitigation guide |
| ROADMAP.md | Complete | This tracking log dashboard |

### Phase 2: Project Architecture Setup - COMPLETED

| File / Directory | Status | Observation |
|-------------------|--------|------------|
| steam-deals-scanner/ | Created | System root path |
| src/ | Created | Implementation source package |
| config/ | Created | Application environment settings mapping |
| docs/ | Created | Markdown knowledge base assets |
| tests/ | Created | Unit testing environment |
| cache/ | Created | Isolated storage directory for local data |
| reports/ | Created | Isolated storage directory for generated dashboards |
| .gitignore | Created | Filters system logs, virtual envs, and cache dumps |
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
| src/cache.py | Complete | Filesystem local cache controller engine |
| src/reporter.py | Complete | Multi-format generator (stdout table & html files) |

### Phase 4: Automated Testing - COMPLETED

| Test Context | Status | Observation |
|--------------|--------|------------|
| venv allocation | Complete | Python environment isolated successfully |
| Dependencies tracking | Complete | Packages synchronized up to version requirements |
| Component entry checks | Complete | Python modules resolve internal relative imports |
| Unit testing suites | Complete | Comprehensive engine validations (`tests/test_scanner.py`) |
| Integration tests | Complete | Configuration integrity validations (`tests/test_integration.py`) |

### Phase 5: Version Control and Publication - PENDING

| Task | Status | Observation |
|------|--------|-------------|
| LICENSE File Generation | Complete | Created under permissive open-source MIT guidelines |
| Git Initialization | Pending | Local tracking state needs assembly |
| First Workspace Commit | Pending | Baseline execution point snapshot deployment |
| Remote Binding Configuration | Pending | Mapping to GitHub account endpoints |
| Code Workspace Push | Pending | Initial branch publication |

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
| 08 Jul 2026 | Markdown documentation translation execution pass |

### Immediate Objectives (Next Steps)

| Step Order | Operational Target | Status | Est. Duration |
|------------|-------------------|--------|---------------|
| 1 | Workspace Git initial tracking pass | Pending | 5 min |
| 2 | Code tree baseline local staging pass | Pending | 5 min |
| 3 | Initial system repository workspace commit | Pending | 5 min |
| 4 | GitHub cloud platform target remote binding | Pending | 5 min |
| 5 | Live production origin branch publishing push | Pending | 5 min |
| **Total** | | | **25 min** |

### Future Milestones (Phase 2+)

| Objective Feature | Priority | Implementation Abstract |
|-------------------|----------|-------------------------|
| Chatbot webhook notifications | P2 | Push alerts out to Discord or Telegram channels |
| Continuous Integration tracking | P2 | Run automation checks via GitHub Actions workflows |
| Containerized isolated builds | P3 | Package system footprint via structured Dockerfiles |
| Interactive project wiki logs | P3 | Expand execution guides directly on GitHub assets |

---

## Operational Execution Metrics

| Target Metric | Current System Value | Target Objective Value |
|---------------|----------------------|-------------------------|
| Validated source files | 7 scripts | 7 scripts |
| Code layout density | ~450 lines | ~600 lines |
| Asset documentation files | 4 structures | 4 structures |
| Automated validation points | 7 coverage states | >= 10 checks |
| Total verification density | 100% green | >= 80% stable pass |

---

## Publication Verification Checklist

### Pre-Publish States

- [x] Isolated venv framework loaded and confirmed active
- [x] Production system library constraints installed
- [x] Application handles default tasks without syntax faults
- [x] Tests generate sandboxed outputs under `cache/` and `reports/`
- [x] Open-source MIT license asset file accounted for
- [x] Documentation manuals fully reviewed and synchronized

### Post-Publish States

- [ ] Target GitHub workspace instance initialized as a public asset
- [ ] Working tree snapshot tracked into workspace history
- [ ] Network location target mapped to local tracking configurations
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
git init
git add .
git commit -m "feat: complete v1.1.0 codebase translation, filtering extension, and multi-test suite integration"
```

---

## Risk Parameters & Mitigation Tactics

| Tracked Threat | Severity Impact | Engineering Mitigation Strategy |
|----------------|-----------------|---------------------------------|
| Steam Storefront Unstable | High | Fallback automatically to files found under `cache/` |
| Store API Key Changes | Medium | Structural logging protocols tracking endpoint failures |
| Outbound Network Block | Medium | Implement smart retry loops with exponential backoff delays |

---

## Design Decisions

| Choice Target | Dropped Alternative | Technical Rationale |
|---------------|---------------------|----------------------|
| Python 3.9+ Ecosystem | Node.js Platform | Rich built-in library structures handle data sorting efficiently. |
| Synchronous operations | Async requests architecture | Simplifies logic flow while matching local CLI runner performance demands. |
| Local flat JSON caching | SQLite Database storage | Eradicates operational data management dependencies completely. |
| Isolated static directory targets | Integrated web framework | Zero continuous system background processing footprints. |

---

## Support Infrastructure

| Access Channel | Specific Use Profile |
|----------------|----------------------|
| GitHub Workspace Issues | Defect identification logs and modification requests |
| GitHub Team Discussions | System capability inquiries and architectural design reviews |

---

## Release Log History

*   **08 Jul 2026** - `v1.1.0` - Completed structural workspace translation pass to English, extended business parameters (pricing cap thresholds, free toggles, mega tags), and decoupled target folders (`cache/` and `reports/`). Authored by @gapolli.
*   **08 Jul 2026** - `v1.0.0` - Initial project specs and modular structural scripts. Authored by @gapolli.

---
Last update: 08 Jul 2026
