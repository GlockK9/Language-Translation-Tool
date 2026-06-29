import streamlit as st
from deep_translator import GoogleTranslator

# -----------------------------
# Session State
# -----------------------------
if "history" not in st.session_state:
    st.session_state["history"] = []

if "source" not in st.session_state:
    st.session_state["source"] = "English"

if "target" not in st.session_state:
    st.session_state["target"] = "French"

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.title("🌍 AI Language Translator")

    st.markdown("---")

    st.subheader("👨‍💻 Developer")
    st.write("Christopher Oghoroju")

    st.subheader("🚀 Features")
    st.write("✅ AI Translation")
    st.write("✅ 16 Languages")
    st.write("✅ Translation History")
    st.write("✅ Character Counter")
    st.write("✅ Swap Languages")

    st.markdown("---")

    st.subheader("📊 Statistics")
    st.write("Total Translations:", len(st.session_state["history"]))

    st.markdown("---")
    st.caption("Version 1.1")

# -----------------------------
# Main Title
# -----------------------------
st.title("🌍 AI Language Translator")
st.write("Translate text instantly between multiple languages using AI.")

# -----------------------------
# Text Input
# -----------------------------
text = st.text_area(
    "Enter text to translate:",
    height=150
)

st.write("Characters:", len(text))

# -----------------------------
# Languages
# -----------------------------
languages = {
    "English": "en",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Dutch": "nl",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese (Simplified)": "zh-CN",
    "Arabic": "ar",
    "Hindi": "hi",
    "Turkish": "tr",
    "Polish": "pl",
    "Greek": "el"
}

# -----------------------------
# Language Selection
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Translate from:",
        list(languages.keys()),
        key="source"
    )

with col2:
    target_language = st.selectbox(
        "Translate to:",
        list(languages.keys()),
        key="target"
    )



# -----------------------------
# Translate Button
# -----------------------------
if st.button("Translate Text"):

    if text.strip() == "":
        st.warning("⚠ Please enter some text.")
    else:
        translated = GoogleTranslator(
            source=languages[source_language],
            target=languages[target_language]
        ).translate(text)

        st.success("✅ Translation Complete!")

        st.subheader("Translated Text")
        st.write(translated)

        st.download_button(
            label="📥 Download Translation",
            data=translated,
            file_name="translation.txt",
            mime="text/plain"
        )

        st.session_state["history"].append(
            {
                "Original": text,
                "Translated": translated,
                "From": source_language,
                "To": target_language
            }
        )

# -----------------------------
# Translation History
# -----------------------------
st.divider()
if st.session_state["history"]:
    if st.button("🗑 Clear History"):
        st.session_state["history"] = []
        st.rerun()

st.subheader("📜 Translation History")

if st.session_state["history"]:
    for item in reversed(st.session_state["history"]):
        st.write(
            f"**{item['Original']}** → **{item['Translated']}** ({item['From']} ➜ {item['To']})"
        )
else:
    st.write("No translations yet.")