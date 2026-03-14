from sentence_transformers import SentenceTransformer
from utils.metadata_extractor import extract_metadata
import chromadb

def store_embeddings(chunks):

    # embedding model
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # persistent chroma client (NEW WAY)
    client = chromadb.PersistentClient(path="chroma_db")

    collection = client.get_or_create_collection(name="resumes")

    texts = [chunk.page_content for chunk in chunks]
    metadatas = []
    for chunk in chunks:
        meta = extract_metadata(chunk.page_content)
        meta["source"] = chunk.metadata["source"]
        metadatas.append(meta)

    embeddings = model.encode(texts).tolist()

    ids = [f"id_{i}" for i in range(len(texts))]

    collection.add(
        documents=texts,
        metadatas=metadatas,
        embeddings=embeddings,
        ids=ids
    )

    print(f"✅ Stored {len(texts)} chunks into ChromaDB")