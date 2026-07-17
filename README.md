# 📚 College Knowledge Assistant

A Streamlit-based AI application that allows users to upload a PDF and ask questions based only on the contents of that PDF.

## 🚀 Features

- 📄 Upload PDF documents
- ✂️ Automatically split PDF into text chunks
- 🧠 Generate embeddings using HuggingFace
- 💾 Store embeddings in ChromaDB
- 🤖 Ask questions using Google Gemini 2.5 Flash
- 💬 Chat history support
- ⚡ Fast document retrieval with LangChain

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Google Gemini API
- PyPDFLoader
- python-dotenv

## 📂 Project Structure

```
project/
│── app.py
│── requirements.txt
│── .env
│── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/college-knowledge-assistant.git
cd college-knowledge-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

```env
GOOGLE_API_KEY=your_google_api_key
```

### 4. Run the application

```bash
streamlit run app.py
```

## 📖 How to Use

1. Start the Streamlit application.
2. Upload a PDF document.
3. Click **Process PDF**.
4. Ask questions related to the uploaded PDF.
5. The AI will answer using only the information present in the document.

## 📷 Demo

Add screenshots of your application here.

Example:

```
Home Page Screenshot
Question Answering Screenshot
```

## 📌 Requirements

- Python 3.10+
- Google Gemini API Key

## 📄 License

This project is for educational purposes.

## 👨‍💻 Author

**Anish Yadav**