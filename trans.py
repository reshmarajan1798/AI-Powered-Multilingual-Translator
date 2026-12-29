
import streamlit as st
import pandas as pd
import requests
import os
import base64
from gtts import gTTS

# Read language dataset
df = pd.read_csv(
    r'C:\Users\Administrator\Documents\LANGUAGE_TRANSLATION PROJECT\language.csv'
)

df.dropna(subset=['name', 'iso'], inplace=True)

lang = df['name'].astype(str).tolist()
langcode = df['iso'].astype(str).tolist()

# Create language dictionary
lang_array = dict(zip(lang, langcode))

# Streamlit layout
st.set_page_config(page_title="Language Translation", page_icon="🌐")

st.title("🌐 Language Translation")

inputtext = st.text_area(
    "Hi! Please enter text here to translate",
    height=100
)

choice = st.sidebar.selectbox(
    "SELECT LANGUAGE",
    lang
)

# gTTS supported language codes
speech_langs = {
    "af", "ar", "bg", "bn", "bs", "ca", "cs", "cy", "da",
    "de", "el", "en", "eo", "es", "et", "fi", "fr", "gu",
    "hi", "hr", "hu", "hy", "id", "is", "it", "ja", "jw",
    "km", "kn", "ko", "la", "lv", "mk", "ml", "mr", "my",
    "ne", "nl", "no", "pl", "pt", "ro", "ru", "si", "sk",
    "sq", "sr", "su", "sv", "sw", "ta", "te", "th", "tl",
    "tr", "uk", "ur", "vi", "zh-CN"
}

# Translation function using MyMemory API
def translate_text(text, target_lang):

    source_lang = "en"

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source_lang}|{target_lang}"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        if data.get("responseStatus") != 200:
            raise Exception(
                data.get("responseDetails", "Translation failed")
            )

        translated_text = data.get(
            "responseData", {}
        ).get("translatedText", "")

        if not translated_text:
            raise Exception("No translation received.")

        return translated_text

    except requests.exceptions.Timeout:
        raise Exception("Translation API timed out.")

    except requests.exceptions.RequestException as e:
        raise Exception(f"API connection error: {e}")


# Audio download function
def get_binary_file_downloader_html(
    bin_file,
    file_label="File"
):

    with open(bin_file, "rb") as f:
        data = f.read()

    bin_str = base64.b64encode(data).decode()

    href = (
        f'<a href="data:application/octet-stream;base64,{bin_str}" '
        f'download="{os.path.basename(bin_file)}">'
        f'Download {file_label}</a>'
    )

    return href


# Translation columns
c1, c2 = st.columns([4, 3])

# Translate only when button is clicked
if st.button("Translate"):

    if inputtext.strip():

        target_code = lang_array[choice]

        try:

            with st.spinner("Translating your text..."):

                output = translate_text(
                    inputtext,
                    target_code
                )

            with c1:

                st.text_area(
                    "TRANSLATED TEXT",
                    output,
                    height=200
                )

            # Text-to-speech
            if target_code in speech_langs:

                with c2:

                    with st.spinner("Generating audio..."):

                        audio = gTTS(
                            text=output,
                            lang=target_code,
                            slow=False
                        )

                        audio.save("lang.mp3")

                    with open("lang.mp3", "rb") as audio_file:
                        audio_bytes = audio_file.read()

                    st.audio(
                        audio_bytes,
                        format="audio/mp3"
                    )

                    st.markdown(
                        get_binary_file_downloader_html(
                            "lang.mp3",
                            "Audio File"
                        ),
                        unsafe_allow_html=True
                    )

            else:
                st.info(
                    "Audio is not available for this language."
                )

        except Exception as e:

            st.error(f"Translation Error: {e}")

    else:

        st.warning("Please enter text to translate.")
