# Personal Wealth · India

A low-touch, rule-based personal finance dashboard for Indian investors, built around a regime-aware **Monthly Sweep Rule**: each month's surplus is routed by a fixed rule that adjusts to how far the Nifty 50 is from its one-year high, with an emergency fund filled first.

The app is read-only. It never places trades; every sweep is a checklist you carry out yourself. Not investment advice.

## What's in this repo

| Path | What it is |
|---|---|
| `site/index.html` | The public demo, with a made-up sample portfolio. This is what Vercel serves. |
| `app/index.html` | The personal version that runs as a Claude artifact and reads holdings from INDmoney and Tickertape. It contains a saved snapshot of a real portfolio, so keep this repo private. |
| `scripts/build_sample.py` | Rebuilds `site/index.html` from `app/index.html`, swapping in the sample portfolio and switching off the connectors. |
| `vercel.json` | Tells Vercel to serve the `site` folder as a static site, with no build step. |

Both pages are single self-contained HTML files with no dependencies to install.

## Updating the public demo

```bash
python3 scripts/build_sample.py
git commit -am "Update demo" && git push
```

Vercel redeploys on every push to `main`.
