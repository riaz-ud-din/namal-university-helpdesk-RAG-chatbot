# 🎓 Namal University Help Desk RAG Chatbot

A chatbot that answers questions about Namal University policies using Retrieval-Augmented Generation (RAG).

**🔗 Live app:** https://namal-university-advisorydesk-rag-chatbot.streamlit.app/

## Features

- Answers questions on attendance, examinations, fees and payments, hostel and library rules
- Instructed to answer only from the retrieved policy text
- Shows the source documents under answers
- Says "I couldn't find this in the university documents" when the answer isn't there
- Question-only interface: no uploads or editing
- Staff-only documents are not included in the index

## How it works

1. Text from the policy PDFs is split into chunks of about 500 characters with 50 characters overlap.
2. Each chunk is embedded with `all-MiniLM-L6-v2` and stored in a FAISS index.
3. A user's question is embedded with the same model and matched against the index.
4. The most relevant chunks are sent to `openai/gpt-oss-120b` on Groq, which writes the answer.

Each question is answered on its own, so follow-up questions should include the full context.

## Tech stack

Python, Streamlit, FAISS, Sentence Transformers, Groq

## Project structure

```
├── app.py              # Chat interface
├── rag.py              # Loads the index and searches it
├── llm.py              # Calls the Groq API
├── config.py           # Settings
├── requirements.txt
├── .gitignore
└── vector_store/
    ├── index.faiss
    └── chunks.json
```

## Run locally

```bash
git clone https://github.com/riaz-ud-din/namal-university-helpdesk-RAG-chatbot.git
cd namal-university-helpdesk-RAG-chatbot
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your-groq-api-key"
```

Then start the app:

```bash
streamlit run app.py
```

Never commit your API key. The `secrets.toml` file is listed in `.gitignore`.

## Deploy on Streamlit Community Cloud

1. Create a new app from this repository and set `app.py` as the main file.
2. Add `GROQ_API_KEY` in the app's **Secrets** settings.
3. Deploy.

## Updating the policies

Rebuild the index in Google Colab from the updated PDFs (excluding staff-only files), replace the files in `vector_store/`, and push the changes.

## Disclaimer

Answers are AI-generated and may be incomplete or wrong. Please confirm important matters, such as fees, deadlines and exam rules, with the relevant university office.

## Author

**Riaz Ud Din**

- GitHub: [riaz-ud-din](https://github.com/riaz-ud-din)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/riaz-ud-din-0918a3271/)
