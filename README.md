# 🎯 Interview Tips Generator

An AI-powered web app that generates **personalized interview preparation tips** based on the job role, company, and the candidate's self-assessed strengths and weaknesses — built with **Streamlit**, **LangChain**, and **OpenAI GPT-4o-mini**.

🔗 Live Demo: _[https://interview-tips-generator-app-mrmu3kwj9cxxv5s8qsyjx2.streamlit.app/]_

---

## ✨ Features

- Simple, clean UI to enter company, position, strengths, and weaknesses
- AI-generated, structured interview tips (role understanding, strength framing, weakness handling, common questions, final tips)
- Real-time input validation
- Graceful error handling for missing API keys or API failures
- Powered by LangChain's `PromptTemplate` for consistent, reusable prompting

---

## 🛠️ Tech Stack

- **Frontend/UI:** Streamlit
- **LLM Orchestration:** LangChain (`langchain-openai`, `langchain-core`)
- **Model:** OpenAI GPT-4o-mini
- **Config Management:** python-dotenv

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/interview-tips-generator.git
   cd interview-tips-generator
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Copy `.env.example` to `.env` and add your OpenAI API key:
   ```bash
   cp .env.example .env
   ```
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

---

## ▶️ Usage

Run the app locally:

```bash
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

Fill in:
- **Company name** (e.g. Amazon)
- **Position title** (e.g. AI Engineer)
- **Your strengths** (e.g. Generative AI, Python)
- **Your weaknesses** (e.g. Public speaking)

Click **Generate Tips** to get personalized, AI-generated interview advice.

---

## 📁 Project Structure

```
interview-tips-generator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example         # Sample environment variable file
└── README.md            # Project documentation
```

---

## 🚀 Deployment

This app can be deployed for free on **Streamlit Community Cloud**:

1. Push this project to a public GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click **New app**, select your repo and `app.py` as the entry point
4. Add `OPENAI_API_KEY` under **Advanced settings → Secrets**
5. Deploy — you'll get a public shareable link

---

## 🔮 Future Improvements

- Add support for multiple LLM providers (Anthropic, Gemini, etc.)
- Save/download generated tips as a PDF
- Add interview question mock-practice mode
- Multi-language support

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
