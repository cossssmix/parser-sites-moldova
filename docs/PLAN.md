# PLAN

## Phase 1 - Bootstrap (done)

- Git + GitHub repo, uv project, Pydantic models, async architecture.
- Research shops, GitHub parsers, Cloudflare bypass.

## Phase 2 - Validate bypass

- [x] Test tiered fetcher against Darwin (Cloudflare) -> 403 challenge detected.
- [x] Test against Maximum (no CF) -> 200 OK.
- [x] camoufox runtime download attempted; timed out in env (pending).
- [x] Dedicated parsers: Ultra, Maximum, NeoComputer, Accent, Netshop, Megashop, DoxyTerra, Atehno, Smart, Darwin, Enter, Bomba, Xstore, Geek, Adamo, PandaShop, Cactus, Comtel (18/25). Remaining shops use generic scraper (CF/JS-rendered or no parseable search results in this environment).

## Phase 3 - Dedicated parsers (batch 1)

- [ ] Ultra (B2B API)
- [ ] Maximum, ALO, Smart.md, Fantastic, TUD (nginx)
- [ ] NeoComputer, Accent, Unicom (OpenCart)
- [ ] Netshop, Megashop (WordPress)
- [ ] Bilgicom (Bitrix), DoxyTerra (Horoshop), Comtel (Laravel)

## Phase 4 - Cloudflare shops (batch 2)

- Darwin, Enter, Bomba, Xstore, PandaShop, Cactus, Geek, ITUNEXX, Adamo, OpenBox, Megashop CF.

## Phase 5 - Ranking + reporting

- [ ] Laptop spec extraction (CPU, RAM, storage, GPU, screen).
- [ ] Value ranking and export (CSV/JSON).

## Phase 6 - Tests + CI

- [ ] Parser unit tests with saved HTML fixtures.
- [ ] GitHub Actions (ruff, mypy, pytest).