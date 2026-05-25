import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

CHROMA_PATH = "./chroma_db"
DATA_PATH = "./data/handbook.md"

def get_embedding_function():
    # Make sure GEMINI_API_KEY is in the environment
    return GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

def create_vector_store():
    # Load document
    print("Loading document...")
    loader = TextLoader(DATA_PATH, encoding="utf-8")
    documents = loader.load()

    # Split into chunks
    print("Splitting document...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks.")

    # Save to Chroma
    print("Saving to ChromaDB...")
    db = Chroma.from_documents(
        chunks, 
        get_embedding_function(), 
        persist_directory=CHROMA_PATH
    )
    print(f"Vector store created at {CHROMA_PATH}")
    return db

def get_vector_store():
    if not os.path.exists(CHROMA_PATH):
        print("Vector store not found. Creating one...")
        return create_vector_store()
    else:
        return Chroma(
            persist_directory=CHROMA_PATH, 
            embedding_function=get_embedding_function()
        )

if __name__ == "__main__":
    # Test creation
    create_vector_store()
