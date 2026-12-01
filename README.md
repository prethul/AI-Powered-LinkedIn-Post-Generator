<div align="center">

# ✨ LinkedIn AI Studio

### AI-Powered LinkedIn Post Generator — built with LangGraph, Gemini & Streamlit

Turn a rough idea into a polished, ready-to-publish LinkedIn post in seconds.

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://linkedln-post-generator08.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_2.5_Flash-4285F4?style=flat-square&logo=googlegemini&logoColor=white)

**🔗 Try it live: [linkedln-post-generator08.streamlit.app](https://linkedln-post-generator08.streamlit.app/)**

</div>

---

## 📖 Overview

**LinkedIn AI Studio** is a multi-step AI content generator. Instead of asking an LLM to write a post in one shot, it runs a **sequential LangGraph workflow** that first plans the post, then writes it, and finally summarizes it. This gives more structured, focused and consistent results.

The app comes with a modern dark-themed Streamlit interface where you describe your topic, set your preferences, and get a finished post along with its outline and a short summary.

## 🚀 Features

- **🧠 3-step LangGraph pipeline** — topic analysis → post generation → summary
- **🎛️ Customizable output** — control tone, language, target audience and post length from the UI
- **📝 Publish-ready posts** — strong hook, short readable paragraphs, closing question/CTA and 3–5 hashtags
- **🔍 Transparent process** — see the generated outline and summary alongside the final post
- **🛡️ No made-up facts** — prompts explicitly forbid inventing personal achievements, experiences, statistics or sources
- **🌙 Futuristic dark UI** — clean, responsive Streamlit interface
- **⚡ Fast** — powered by Gemini 2.5 Flash

## 🔄 How It Works

The workflow shares a single state (`PostState`) across three sequential nodes:

```mermaid
flowchart LR
    A([START]) --> B["🧭 analyze_topic<br/><i>outline</i>"]
    B --> C["✍️ generate_full_content<br/><i>full_content</i>"]
    C --> D["📌 generate_summary<br/><i>summary</i>"]
    D --> E([END])
```

| Node | Role | Writes to state |
|------|------|-----------------|
| `analyze_topic` | Acts as a content strategist — extracts the central message, reader takeaway, opening angle, 3–5 main points and a closing direction | `outline` |
| `generate_full_content` | Acts as a LinkedIn ghostwriter — turns the outline into a final post with hook, formatting and hashtags | `full_content` |
| `generate_summary` | Condenses the final post into a 2–4 sentence summary | `summary` |

**Shared state**

```python
class PostState(TypedDict, total=False):
    input: str          # user request / topic (+ tone, language, audience, length)
    outline: str        # structured outline from node 1
    full_content: str   # final LinkedIn post from node 2
    summary: str        # short summary from node 3
```

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend / UI | [Streamlit](https://streamlit.io/) |
| Workflow orchestration | [LangGraph](https://github.com/langchain-ai/langgraph) |
| LLM | Google Gemini 2.5 Flash via [`langchain-google-genai`](https://python.langchain.com/docs/integrations/chat/google_generative_ai/) |
| Config | `python-dotenv` |
| Language | Python |

## 📁 Project Structure

```
AI-Powered-LinkedIn-Post-Generator/
├── app.py              # Streamlit UI
├── workflow.py         # LangGraph workflow (nodes, state, compiled graph)
├── requirements.txt    # Python dependencies
├── .gitignore
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.10 or higher
- A free [Google Gemini API key](https://aistudio.google.com/app/apikey)

### 1. Clone the repository

```bash
git clone https://github.com/prethul/AI-Powered-LinkedIn-Post-Generator.git
cd AI-Powered-LinkedIn-Post-Generator
```

### 2. Create and activate a virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_actual_api_key
```

> ⚠️ Keep `.env` private. It is already covered by `.gitignore` — never commit your API key to GitHub.

### 5. Run the app

```bash
streamlit run app.py
```

Open the local URL Streamlit prints (usually `http://localhost:8501`).

## 💡 Usage

1. Enter your topic or a rough idea for the post.
2. Choose your **tone**, **language**, **target audience** and **length**.
3. Click generate.
4. Review the outline, the final post and the summary — then copy the post to LinkedIn.

## ☁️ Deployment

The app is deployed on **Streamlit Community Cloud**:
👉 **https://linkedln-post-generator08.streamlit.app/**

To deploy your own copy:

1. Fork this repository.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and create a new app from your fork (`app.py` as the main file).
3. Under **Advanced settings → Secrets**, add:
   ```toml
   GOOGLE_API_KEY = "your_actual_api_key"
   ```
4. Deploy.

## 🔧 Implementation Notes

- The compiled graph is exposed as `workflow` in `workflow.py`, and `app.py` imports it from there.
- The Gemini client is created **lazily**, so the app can load and show a clear configuration error if the API key is missing instead of crashing on import.
- LLM responses are normalized to plain text with a helper, so the UI always receives strings that match `PostState`.
- UI preferences (tone, language, audience, length) are composed into the single `input` string, keeping the state minimal.
- Node functions return state updates instead of mutating the incoming state.

## 🗺️ Future Improvements

- Multiple post variations per request
- Post history and export options
- Image / carousel idea suggestions
- Support for additional LLM providers

## 🤝 Contributing

Contributions, issues and feature requests are welcome! Feel free to open an issue or submit a pull request.

## 👤 Author

**Dipto Howlader Prethul**
Final-year CSE student · AI/ML Engineering

[![GitHub](https://img.shields.io/badge/GitHub-prethul-181717?style=flat-square&logo=github)](https://github.com/prethul)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Dipto_Howlader_Prethul-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/dipto-howlader-prethul-603808333/)

---

<div align="center">

⭐ If you found this project useful, consider giving it a star!

</div>
