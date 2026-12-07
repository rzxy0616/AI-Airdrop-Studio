# AI Airdrop Studio

Free-first Web3 activity tracker. It lists public campaign hubs, flags obvious risks, tracks tasks, and separates estimates from confirmed receipts.

## Safety
- No deposits, token purchases, paid mints, or paid boosts.
- Never store seed phrases, private keys, wallet passwords, or signing credentials.
- No automated wallet signing, approvals, swaps, or transactions.
- Points and unclaimed allocations are not received funds. Mark USDT received only after independently verifying the wallet transaction.
- Campaigns remain unverified until you check their official domain and requirements.

## MVP
- Curated campaign directory; entries are discovery links, not verified live rewards.
- Risk checks for deposits, purchases, seed phrases, unlimited approvals, and suspicious URLs.
- JSON task ledger and mobile-friendly dashboard.
- GitHub Actions scheduled directory scan. It does not operate your OKX wallet.

Run: `python -m app.scanner`

Dashboard: open `docs/index.html`; GitHub Pages can publish the `/docs` folder.

Add campaigns in `data/opportunities.json`; keep status `needs_review` until manually verified. Record tasks in `data/tasks.json`.
