





import streamlit as st
from PyPDF2 import PdfReader
import os
import json
import textwrap

# Optional: use OpenAI or Gemini via OpenAI API
try:
    import openai
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False

# ---------- CONFIG ----------
st.set_page_config(page_title="Study Notes Summarizer & Quiz Generator", layout="wide")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ---------- HELPERS ----------
def extract_text_from_pdf_bytes(pdf_bytes):
    reader = PdfReader(pdf_bytes)
    text_parts = []
    for p in reader.pages:
        try:
            t = p.extract_text()
        except:
            t = None
        if t:
            text_parts.append(t)
    return "\n\n".join(text_parts)

def fallback_summary(text, max_words=300):
    words = text.split()
    if len(words) <= max_words:
        return text
    return " ".join(words[:max_words]) + "..."

def call_model_summary(text, style="detailed", max_words=500):
    prompt = (
        f"Summarize this text in a {style} style. Max {max_words} words.\n\n"
        + textwrap.shorten(text, width=3000, placeholder="...")
    )

    if OPENAI_API_KEY and OPENAI_AVAILABLE:
        openai.api_key = OPENAI_API_KEY
        try:
            resp = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_words * 2,
            )
            return resp["choices"][0]["message"]["content"].strip()
        except:
            pass

    return fallback_summary(text, max_words)


def fallback_generate_quiz(text, n_questions=5):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    items = []
    for i in range(min(n_questions, len(lines))):
        q = f"What is the main idea of: \"{lines[i][:80]} ...\"?"
        correct = lines[i].split(".")[0][:60]
        items.append({
            "question": q,
            "options": [correct, "Another idea", "Something else", "Not sure"],
            "answer_index": 0,
            "explanation": ""
        })
    return items


def call_model_generate_quiz(text, n_questions=5):
    instruction = (
        "Create a JSON quiz. Array of objects with fields: "
        "question, options[], answer_index, explanation(optional).\n\n"
        "Text:\n" + textwrap.shorten(text, width=3000, placeholder="...")
    )

    if OPENAI_API_KEY and OPENAI_AVAILABLE:
        try:
            openai.api_key = OPENAI_API_KEY
            resp = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": instruction}],
                max_tokens=2000,
                temperature=0.2
            )
            raw = resp["choices"][0]["message"]["content"].strip()

            try:
                start = raw.find("[")
                end = raw.rfind("]") + 1
                return json.loads(raw[start:end])
            except:
                pass
        except:
            pass

    return fallback_generate_quiz(text, n_questions)


# ---------- UI ----------
st.markdown("<h1 style='text-align:center'>📚 Study Notes Summarizer & Quiz Generator</h1>", unsafe_allow_html=True)

# COLUMN ONLY FOR PDF UPLOAD (Create Quiz column removed)
st.header("1. Upload your PDF")
uploaded_file = st.file_uploader("Choose PDF", type=["pdf"], accept_multiple_files=False)

local_preview_path = None
if uploaded_file:
    st.success("PDF uploaded!")
    tmp_path = os.path.join("uploads", uploaded_file.name)
    os.makedirs("uploads", exist_ok=True)
    with open(tmp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    local_preview_path = tmp_path

if not uploaded_file:
    st.info("Developer test file: `/mnt/data/Screenshot 2025-11-24 043020.png`")

st.markdown("---")

# SUMMARY SECTION
st.header("2. Generate Summary")
summary_style = st.selectbox("Choose summary style", ["detailed", "concise", "bullet-points"])

if st.button("Generate Summary"):
    if not uploaded_file:
        st.error("Upload a PDF first.")
    else:
        text = extract_text_from_pdf_bytes(uploaded_file)
        if not text.strip():
            st.error("No text extracted (maybe scanned PDF).")
        else:
            st.subheader("Extracted Text:")
            st.write(text[:3000])

            summary = call_model_summary(text, style=summary_style)
            st.subheader("Summary")
            st.write(summary)

            st.session_state._last_extracted_text = text
            st.session_state._last_summary = summary

st.markdown("---")

# QUIZ SECTION
if "_last_extracted_text" in st.session_state:
    st.header("3. Generate Quiz")
    n_q = st.slider("Number of Questions", 1, 20, 5)

    if st.button("Generate Quiz"):
        qdata = call_model_generate_quiz(st.session_state._last_extracted_text, n_questions=n_q)
        st.session_state._quiz = qdata
        st.success(f"Generated {len(qdata)} questions!")

    # QUIZ TAKING
    if "_quiz" in st.session_state:
        st.header("4. Take Quiz")

        answers = []
        for idx, q in enumerate(st.session_state._quiz):
            st.markdown(f"**Q{idx+1}: {q['question']}**")
            choice = st.radio("", q["options"], key=f"q_{idx}")
            answers.append(q["options"].index(choice))

        if st.button("Submit Quiz"):
            correct = 0
            for i, q in enumerate(st.session_state._quiz):
                if answers[i] == q["answer_index"]:
                    correct += 1

            st.success(f"Score: {correct}/{len(st.session_state._quiz)}")

            for i, q in enumerate(st.session_state._quiz):
                st.write(f"✔ Correct Answer: {q['options'][q['answer_index']]}")
                if q.get("explanation"):
                    st.info(q["explanation"])
