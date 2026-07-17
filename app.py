import os import gc import
uuid import tempfile import
streamlit as st from dotenv
import load_dotenv

# LangChain from langchain_chroma import Chroma from
langchain_community.document_loaders import PyPDFLoader from
langchain_text_splitters import RecursiveCharacterTextSplitter from
langchain_community.embeddings import HuggingFaceEmbeddings from
langchain_google_genai import ChatGoogleGenerativeAI

# ------------------------------------------
# Load Environment Variables
# ------------------------------------------
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
st.error("GOOGLE_API_KEY not found in .env file")
st.stop()

# ------------------------------------------
# Streamlit Page Configuration

# ------------------------------------------
st.set_page_config( page_title="College Knowledge
Assistant", page_icon=" ", layout="wide"
)

st.title(" College Knowledge Assistant") st.write("Upload a PDF and ask
questions based on the uploaded document.")

# ------------------------------------------
# Session State
# ------------------------------------------
if "chat_history" not in st.session_state:
st.session_state.chat_history = [] if "db_path"
not in st.session_state:
st.session_state.db_path = None

# ------------------------------------------
# Load HuggingFace Embedding Model
# ------------------------------------------
@st.cache_resource def load_embeddings():
return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

embeddings = load_embeddings()
# ------------------------------------------
# PDF Upload
# ------------------------------------------
uploaded_pdf = st.file_uploader(
"Upload a PDF", type=["pdf"]
)

# ==========================================

# Part 2 - Process PDF
# ==========================================
if st.button("Process PDF"): if
uploaded_pdf is None:
st.warning("Please upload a PDF first.")
st.stop()

try:
with st.spinner("Processing PDF..."): #
Create unique Chroma database folder db_path
= f"chroma_db_{uuid.uuid4().hex}"
st.session_state.db_path = db_path

# Save uploaded PDF temporarily temp_dir = tempfile.mkdtemp()
pdf_path = os.path.join(temp_dir,
uploaded_pdf.name)

with open(pdf_path, "wb") as f:
f.write(uploaded_pdf.getbuffer())

# Load PDF loader =
PyPDFLoader(pdf_path) documents
= loader.load()

# Split into chunks splitter =
RecursiveCharacterTextSplitter( chunk_size=1000,
chunk_overlap=200
)
chunks = splitter.split_documents(documents)

# Create Chroma Vector Database
Chroma.from_documents(
documents=chunks, embedding=embeddings,
persist_directory=db_path
)
gc.collect()

st.success("PDF processed successfully!")

except Exception as e:
st.error(f"Error: {e}")

# ==========================================
# Part 3 - Ask Question
# ==========================================
st.divider() question = st.text_input("Ask
a Question")

if st.button("Ask"):
if question.strip() == "":
st.warning("Please enter a question.")
st.stop()

if st.session_state.db_path is None:
st.warning("Please process a PDF first.")
st.stop()

try:
with st.spinner("Searching answer..."): # Open
Chroma Database db = Chroma(
persist_directory=st.session_state.db_path,

embedding_function=embeddings
)

# Retriever retriever =
db.as_retriever(search_kwargs={"k": 3}) docs =
retriever.invoke(question)

# No relevant documents found
if len(docs) == 0:
st.warning("I couldn't find that information in the uploaded PDF.")
st.stop()

# Context context =
"\n\n".join(doc.page_content for doc in docs)

# Gemini LLM llm =

ChatGoogleGenerativeAI( model="gemini-
2.5-flash", temperature=0,

google_api_key=GOOGLE_API_KEY
)

prompt = f"""You are a helpful College Knowledge Assistant.

Use ONLY the information provided in the context.

If the answer is not available in the context, reply exactly:
I couldn't find that information in the uploaded PDF.

Context:
{context}

Question:
{question}

Answer:"""

response = llm.invoke(prompt)
answer = response.content

# Save Chat
st.session_state.chat_history.append(("You", question))
st.session_state.chat_history.append(("AI", answer))

st.subheader("Answer")
st.success(answer)

del retriever del
db gc.collect()
except Exception as e:
st.error(f"Error: {e}")

# ==========================================
# Part 4 - Chat History & Footer
# ==========================================
st.divider()
# Chat History if st.session_state.chat_history:
st.subheader("Chat History") for sender, message in
st.session_state.chat_history: if sender == "You":
st.markdown(f"**You:** {message}")
else:

st.markdown(f"**AI:** {message}")

# Clear Chat Button if st.button("Clear
Chat"):
st.session_state.chat_history = [] st.success("Chat
history cleared successfully!") st.rerun()

# Footer st.divider()
st.markdown(
"""
<div style='text-align:center; color:gray;'>
<b>College Knowledge Assistant</b><br>
Powered by <b>Gemini 2.5 Flash</b>, HuggingFace Embeddings & ChromaDB
</div>
""",
unsafe_allow_html=True
)