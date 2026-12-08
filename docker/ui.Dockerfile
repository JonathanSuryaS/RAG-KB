# Container for the user interface. Roadmap step 3 (see docs/architecture.md).
#
# Depends on the UI choice made at step 2:
#   - Streamlit: python:3.11-slim, install streamlit + requests, run `streamlit run ui/app.py`
#   - Next.js:   node:20-alpine, `npm ci && npm run build`, run `npm start`
# The UI reaches the API through the API_URL environment variable.
#
# TODO (step 3)
