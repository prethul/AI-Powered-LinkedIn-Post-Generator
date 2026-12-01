# LinkedIn AI Studio — LangGraph + Streamlit

A futuristic dark-themed Streamlit interface for the sequential LinkedIn post workflow from your `linkedin_post_generation.ipynb`.

## Workflow mapping from your notebook

The notebook defines these fields:

- `input`: user request/topic
- `outline`: topic analysis and outline generated in the first node
- `full_content`: generated LinkedIn post
- `summary`: summary of the generated post

The workflow runs sequentially:

`START -> input (topic analysis) -> full_content (post generation) -> summary -> END`

The interface uses the compiled object named `workflow`.

## Project structure

```text
LinkedIn-Post-Generator/
├── app.py
├── workflow.py
├── .env
├── .env.example
├── .gitignore
└── requirements.txt
```

## Setup

1. Create and activate a virtual environment.

   Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create `.env` from `.env.example` and add your Gemini API key:
   ```env
   GOOGLE_API_KEY=your_actual_api_key
   ```

4. Run:
   ```bash
   streamlit run app.py
   ```

5. Open the local URL Streamlit prints, usually `http://localhost:8501`.

## Important implementation notes

- The notebook's compiled graph is called `workflow`, not `graph`; `app.py` imports `workflow` from `workflow.py`.
- Your notebook's `outline` field receives an `AIMessage` when assigning `llm.invoke(...)` directly. Here the node stores `response.content` as a string so the state matches `PostState` and the interface can display it.
- The UI preferences (tone, language, audience, and length) are composed into the existing `input` string. Your four-field state does not need additional fields.
- The workflow logic follows your notebook's three sequential nodes. The node functions return state updates rather than mutating the incoming state.
- Keep `.env` private. Never commit your Gemini API key to GitHub.

## If your notebook already has its own workflow code

You can either use the included `workflow.py` as the app's workflow module, or adapt the import in `app.py` to point to your own Python module. The imported module must expose a compiled LangGraph object named `workflow`.
