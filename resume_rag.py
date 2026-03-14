from utils.loader import load_resumes
from utils.section_chunker import chunk_documents_by_section
from utils.embedding_store import store_embeddings

if __name__ == "__main__":
    docs = load_resumes()
    chunks = chunk_documents_by_section(docs)
    store_embeddings(chunks)