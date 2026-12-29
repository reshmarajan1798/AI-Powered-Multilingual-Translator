# 🌐 AI-Powered Multilingual Language Translator

## 📌 Project Overview

The **AI-Powered Multilingual Language Translator** is a Python-based web application developed using Streamlit. It allows users to translate text from one language into multiple target languages and listen to the translated text using Text-to-Speech (TTS) functionality.

The application provides a simple and interactive interface to make multilingual communication easier and more accessible.

## ✨ Features

- 🌍 Supports multiple languages for translation.
- ✍️ User-friendly text input interface.
- 🔄 Real-time text translation.
- 🔊 Text-to-Speech functionality using Google Text-to-Speech (gTTS).
- 🎧 Audio playback of translated text.
- ⬇️ Download translated audio in MP3 format.
- 📋 Dynamic language selection from a CSV dataset.
- 🖥️ Interactive web interface built with Streamlit.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Streamlit** – Web application framework.
- **mtranslate** – Text translation.
- **Pandas** – Language dataset management.
- **gTTS** – Text-to-Speech conversion.
- **Base64** – Audio file encoding for download.

## 📂 Project Structure

```text
AI-Powered-Multilingual-Translator/
│
├── app.py
├── language.csv
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Powered-Multilingual-Translator.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Powered-Multilingual-Translator
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

Alternatively, install the dependencies individually:

```bash
pip install streamlit mtranslate pandas gTTS
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 🚀 How to Use

1. Launch the application.
2. Enter the text you want to translate.
3. Select your preferred target language from the sidebar.
4. View the translated text.
5. Listen to the translated audio.
6. Download the audio file in MP3 format.

## 🎯 Project Objective

The main objective of this project is to develop an easy-to-use multilingual translation application that helps users overcome language barriers through text translation and speech generation.

## 🔮 Future Enhancements

- Automatic source language detection.
- Speech-to-text input functionality.
- Improved translation accuracy.
- Support for additional languages and regional dialects.
- Multiple voice options.
- Enhanced user interface.

## 👩‍💻 Developed With

Python | Streamlit | Pandas | mtranslate | gTTS

---

**If you find this project useful, don't forget to give the repository a ⭐!**
