from langchain_community.vectorstores import FAISS
from services.embedding_service import get_embeddings

VECTOR_DB_PATH = "vectorstore"

def save_to_vector_db(chunks):

    print("=" * 50)
    print(f"Chunks count: {len(chunks)}")

    embeddings = get_embeddings()

    texts = [chunk.page_content for chunk in chunks]

    print(f"Texts count: {len(texts)}")

    if texts:
        test_embeddings = embeddings.embed_documents(texts[:1])
        print(f"Test embeddings returned: {len(test_embeddings)}")

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    vectorstore.save_local(VECTOR_DB_PATH)
    
def load_vector_db():

    embeddings = get_embeddings()

    return FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )