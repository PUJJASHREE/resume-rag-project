import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def split_into_sections(text):

    sections = {}

    patterns = {
        "education": r"(education[\s\S]*?)(?=experience|skills|projects|$)",
        "experience": r"(experience[\s\S]*?)(?=education|skills|projects|$)",
        "skills": r"(skills[\s\S]*?)(?=education|experience|projects|$)",
        "projects": r"(projects[\s\S]*?)(?=education|experience|skills|$)",
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text.lower())
        if match:
            sections[key] = match.group(1)

    return sections


def chunk_documents_by_section(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=80
    )

    final_chunks = []

    for doc in documents:
        sections = split_into_sections(doc.page_content)

        for section_name, section_text in sections.items():
            chunks = splitter.split_text(section_text)

            for chunk in chunks:
                final_chunks.append(
                    Document(
                        page_content=chunk,
                        metadata={
                            "source": doc.metadata["source"],
                            "section": section_name
                        }
                    )
                )

    return final_chunks