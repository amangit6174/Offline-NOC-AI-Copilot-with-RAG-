import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

print("Initializing Offline RAG Builder...")

# 1. Setup the local embedding model (no internet required)
# This converts text into numbers so the AI can search it mathematically
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 2. Load the documents from your runbooks folder
print("Loading internal runbooks and topology maps...")
loader = DirectoryLoader('./runbooks', glob="**/*.txt", loader_cls=TextLoader)
documents = loader.load()

if not documents:
    print("❌ Error: No text files found in the 'runbooks' folder. Please add some!")
    exit()

# 3. Split the documents into smaller, readable chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = text_splitter.split_documents(documents)
print(f"Split documents into {len(chunks)} chunks.")

# 4. Save to local ChromaDB database (Creates a folder called 'local_db')
print("Building local vector database (ChromaDB)...")
vectorstore = Chroma.from_documents(
    documents=chunks, 
    embedding=embeddings, 
    persist_directory="./local_db"
)

print("✅ RAG Database successfully built and saved to './local_db'!")