# Automation - Weekly SAA-C03 Updates

This folder powers the **weekly auto-update** of exam-relevant news and community
questions, so you get everything in one place without manual searching.

## What it does
`fetch_saa_updates.py` collects recent items from public, ToS-friendly sources:

- **AWS What's New** RSS - official service changes
- **AWS News Blog** RSS - official deep dives
- **Reddit r/AWSCertifications** (top of week) - real candidate questions / concerns
- **Stack Overflow** `[amazon-web-services]` (recent) - practical problems

It writes a dated digest to `../updates/<YEAR>-W<week>.md` and refreshes
`../updates/README.md`. Only **titles, links and short summaries** are stored -
never full third-party content and never real exam questions.

## Run it locally
```bash
pip install -r automation/requirements.txt
python automation/fetch_saa_updates.py
```

## Run it automatically (your GitHub "agent")
`.github/workflows/weekly-saa-updates.yml` runs every **Monday 06:00 UTC** (and on
demand via the *Run workflow* button). It runs the collector and opens a **Pull
Request** with the new digest - so you review before anything is published.

> Be a good API citizen: the script sends a descriptive User-Agent, requests small
> pages, and runs weekly. Don't lower the schedule or scrape aggressively. Add new
> sources via their official API / RSS only.
