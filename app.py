import io
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

LANGUAGES = {"English": "en", "Telugu": "te", "Hindi": "hi", "Tamil": "ta",
             "Kannada": "kn", "French": "fr", "Spanish": "es", "German": "de"}

st.title("Language Translator")

col1, col2 = st.columns(2)
source = col1.selectbox("From", list(LANGUAGES), index=0)
target = col2.selectbox("To", list(LANGUAGES), index=1)
text = st.text_area("Enter text", max_chars=4000)

if st.button("Translate"):
    st.session_state.pop("result", None)
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            st.session_state.result = GoogleTranslator(
                source=LANGUAGES[source], target=LANGUAGES[target]).translate(text)
            st.session_state.lang = LANGUAGES[target]
        except Exception as e:
            st.error(f"Translation failed. Check your internet. ({e})")

if st.session_state.get("result"):
    st.subheader("Translation")
    st.code(st.session_state.result, language=None, wrap_lines=True)  # has a copy button
    try:
        audio = io.BytesIO()
        gTTS(st.session_state.result, lang=st.session_state.lang).write_to_fp(audio)
        st.audio(audio.getvalue(), format="audio/mp3")
    except Exception:
        st.info("Voice is not available right now.")
