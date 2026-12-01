import streamlit as st
from workflow import workflow


st.set_page_config(
    page_title="LinkedIn AI Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Futuristic dark interface styling ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    :root {
        --bg: #080b14;
        --panel: rgba(17, 24, 39, 0.78);
        --panel-strong: rgba(20, 29, 48, 0.92);
        --line: rgba(148, 163, 184, 0.17);
        --muted: #9aa8bd;
        --text: #edf4ff;
        --cyan: #55d6ff;
        --violet: #9b8cff;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(ellipse at 12% 0%, rgba(67, 56, 202, .20), transparent 33%),
          radial-gradient(ellipse at 90% 8%, rgba(14, 165, 233, .14), transparent 30%),
          linear-gradient(145deg, #080b14 0%, #0b1020 48%, #090d18 100%);
        color: var(--text);
    }
    [data-testid="stHeader"] { background: rgba(8, 11, 20, 0.55); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(13, 19, 34, .98), rgba(9, 13, 24, .98));
        border-right: 1px solid var(--line);
    }
    [data-testid="stSidebar"] > div { padding-top: 1.6rem; }
    .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1280px; }

    .brand-pill {
        display: inline-flex; align-items: center; gap: 8px;
        padding: 7px 12px; border: 1px solid rgba(85,214,255,.25);
        border-radius: 999px; color: #b8eeff; background: rgba(14,165,233,.08);
        font-size: 12px; letter-spacing: .10em; text-transform: uppercase;
        font-weight: 700;
    }
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(2.4rem, 5vw, 4.25rem);
        line-height: 1.02; letter-spacing: -.055em; font-weight: 700;
        margin: 18px 0 12px 0; color: #f5f8ff;
    }
    .gradient-text {
        background: linear-gradient(95deg, #62d9ff 5%, #9b8cff 52%, #d3a4ff 95%);
        -webkit-background-clip: text; background-clip: text; color: transparent;
    }
    .hero-sub {
        color: #a8b5c9; max-width: 720px; font-size: 1.02rem; line-height: 1.7;
    }
    .section-kicker {
        color: #7ddfff; font-size: 11px; font-weight: 700;
        letter-spacing: .16em; text-transform: uppercase; margin-bottom: 8px;
    }
    .glass-card {
        background: linear-gradient(145deg, rgba(21,31,51,.88), rgba(13,19,33,.82));
        border: 1px solid var(--line); border-radius: 20px;
        padding: 20px 22px; box-shadow: 0 16px 50px rgba(0,0,0,.18);
    }
    .metric-label { color: #93a3ba; font-size: 12px; margin-bottom: 5px; }
    .metric-value { color: #f0f6ff; font-family: 'Space Grotesk', sans-serif;
                    font-size: 1.55rem; font-weight: 700; }
    .small-muted { color: #93a3ba; font-size: .88rem; line-height: 1.55; }
    div[data-testid="stForm"] {
        background: rgba(15, 22, 38, .74);
        border: 1px solid var(--line); border-radius: 20px;
        padding: 22px 22px 12px 22px;
    }
    .stTextArea textarea, .stTextInput input {
        background: rgba(5, 10, 22, .72) !important;
        color: #eaf3ff !important;
        border: 1px solid rgba(148,163,184,.22) !important;
        border-radius: 12px !important;
    }
    .stTextArea textarea:focus, .stTextInput input:focus {
        border-color: rgba(85,214,255,.65) !important;
        box-shadow: 0 0 0 1px rgba(85,214,255,.18) !important;
    }
    div[data-baseweb="select"] > div {
        background: rgba(5, 10, 22, .72) !important;
        border: 1px solid rgba(148,163,184,.22) !important;
        border-radius: 11px !important;
    }
    .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
        border: 1px solid rgba(85,214,255,.42) !important;
        border-radius: 12px !important;
        color: #06111d !important;
        background: linear-gradient(100deg, #62d9ff, #a79aff) !important;
        font-weight: 700 !important;
        min-height: 2.8rem;
        transition: all .2s ease;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 8px 28px rgba(85,214,255,.16);
        border-color: rgba(255,255,255,.65) !important;
    }
    div[data-testid="stTabs"] button {
        color: #aebbd0 !important;
        font-weight: 600 !important;
    }
    div[data-testid="stTabs"] button[aria-selected="true"] {
        color: #7ddfff !important;
    }
    .result-heading {
        font-family: 'Space Grotesk', sans-serif; font-size: 1.45rem;
        font-weight: 700; color: #edf5ff; margin: 0;
    }
    .status-dot {
        display:inline-block; width:8px; height:8px; border-radius:50%;
        background:#56e3b2; box-shadow:0 0 12px rgba(86,227,178,.8);
        margin-right:8px;
    }
    hr { border-color: rgba(148,163,184,.15) !important; }
    </style>
    """,
    unsafe_allow_html=True,
)


def safe_text(value):
    """Return a display-safe string for workflow values."""
    if value is None:
        return ""
    return str(value).strip()


# ---------- Sidebar ----------
with st.sidebar:
    st.markdown(
        """
        <div style="display:flex;align-items:center;gap:10px;margin-bottom:18px;">
          <div style="width:38px;height:38px;border-radius:12px;
                      display:flex;align-items:center;justify-content:center;
                      background:linear-gradient(135deg,#55d6ff,#9b8cff);
                      color:#07111d;font-size:20px;font-weight:900;">✦</div>
          <div>
            <div style="font-weight:800;color:#eef5ff;font-size:16px;">LINKEDIN AI</div>
            <div style="font-size:10px;letter-spacing:.16em;color:#8ea1bb;">CONTENT STUDIO</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("### Creation settings")
    tone = st.selectbox(
        "Writing tone",
        ["Professional", "Conversational", "Thought leadership", "Educational", "Personal storytelling"],
    )
    language = st.selectbox("Language", ["English", "Bangla", "Bangla-English"])
    audience = st.selectbox(
        "Target audience",
        ["AI/ML professionals", "Software developers", "Recruiters and hiring managers", "Students and learners", "General professional audience"],
    )
    length = st.selectbox("Post length", ["Concise", "Standard", "Detailed"], index=1)
    st.markdown("---")
    st.markdown(
        """
        <div class="small-muted">
          <b style="color:#dceaff;">Powered by your workflow</b><br>
          Topic analysis → Post writing → Summary<br><br>
          <span style="color:#6f829d;">LangGraph · Gemini</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------- Hero ----------
st.markdown('<div class="brand-pill">✦ &nbsp; YOUR AI WRITING WORKSPACE</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-title">Turn your ideas into<br><span class="gradient-text">meaningful LinkedIn posts.</span></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="hero-sub">Give your idea a voice. Your LangGraph workflow analyzes the topic, '
    'crafts a publish-ready post, and prepares a concise summary.</div>',
    unsafe_allow_html=True,
)
st.write("")


# ---------- Input form ----------
left, right = st.columns([1.35, 0.85], gap="large")

with left:
    st.markdown('<div class="section-kicker">01 / CREATE YOUR POST</div>', unsafe_allow_html=True)
    with st.form("linkedin_post_form", clear_on_submit=False):
        topic = st.text_area(
            "What do you want to post about?",
            placeholder="Example: I recently started learning LangGraph and built my first sequential AI workflow...",
            height=155,
        )
        extra_context = st.text_area(
            "Additional context (optional)",
            placeholder="Add your experience, key points, project details, or the message you want readers to remember...",
            height=95,
        )
        submitted = st.form_submit_button("✦  Generate LinkedIn post", use_container_width=True)

with right:
    st.markdown('<div class="section-kicker">02 / WORKFLOW PREVIEW</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="glass-card">
          <div style="font-size:13px;color:#7ddfff;font-weight:700;letter-spacing:.12em;">SEQUENTIAL PIPELINE</div>
          <div style="margin-top:18px;">
            <div style="display:flex;gap:12px;align-items:center;margin-bottom:17px;">
              <div style="width:30px;height:30px;border-radius:10px;background:rgba(85,214,255,.13);
                          color:#72ddff;display:flex;align-items:center;justify-content:center;">01</div>
              <div><b style="color:#eaf3ff;">Topic analysis</b><div class="small-muted">Understand the idea and build an outline</div></div>
            </div>
            <div style="height:17px;border-left:1px dashed rgba(125,223,255,.42);margin:-10px 0 0 14px;"></div>
            <div style="display:flex;gap:12px;align-items:center;margin-bottom:17px;">
              <div style="width:30px;height:30px;border-radius:10px;background:rgba(155,140,255,.13);
                          color:#b3a8ff;display:flex;align-items:center;justify-content:center;">02</div>
              <div><b style="color:#eaf3ff;">Post generation</b><div class="small-muted">Write a polished LinkedIn post</div></div>
            </div>
            <div style="height:17px;border-left:1px dashed rgba(155,140,255,.42);margin:-10px 0 0 14px;"></div>
            <div style="display:flex;gap:12px;align-items:center;">
              <div style="width:30px;height:30px;border-radius:10px;background:rgba(86,227,178,.12);
                          color:#70e9bd;display:flex;align-items:center;justify-content:center;">03</div>
              <div><b style="color:#eaf3ff;">Summary generation</b><div class="small-muted">Extract the central message</div></div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.markdown(
        """
        <div class="glass-card">
          <div style="color:#eaf3ff;font-weight:700;margin-bottom:7px;">A better post starts with context.</div>
          <div class="small-muted">Share real details from your own learning or work. The generator is instructed not to invent achievements or personal experiences.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------- Run workflow ----------
if submitted:
    if not topic.strip():
        st.warning("Please enter a topic or idea before generating your post.")
    else:
        composed_input = f"""
Create a LinkedIn post using these preferences.

Topic / main idea:
{topic.strip()}

Additional context:
{extra_context.strip() if extra_context.strip() else "No additional context provided."}

Writing tone: {tone}
Language: {language}
Target audience: {audience}
Desired length: {length}

Important: Preserve the user's meaning. Do not invent personal experiences,
achievements, statistics, or facts that were not provided.
"""
        try:
            with st.spinner("Your LangGraph workflow is running — analyzing, writing, and summarizing..."):
                result = workflow.invoke({"input": composed_input})

            st.session_state["post_result"] = {
                "outline": safe_text(result.get("outline")),
                "full_content": safe_text(result.get("full_content")),
                "summary": safe_text(result.get("summary")),
            }
            st.session_state["post_topic"] = topic.strip()
            st.success("Your LinkedIn post is ready.")
        except Exception as exc:
            st.error(
                "The workflow could not complete. Check that your Gemini API key is configured "
                "and that your dependencies are installed."
            )
            with st.expander("Technical details"):
                st.exception(exc)


# ---------- Results ----------
result = st.session_state.get("post_result")
if result:
    st.write("")
    st.markdown('<div class="section-kicker">03 / GENERATED CONTENT</div>', unsafe_allow_html=True)
    st.markdown('<p class="result-heading">Your content is ready</p>', unsafe_allow_html=True)
    post = result.get("full_content", "")
    words = len(post.split())
    chars = len(post)
    read_time = max(1, round(words / 200)) if words else 0

    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(f'<div class="glass-card"><div class="metric-label">WORDS</div><div class="metric-value">{words}</div></div>', unsafe_allow_html=True)
    with m2:
        st.markdown(f'<div class="glass-card"><div class="metric-label">CHARACTERS</div><div class="metric-value">{chars}</div></div>', unsafe_allow_html=True)
    with m3:
        st.markdown(f'<div class="glass-card"><div class="metric-label">EST. READ TIME</div><div class="metric-value">{read_time} min</div></div>', unsafe_allow_html=True)

    tab_post, tab_outline, tab_summary = st.tabs(["✦  LinkedIn post", "◎  Topic outline", "▤  Summary"])

    with tab_post:
        st.text_area(
            "Review and edit your post",
            value=post,
            height=360,
            key="editable_post",
        )
        edited_post = st.session_state.get("editable_post", post)
        d1, d2 = st.columns([1, 1])
        with d1:
            st.download_button(
                "↓  Download post",
                data=edited_post,
                file_name="linkedin_post.txt",
                mime="text/plain",
                use_container_width=True,
            )
        with d2:
            st.caption("You can edit the text above before downloading.")

    with tab_outline:
        st.markdown("#### Topic analysis & outline")
        st.write(result.get("outline") or "No outline was returned.")

    with tab_summary:
        st.markdown("#### Post summary")
        st.write(result.get("summary") or "No summary was returned.")

    st.markdown(
        '<div style="margin-top:22px;color:#7f91aa;font-size:12px;">'
        '<span class="status-dot"></span>Generated by your LangGraph sequential workflow'
        '</div>',
        unsafe_allow_html=True,
    )
else:
    st.write("")
    st.markdown(
        """
        <div class="glass-card" style="text-align:center;padding:30px 18px;">
          <div style="font-size:28px;margin-bottom:10px;">✧</div>
          <div style="font-family:'Space Grotesk';font-size:20px;font-weight:700;color:#eaf3ff;">
            Your next great post starts here
          </div>
          <div class="small-muted" style="margin-top:8px;">
            Enter a topic, choose your writing preferences, and generate your first draft.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
