# GlanceAI — One-Tap AI Home Screen & Lock Screen Widgets
Live Link http://203.252.136.17:60501/

Guide Video https://drive.google.com/file/d/1UPP0o2Vv3yoCTlqXS2y7D9MQtzX-lNOC/view?usp=sharing

GlanceAI is a 4-page Python Flask web application for a mobile and desktop AI widget startup. Users can explore 35+ one-tap AI widgets (Voice-to-Action, Snap & Translate, Daily Briefing, Custom Shortcuts), compare pricing plans (Free, Pro, Teams), and join the waitlist saved in SQLite.

## Features
- **Home (`/`)**: Hero section with phone widget mockup and value proposition.
- **Features (`/features`)**: Dynamic Jinja2 loop displaying the 4 core AI widgets.
- **Pricing (`/pricing`)**: Monthly/Yearly interactive toggle for Free, Pro, and Teams plans.
- **Contact (`/contact`)**: Waitlist signup form with validation saved to SQLite (`waitlist.db`).

## Runtime Environment
- Python 3.x
- Flask 3.0.3
- SQLite3 (built-in)

## How to Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --host=0.0.0.0 --port=60501
```
