# Steam Deals Scanner
## Technical Specification v1.3.0

---

## 1. Overview

| Field          | Value                               |
|----------------|-------------------------------------|
| Project Name   | Steam Deals Scanner                 |
| Description    | Automatically monitor Steam deals ≥80% and free games |
| Status         | Active - Production multi-channel active |
| Estimated Time | 6-8 hours (MVP Core)                |
| Tech Stack     | Python 3.9+                        |
| License        | MIT                                 |

---

## 2. Objective

Automatically monitor public Steam Store APIs to track, isolate, and filter:
- Limited-time free-to-own games
- Deep discount deals matching or exceeding 80%
- Exclusive regional featured storefront offers

Deliver compiled results instantly to the user via a terminal CLI layout, an isolated static HTML dashboard, and synchronized cloud PostgreSQL instances with automatic reactive broadcasting to Telegram, Discord, and Slack channels.

---

## 3. Scope - Included Features (v1.3.0 Architecture)

| ID  | Feature                                 | Priority | Description |
|-----|-----------------------------------------|----------|-------------|
| F01 | Fetch featured storefront categories    | P0       | Core network engine gathering raw API data. |
| F02 | Structural JSON extraction              | P0       | Mapping and normalizing AppIDs, names, and pricing safely. |
| F03 | Dynamic discount threshold filters     | P0       | Drops items that fall below target metrics (default 80%). |
| F04 | Structured console output layout        | P0       | Terminal display with customized itemized spacing. |
| F05 | Isolated local JSON data storage        | P1       | Saves valid API responses to avoid rate limits (`cache/`). |
| F06 | Isolated HTML visual generator          | P1       | Outputs a modern static client dashboard (`reports/`). |
| F07 | Permanent store link generation         | P0       | Automatically appends resolved API storefront URLs. |
| F08 | Temporal validation logging             | P1       | Appends timestamps to track fresh data execution states under `logs/`. |
| F09 | Maximum budget ceiling constraints      | P1       | Filters out high-cost editions via `max_price_threshold`. |
| F10 | Free-to-Play toggle switches           | P1       | Includes or omits zero-price apps via `include_free_to_play`. |
| F11 | Aggressive promotion highlight flags    | P2       | Attributes structural tags for massive drops (`highlight_mega_deal`). |
| F12 | Cloud Relational Database Sync          | P1       | Streams refined deal rows directly to a remote Supabase instance via REST API. |
| F13 | Automated Workflow Orchestration        | P1       | Executes serverless scans once a day at 00:00 UTC via GitHub Actions. |
| F14 | Multi-Channel Broadcast Orchestration  | P1       | Event-driven chat channel notifications (Telegram, Discord, Slack) powered by Supabase row insertion triggers and Make scenarios. |

---

## 4. Scope - Excluded Features (Phase 4+)

| ID  | Feature                     | Justification |
|-----|-----------------------------|---------------|
| E01 | Full alternative scraping   | Public store API is sufficient and reliable. |
| E02 | Official Steam OAuth login  | Not required to read public storefront promotions. |
| E03 | Continuous daemon execution | Serverless scheduled cron execution paths keep processing costs at zero. |

---

## 5. System Architecture

Core Modular Blueprints:
1. `fetcher.py`: Encapsulates HTTP clients, custom request headers, timeouts, and network retry cycles.
2. `parser.py`: Decodes raw response structures into normalized flat list items using safe path traversals.
3. `filter.py`: Executes strict business criteria (pricing caps, discount requirements, free switches).
4. `database.py`: Transmits database payloads safely to remote Supabase endpoints using environment injection tokens.
5. `cache.py` / `reporter.py`: Manages the filesystem-level persistence inside isolated local directories (`cache/`, `reports/`, `logs/`).
6. `Make Scenario (Cloud)`: Listens reactively to newly appended Supabase ledger records and parses layouts to target channel APIs.

Execution Flowchart:
```text
[GitHub Actions Schedule (00:00 UTC)] -> [Load Environment Secrets]
    -> [Query Steam Store Endpoint]
    -> {Connection Stable?} 
         -> [Yes: Process Payload] -> [Save to cache/]
         -> [No: Query Local cache/] -> {Valid Cached File?}
                                          -> [Yes: Process File]
                                          -> [No: Terminate Workflow]
    -> [Run filter.py Business Rules]
    -> [Compile stdout CLI Console View]
    -> [Compile Static Dashboard File inside reports/]
    -> [Post Rows securely via REST API to Supabase PostgreSQL Instance]
         -> [Supabase Table: NEW ROW INSERTED (created_at Trigger)]
              -> [Make Scenario: Watch Records Triggered]
                   -> [Router Splits Traffic Signal]
                        -> [Format & Transmit Markdown to Telegram Bot]
                        -> [Format & Transmit Embed JSON Webhook to Discord]
                        -> [Format & Transmit Block Kit JSON to Slack Channel]
    -> [End Execution Cycle]
```

---

## 6. Target API Endpoints

| Endpoint    | URL                                                    | Purpose                                  |
|-------------|--------------------------------------------------------|------------------------------------------|
| Featured    | https://store.steampowered.com/api/featured/?cc=br     | Regional store showcase item lists       |
| AppDetails  | https://steampowered.com{ID}&fields=price_overview | Deep data queries per unique AppID |

Target Storefront JSON Schema Node Target Example:
```json
{
  "large_capsules": [
    {
      "id": 730,
      "name": "Counter-Strike 2",
      "discounted": true,
      "discount_percent": 85,
      "original_price": 9990,
      "final_price": 1498,
      "header_image": "https://steamstatic.com..."
    }
  ]
}
```

---

## 7. Technology Stack Specifications

| Layer          | Technology       | Target Version |
|----------------|------------------|----------------|
| Core Runtime   | Python           | 3.9+           |
| Network Client | requests         | 2.31.0         |
| Data Structuring| PyYAML           | 6.0.1          |
| Testing Engine  | pytest           | 8.2.2          |
| Cloud Automation| Make (Integromat)| Automation Core|

System Overhead Thresholds:
- CPU Architecture: 1 Core Virtual Environment Runner
- System Memory: 256MB RAM minimum
- Disk Allocation: 50MB Storage limits
- Operating System Support: Linux Environment / macOS Environment / Windows Environment

---

## 8. Error Handling Protocols

| Target Scenario            | Corrective Response Mechanism | System Log Level |
|----------------------------|-------------------------------|------------------|
| Steam Storefront Unstable  | Fallback to localized cache storage immediately | WARNING          |
| Incomplete/Malformed JSON  | Skip corrupted dictionary line, resume loop safely| ERROR            |
| Outbound Network Intercept | Read local cache assets, print console notice   | INFO             |
| Client Rate Limit Trigger  | Parse Retry header information, auto backoff wait| WARNING          |
| Supabase Auth Token Defect | Print fallback notification snippet, finish logs gracefully | WARNING          |

---

## 9. Design and Strategy Choices

| Chosen Strategy      | Rejected Alternative   | Architectural Justification |
|----------------------|------------------------|-----------------------------|
| Python 3.9+ Standard | Node.js Architecture  | Native library ecosystems fit parsing scripts cleaner. |
| Synchronous requests | Asynchronous httpx     | Code remains straightforward, avoiding multi-thread weight. |
| Flat JSON Files      | Local SQLite Instances | Keeps data portable with zero runtime configuration steps. |
| Compiled Reports     | Flask Server Framework | Static deployment files allow fast offline file views. |
| REST Database API Hooks| Native psycopg2 drivers| Communicates via native web ports without bundling binary compilation assets. |

---

## 10. Glossary

| Term           | Architectural Definition                                 |
|----------------|----------------------------------------------------------|
| AppID          | Globally unique numerical game identifier on Steam.      |
| Capsule        | Structural storefront showcase item display metadata.               |
| Featured Deals | API payload containing current regional highlights.      |
| Upsert         | Database mutation policy merging fields on duplicate collisions. |

---

## 11. Project References

- Steam Storefront API Docs: https://wiki.teamfortress.com/wiki/WebAPI
- Steam DB Endpoint Tracker: https://steamlpc.github.io/steamdb-api/

---

## 12. Document Revision History

| Version | Publication Date | Core Author | Modification Log |
|---------|------------------|-------------|------------------|
| 1.0     | 08 Jul 2026      | gapolli     | Baseline project spec sheet template. |
| 1.1     | 08 Jul 2026      | gapolli     | Extended filtering metrics rules (price caps, toggles). |
| 1.2     | 08 Jul 2026      | gapolli     | Added automated crons, isolated directories, and Supabase hooks. |
