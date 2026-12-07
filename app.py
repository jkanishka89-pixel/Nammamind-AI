import os
import requests
import streamlit as st
from pypdf import PdfReader

st.set_page_config(
    page_title="NammaMind AI | Learn without limits",
    page_icon="🪷",
    layout="wide",
    initial_sidebar_state="expanded",
)

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

LANGUAGES = [
    "Tamil", "English", "Hindi", "Telugu", "Malayalam",
    "Kannada", "Marathi", "Bengali", "Gujarati", "Punjabi",
]

MODES = {
    "Tamil + English academic terms": (
        "Explain mainly in natural Tamil, but KEEP important English "
        "scientific, mathematical, engineering and academic terms in English. "
        "Explain those terms simply in Tamil when useful."
    ),
    "Complete Tamil": (
        "Explain in clear, natural Tamil. Translate academic terminology "
        "into Tamil where a good translation exists, and briefly clarify "
        "technical terms."
    ),
    "Full English": "Explain entirely in clear, simple English.",
    "Hindi": "Explain entirely in clear, simple Hindi.",
    "Telugu": "Explain entirely in clear, simple Telugu.",
    "Malayalam": "Explain entirely in clear, simple Malayalam.",
    "Kannada": "Explain entirely in clear, simple Kannada.",
    "Marathi": "Explain entirely in clear, simple Marathi.",
    "Bengali": "Explain entirely in clear, simple Bengali.",
    "Gujarati": "Explain entirely in clear, simple Gujarati.",
    "Punjabi": "Explain entirely in clear, simple Punjabi.",
}

STYLE_OPTIONS = list(MODES.keys())

# ----------------------------- Styling ------------------------------------
# The app ships with a light theme (.streamlit/config.toml). The rules below
# also set explicit text colours on every input, so text stays readable even
# if a user switches Streamlit to dark mode.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');

:root {
  --ink: #202044;
  --muted: #5f5f7d;
  --purple: #6d4aff;
  --line: #ece9fb;
}

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.stApp {
  background:
    radial-gradient(ellipse at 7% 0%, rgba(255, 218, 239, .60), transparent 32%),
    radial-gradient(ellipse at 94% 8%, rgba(210, 224, 255, .68), transparent 30%),
    linear-gradient(180deg, #fbfaff 0%, #f7f8ff 58%, #fff9fc 100%);
  color: var(--ink);
}
.stApp p, .stApp li, .stApp label, .stApp span, .stApp small,
.stApp [data-testid="stMarkdownContainer"] {
  color: var(--ink);
}
.stApp .stCaption, .stApp [data-testid="stCaptionContainer"] { color: var(--muted) !important; }

.block-container { max-width: 1250px; padding-top: 1.8rem; padding-bottom: 3rem; }

/* ---------- Sidebar (dark purple panel, white controls) ---------- */
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #211c4d 0%, #30266b 58%, #49358a 100%);
  border-right: 0;
}
[data-testid="stSidebar"] * { color: #f8f6ff; }
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p { color: #f8f6ff !important; }
[data-testid="stSidebar"] .stCaption,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] { color: #d9d4f5 !important; }
[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.16); }
[data-testid="stSidebar"] code {
  color: #ffffff !important; background: rgba(255,255,255,.13) !important;
}

/* Select boxes: white field, dark text (applies in sidebar and anywhere). */
[data-baseweb="select"] > div {
  background: #ffffff !important;
  border: 1px solid rgba(255,255,255,.55) !important;
  border-radius: 12px;
}
[data-baseweb="select"] input,
[data-baseweb="select"] [role="combobox"],
[data-baseweb="select"] div,
[data-baseweb="select"] span {
  color: #28234f !important;
  -webkit-text-fill-color: #28234f !important;
}
[data-baseweb="select"] svg { fill: #51458b !important; color: #51458b !important; }

/* Dropdown menu opens in a popover outside the sidebar. */
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="popover"] [role="option"],
[data-baseweb="popover"] [role="option"] * {
  color: #28234f !important;
  -webkit-text-fill-color: #28234f !important;
  background-color: #ffffff !important;
}

/* ---------- Hero ---------- */
.hero {
  position: relative; overflow: hidden; border-radius: 28px; padding: 30px 34px;
  background: linear-gradient(115deg, #4e36b8 0%, #7955e8 52%, #e45ba9 112%);
  box-shadow: 0 18px 45px rgba(91, 65, 180, .20);
  margin-bottom: 22px;
}
.hero:after {
  content: "✦"; position: absolute; right: 7%; top: -42px;
  font-size: 190px; color: rgba(255,255,255,.10); transform: rotate(15deg);
}
.hero-kicker {
  display: inline-block; padding: 6px 12px; border-radius: 30px;
  background: rgba(255,255,255,.17); border: 1px solid rgba(255,255,255,.24);
  font-size: 12px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase;
  color: #ffffff !important;
}
.hero h1 {
  color: #ffffff !important; font-family: 'Plus Jakarta Sans', sans-serif !important;
  font-size: clamp(2rem, 4vw, 3.1rem) !important; line-height: 1.12 !important;
  margin: 15px 0 9px !important; letter-spacing: -1.5px;
}
.hero p { color: #ffffff !important; opacity: .92; font-size: 1.02rem; max-width: 700px; margin: 0; }
.hero-note { margin-top: 18px; color: #ffffff !important; font-size: 13px; font-weight: 600; }

.section-heading {
  font-family: 'Plus Jakarta Sans', sans-serif; color: var(--ink) !important;
  font-size: 1.28rem; font-weight: 800; letter-spacing: -.4px; margin: 8px 0 4px;
}
.section-sub { color: var(--muted) !important; font-size: .9rem; margin-bottom: 14px; }

.feature-card {
  background: #ffffff; border: 1px solid #eeebfb;
  border-radius: 18px; padding: 17px 18px; min-height: 126px;
  box-shadow: 0 8px 24px rgba(55, 45, 110, .045);
}
.feature-icon { font-size: 23px; margin-bottom: 8px; }
.feature-title { color: var(--ink) !important; font-weight: 800; font-size: 14px; }
.feature-copy { color: var(--muted) !important; font-size: 12px; line-height: 1.45; margin-top: 4px; }

.panel {
  background: #ffffff; border: 1px solid #ece9fb;
  border-radius: 20px; padding: 20px 22px; box-shadow: 0 8px 26px rgba(55,45,110,.045);
}
.panel span { color: var(--muted) !important; }

/* ---------- File uploader: text must stay dark on its light box ---------- */
[data-testid="stFileUploader"] {
  background: #fbfaff; border: 1.5px dashed #c9bdfb; border-radius: 16px; padding: 10px;
}
[data-testid="stFileUploader"] * { color: var(--ink) !important; }
[data-testid="stFileUploader"] button {
  color: #ffffff !important; background: linear-gradient(100deg, #6848e8, #a34fdb) !important;
  border: 0 !important; border-radius: 10px !important;
}
[data-testid="stFileUploader"] button * { color: #ffffff !important; }
[data-testid="stFileUploaderDropzoneInstructions"] small { color: var(--muted) !important; }

/* ---------- Buttons ---------- */
.stButton > button {
  border: 0 !important; border-radius: 12px !important; font-weight: 700 !important;
  color: #ffffff !important; background: linear-gradient(100deg, #6848e8, #a34fdb) !important;
  box-shadow: 0 7px 18px rgba(108,72,220,.18); padding: .62rem 1.1rem !important;
}
.stButton > button * { color: #ffffff !important; }
.stButton > button:hover { filter: brightness(1.06); transform: translateY(-1px); }

/* ---------- Chat messages ---------- */
[data-testid="stChatMessage"] {
  background: #ffffff; border: 1px solid #efedfa;
  border-radius: 18px; padding: 12px 16px; box-shadow: 0 5px 18px rgba(60,50,110,.035);
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] em,
[data-testid="stChatMessage"] span {
  color: var(--ink) !important;
}

/* ---------- Chat input (bottom "Ask anything" bar) ---------- */
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {
  background: transparent !important;
}
[data-testid="stChatInput"] {
  background: #ffffff !important;
  border: 1px solid #dcd5fa !important;
  border-radius: 16px !important;
}
[data-testid="stChatInput"] textarea {
  color: var(--ink) !important;
  -webkit-text-fill-color: var(--ink) !important;
  background: #ffffff !important;
  caret-color: var(--ink);
  border-radius: 16px !important;
}
[data-testid="stChatInput"] textarea::placeholder {
  color: #7a7a96 !important;
  -webkit-text-fill-color: #7a7a96 !important;
  opacity: 1 !important;
}
[data-testid="stChatInput"] button { color: var(--purple) !important; }
[data-testid="stChatInput"] button svg { fill: var(--purple) !important; }

.stAlert { border-radius: 14px; }
.footer-note { text-align:center; color: var(--muted) !important; font-size:11px; padding: 22px 0 4px; }
.small-pill {
  display:inline-block; padding:5px 10px; border-radius:30px; background:#f0edff;
  color:#6848d8 !important; font-size:11px; font-weight:800; margin-right:5px;
}
[data-testid="stSidebar"] .small-pill { background: rgba(255,255,255,.16); color:#ffffff !important; }

@media (max-width: 700px) {
  .block-container { padding: 1rem .8rem 2rem; }
  .hero { padding: 24px 21px; border-radius: 21px; }
}
</style>
""", unsafe_allow_html=True)


# ----------------------------- Helpers ------------------------------------
def extract_pdf_text(uploaded_file):
    """Extract text from an uploaded PDF. Scanned-image PDFs may need OCR."""
    reader = PdfReader(uploaded_file)
    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append(f"[Page {page_number}]\n{text}")
    return "\n\n".join(pages)


def ask_ollama(messages, system_prompt):
    """Call a locally running Ollama model; no paid API key is required."""
    payload = {
        "model": OLLAMA_MODEL,
        "messages": [{"role": "system", "content": system_prompt}] + messages,
        "stream": False,
        "options": {"temperature": 0.3},
    }
    response = requests.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=180)
    response.raise_for_status()
    data = response.json()
    return data.get("message", {}).get("content", "").strip()


def build_system_prompt(language, style, subject, pdf_text):
    style_instruction = MODES.get(style, f"Explain in {language}.")
    if pdf_text:
        excerpt = pdf_text[:18000]
        document_instruction = (
            "\nThe student has optionally uploaded a document. Use this "
            "document when it is relevant to the question. Do not claim that "
            "information comes from the document unless it appears in the "
            "provided text. If useful, cite the page label shown in the text. "
            "If the answer is not in the document, say so and offer a general "
            "explanation separately.\n\nDOCUMENT EXCERPT:\n" f"{excerpt}\n"
        )
    else:
        document_instruction = (
            "\nNo document was uploaded. Answer using your general knowledge. "
            "Never ask the student to upload a PDF as a condition for answering."
        )

    return f"""
You are NammaMind AI, a patient and encouraging learning assistant for students.
Support all academic subjects, including mathematics, science, languages,
social science, computer science and engineering.
Subject selected by student: {subject or "Not specified"}.
Preferred explanation language: {language}.
Explanation style: {style_instruction}
Teaching rules:
- Explain the concept accurately, step by step, using age-appropriate language.
- Define difficult words and give a simple example where useful.
- For mathematics, show the reasoning and intermediate steps.
- For science and engineering, preserve important English technical terms
  when the selected style asks for it.
- Do not invent textbook page references, facts, formulas or citations.
- If unsure, clearly say what is uncertain instead of guessing.
- Be supportive. Never shame a student for making a mistake.
- Answer the student's question directly.
{document_instruction}
"""


# ----------------------------- Session state ------------------------------
if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""
if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ----------------------------- Sidebar ------------------------------------
with st.sidebar:
    st.markdown("## 🪷 NammaMind")
    st.markdown("<span class='small-pill'>YOUR AI STUDY COMPANION</span>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🎨 Learning preferences")
    language = st.selectbox("Preferred language", LANGUAGES, index=0)
    default_style_index = (
        0 if language == "Tamil"
        else 2 if language == "English"
        else STYLE_OPTIONS.index(language)
    )
    style = st.selectbox("Explanation style", STYLE_OPTIONS, index=default_style_index)
    subject = st.selectbox(
        "📚 Subject (optional)",
        ["Not specified", "Mathematics", "Physics", "Chemistry", "Biology",
         "Computer Science", "Engineering", "History", "Geography",
         "Economics", "Languages", "Other"],
    )
    st.markdown("---")
    st.markdown("### ⚙️ AI connection")
    st.caption("Local model connection")
    st.code(OLLAMA_MODEL, language="text")
    st.caption("Runs through Ollama on your computer.")
    st.markdown("---")
    st.markdown("💜 **Learn at your pace.**")
    st.caption("Ask freely • Explore deeply • Grow confidently")

# -------------------------------- Hero -------------------------------------
st.markdown("""
<div class="hero">
  <span class="hero-kicker">🪷 Learn without language limits</span>
  <h1>Hello, learner!<br>Welcome to NammaMind AI.</h1>
  <p>Your friendly AI study companion for clearer explanations, curious questions
  and learning in the language that feels like home.</p>
  <div class="hero-note">🌈 10 languages &nbsp; · &nbsp; 📚 Every subject &nbsp; · &nbsp; ✨ Your learning journey</div>
</div>
""", unsafe_allow_html=True)

feature_cols = st.columns(4)
features = [
    ("🌍", "10 Indian languages", "Learn in a language you are comfortable with."),
    ("💬", "Ask anything", "Start with a question. No PDF is required."),
    ("📄", "Your study material", "Optionally bring notes and PDF textbooks."),
    ("🧠", "Practice & grow", "Create a quiz from the topics you explore."),
]
for col, (icon, title, copy) in zip(feature_cols, features):
    with col:
        st.markdown(
            f"<div class='feature-card'><div class='feature-icon'>{icon}</div>"
            f"<div class='feature-title'>{title}</div>"
            f"<div class='feature-copy'>{copy}</div></div>",
            unsafe_allow_html=True,
        )

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
left, right = st.columns([1.45, 1], gap="large")

with left:
    st.markdown("<div class='section-heading'>💬 Your learning space</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-sub'>Ask a question and let's understand it together.</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='panel'>"
        "<span class='small-pill'>READY WHEN YOU ARE</span> "
        "<span style='font-size:13px'>PDF upload is optional — you can chat directly.</span>"
        "</div>",
        unsafe_allow_html=True,
    )

with right:
    st.markdown("<div class='section-heading'>📎 Study material</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-sub'>Add a PDF only if you want answers grounded in your notes.</div>", unsafe_allow_html=True)
    uploaded_pdf = st.file_uploader(
        "Upload PDF notes or textbook",
        type=["pdf"],
        help="Text-based PDFs are supported. Scanned PDFs may require OCR.",
        label_visibility="collapsed",
    )

if uploaded_pdf is not None and uploaded_pdf.name != st.session_state.pdf_name:
    try:
        extracted = extract_pdf_text(uploaded_pdf)
        st.session_state.pdf_text = extracted
        st.session_state.pdf_name = uploaded_pdf.name
    except Exception as exc:
        st.error(f"Could not read this PDF: {exc}")

if st.session_state.pdf_name:
    if st.session_state.pdf_text.strip():
        st.success(f"📘 {st.session_state.pdf_name} is ready. You can ask questions about it.")
    else:
        st.warning("No selectable text was found. This may be a scanned PDF; OCR is not included in this starter version.")
    pcol1, pcol2 = st.columns([5, 1])
    with pcol1:
        st.caption(f"📎 Document connected: **{st.session_state.pdf_name}**")
    with pcol2:
        if st.button("Remove PDF", key="remove_pdf"):
            st.session_state.pdf_text = ""
            st.session_state.pdf_name = ""
            st.rerun()

st.markdown("<div class='section-heading'>✨ Ask, explore, understand</div>", unsafe_allow_html=True)
st.markdown(
    f"<div class='section-sub'>Currently learning in <b>{language}</b> · "
    f"Style: <b>{style}</b> · Subject: <b>{subject}</b></div>",
    unsafe_allow_html=True,
)

for item in st.session_state.chat_history:
    with st.chat_message(item["role"], avatar="🪷" if item["role"] == "assistant" else None):
        st.markdown(item["content"])

question = st.chat_input("Ask NammaMind anything… e.g. Explain photosynthesis simply")
if question:
    st.session_state.chat_history.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="🪷"):
        with st.spinner("NammaMind is thinking through your question..."):
            try:
                system_prompt = build_system_prompt(
                    language, style, subject, st.session_state.pdf_text
                )
                recent_messages = st.session_state.chat_history[-10:]
                answer = ask_ollama(recent_messages, system_prompt)
                if not answer:
                    answer = "I couldn't generate an answer. Please try again."
                st.markdown(answer)
                st.session_state.chat_history.append({"role": "assistant", "content": answer})
            except requests.exceptions.ConnectionError:
                st.session_state.chat_history.pop()  # drop the unanswered question
                st.error(
                    "I couldn't connect to Ollama. Start Ollama and download the model with: "
                    f"`ollama pull {OLLAMA_MODEL}`"
                )
            except requests.exceptions.Timeout:
                st.session_state.chat_history.pop()
                st.error("The model took too long to respond. Please try again.")
            except Exception as exc:
                st.session_state.chat_history.pop()
                st.error(f"Something went wrong: {exc}")

st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
quiz_col, clear_col = st.columns([3, 1])
with quiz_col:
    st.markdown("<div class='section-heading'>🧩 Ready for a quick knowledge check?</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-sub'>Turn what you have learned into a short practice quiz.</div>", unsafe_allow_html=True)
with clear_col:
    if st.button("↻ New chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

if st.button("✨ Generate a quiz from this learning session", use_container_width=True):
    if not st.session_state.chat_history:
        st.warning("Ask at least one question before generating a quiz.")
    else:
        quiz_request = (
            "Create a short 5-question understanding quiz based on the topics "
            "we discussed in this conversation. Use a mix of multiple-choice "
            "and short-answer questions. Do not show the answer key until I "
            "have attempted the questions. Keep the questions in my selected "
            "explanation language and match my selected explanation style."
        )
        with st.chat_message("assistant", avatar="🪷"):
            with st.spinner("Creating your practice quiz..."):
                try:
                    system_prompt = build_system_prompt(
                        language, style, subject, st.session_state.pdf_text
                    )
                    quiz = ask_ollama(
                        st.session_state.chat_history[-10:]
                        + [{"role": "user", "content": quiz_request}],
                        system_prompt,
                    )
                    st.markdown(quiz)
                    st.session_state.chat_history.append({"role": "assistant", "content": quiz})
                except Exception as exc:
                    st.error(
                        "Quiz generation failed. Check that Ollama is running "
                        f"and the model is available. Details: {exc}"
                    )

st.markdown("""
<div class="footer-note">
  🪷 NammaMind AI · A more joyful way to understand · Prototype edition<br>
  Voice interaction, full RAG retrieval, quiz grading and adaptive progress tracking
  are still under development in this starter version.
</div>
""", unsafe_allow_html=True)
