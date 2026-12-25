# Namal University Help Desk (RAG)

A Streamlit chatbot that answers questions from university policy documents
using FAISS, all-MiniLM-L6-v2 and Groq.

## Deploy on Streamlit Community Cloud
1. Push the contents of this folder to a GitHub repository.
2. Create a new app and choose `app.py` as the main file.
3. In the app's Secrets, add: GROQ_API_KEY = "your-key"

## Updating policies
Rebuild the index in Colab (excluding staff-only files), replace `vector_store/`, and push.
