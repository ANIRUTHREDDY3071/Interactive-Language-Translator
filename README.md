# 🌍 Interactive Language Translator

An AI-powered **Interactive Language Translator** built using **Google Gemini API** and **Gradio**. This application enables users to translate sentences into multiple languages through a simple and interactive web interface, making communication across different languages effortless.

---

## 📌 Project Overview

Language barriers can make communication challenging in both personal and professional settings. The **Interactive Language Translator** leverages the power of **Google Gemini AI** to instantly translate user-provided text into different languages while preserving its original meaning and context.

This project demonstrates how Large Language Models (LLMs) can be integrated into web applications to build intelligent multilingual solutions.

---

## ✨ Features

- 🤖 Powered by **Google Gemini API**
- 🌍 Translate text into multiple languages
- ⚡ Fast and accurate AI-powered translations
- 💬 Interactive web interface built with **Gradio**
- 🔒 Secure API key management using `.env`
- 📱 Simple and user-friendly interface

---

## 🛠️ Tech Stack

- Python
- Google Gemini API (`google-genai`)
- Gradio
- python-dotenv
- Requests

---

## 📂 Project Structure

```text
InteractiveLanguageTranslator/
│
├── app.py              # Main application
├── requirements.txt    # Project dependencies
├── .env                # Gemini API Key
└── README.md           # Project documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/InteractiveLanguageTranslator.git

cd InteractiveLanguageTranslator
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure Environment Variables

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_gemini_api_key
```

---

## ▶️ Run the Application

```bash
python app.py
```

The application launches using:

```python
demo.launch(server_name="0.0.0.0", root_path="/gradio")
```

---

## 💻 User Interface

### Input

**Sentence Textbox**

- Enter or paste the sentence you want to translate.

**Language Selector**

Choose your preferred target language, such as:

- 🇮🇳 Hindi
- 🇫🇷 French
- 🇮🇳 Telugu
- (Additional languages can be added easily.)

### Output

**Translation Textbox**

Displays the translated sentence in the selected language.

---

## 🔄 Workflow

1. Load the Gemini API key from the `.env` file.
2. Initialize the Google Gemini client.
3. Accept the user's input sentence.
4. Select the desired target language.
5. Generate the translation using Gemini AI.
6. Display the translated output in the Gradio interface.

---

## 📌 Example

### Input

```text
Artificial Intelligence is transforming the future of technology.
```

### Selected Language

```text
French
```

### Output

```text
L'intelligence artificielle transforme l'avenir de la technologie.
```

---

## 📦 Requirements

```text
google-genai
gradio
python-dotenv
requests
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🚀 Future Enhancements

- 🌐 Support for 100+ languages
- 🎤 Voice-to-text translation
- 🔊 Text-to-speech output
- 📄 PDF and document translation
- 💬 Real-time multilingual chat
- 🧠 Language detection before translation
- 📥 Export translated content to PDF or DOCX

---

## 👨‍💻 Author

**Aniruth Reddy Devarapelly**

- 💼 LinkedIn: [https://linkedin.com/in/your-profile](https://www.linkedin.com/in/aniruthreddy/)
- 💻 GitHub: https://github.com/ANIRUTHREDDY3071

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub. Your support motivates me to continue building practical AI-powered applications and sharing them with the developer community.
