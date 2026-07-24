import streamlit as st
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="C++ RAG Assistant",
    page_icon="💻",
    layout="wide"
)

st.title("💻 C++ RAG Assistant")
st.write("Ask questions from your C++ notes.")

# -----------------------------
# Load and Process Documents
# -----------------------------
@st.cache_resource
def load_vectorstore():

    # Load text file
    loader = TextLoader("cppdata.txt", encoding="utf-8")
    documents = loader.load()

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=20
    )
    chunks = splitter.split_documents(documents)

    # Create Embeddings
    embedding = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    # Create FAISS Vector Store
    vector_db = FAISS.from_documents(chunks, embedding)

    return vector_db


db = load_vectorstore()

# -----------------------------
# User Input
# -----------------------------
query = st.text_input(
    "Enter your C++ Question",
    placeholder="Example: What is a class in C++?"
)

# -----------------------------
# Search
# -----------------------------
if st.button("Search"):

    if query.strip() == "":
        st.warning("Please enter a question.")
    else:

        docs = db.similarity_search(query, k=3)

        st.subheader("Relevant Information")

        for i, doc in enumerate(docs, start=1):
            st.markdown(f"### Result {i}")
            st.write(doc.page_content)
            st.divider()