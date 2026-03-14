import os
from langchain_community.document_loaders import PyPDFLoader

def load_resumes(resume_folder="resumes"):
    documents = []

    for file in os.listdir(resume_folder):
        if file.endswith(".pdf"):
            file_path = os.path.join(resume_folder, file)
            loader = PyPDFLoader(file_path)
            docs = loader.load()

            # attach metadata
            for doc in docs:
                doc.metadata["source"] = file_path

            documents.extend(docs)

    print(f"✅ Loaded {len(documents)} pages from resumes")
    return documents