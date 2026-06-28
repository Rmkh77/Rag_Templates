from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from services.vector_store import save_to_vector_db

def create_index(pdf_path):

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    print("=" * 50)
    print(f"Documents loaded: {len(documents)}")

    for i, doc in enumerate(documents):
        print(f"\nPage {i+1}")
        print("Length:", len(doc.page_content))
        print("Content:")
        print(repr(doc.page_content[:200]))

    print("=" * 50)
    print(f"Documents loaded: {len(documents)}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    documents = [
        doc
        for doc in documents
        if doc.page_content.strip()
    ]

    print("Documents after filtering:", len(documents))

    chunks = splitter.split_documents(documents)

    print(f"Chunks created: {len(chunks)}")

    if chunks:
        print("First chunk:")
        print(chunks[0].page_content[:300])

    save_to_vector_db(chunks)