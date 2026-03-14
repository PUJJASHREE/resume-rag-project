from utils.loader import load_resumes
from utils.chunker import chunk_documents
from utils.embedding_store import store_embeddings

if __name__ == "__main__":
    docs = load_resumes()
    chunks = chunk_documents(docs)
    store_embeddings(chunks)