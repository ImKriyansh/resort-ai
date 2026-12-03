# RE:SORT — Waste smarter. Waste less.

RE:SORT is an Indian waste-segregation intelligence prototype. It is designed around four primary streams: **wet, dry, sanitary and special-care**. Material type (paper, plastic, metal, glass, etc.) is a secondary identification layer.

## Current build

- Microsoft Fluent-inspired responsive workspace with light/dark themes
- Image upload, drag-and-drop and camera capture
- Flask API with SQLite-backed scan submission history
- Activity dashboard with honest empty states and stream chart
- Sorting knowledge-base assistant with conservative disposal guidance
- Five-question sorting challenge with locally stored EcoPoints

## Important implementation status

**Image classification is not implemented yet.** The scanner currently accepts and records an image, then clearly reports that the model is pending. It does not invent a category or confidence score. The assistant is currently a small rule-based knowledge base, not a generative AI model. Dashboard counts come from recorded submissions; no environmental impact or waste-weight claims are fabricated. EcoPoints are prototype challenge points stored in the browser.

Disposal rules can vary by municipality and collection provider. Batteries, bulbs and e-waste need separate, appropriate collection routes; do not place them in ordinary wet waste.

## Run in GitHub Codespaces

```bash
pip install -r requirements.txt
python run.py
```

Open forwarded port **5000**. The app creates its SQLite database and uploads folder under `data/` automatically.

## Project structure

```text
app/
  __init__.py
  routes.py
  templates/index.html
  static/css/style.css
  static/js/main.js
services/
  rules.py
data/                 # generated locally; not committed
requirements.txt
run.py
```

## Next engineering milestones

1. Build and validate a labelled Indian waste-image dataset.
2. Train and evaluate a lightweight image classifier; report per-class metrics and uncertainty.
3. Connect model inference to the scan API and persist only validated classifications.
4. Add user accounts and server-side challenge/points persistence.
5. Integrate a grounded conversational model and verified local collection information.
6. Add automated tests, upload hardening, rate limiting and deployment configuration.

Target accuracy is a development objective, not a measured result. Do not present it as achieved until evaluation supports the claim.
