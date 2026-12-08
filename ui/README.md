# ui/

The user interface (roadmap step 2). It calls the API in `api/`; it does not import `src/` directly.

**Planned features**
- Chat interface with history
- The cited PDF page shown as an image, with the answer's number highlighted
- Answer streaming, so text appears while it's written
- Company and year pickers, and example questions
- A clean layout: answer + sources first; research details (search/reranker ranks, rewrite) in a
  separate "Debug" view
- A benchmark tab: the experiment progression and per-question results

**To decide at step 2:** Streamlit (faster to build, Python only) or Next.js/React (fully custom look,
stronger as a portfolio item, about twice the work). A first Streamlit draft is kept on the
`streamlit-app` branch for reference.
