import os
from dotenv import load_dotenv
from llama_index.core import SimpleDirectoryReader, StorageContext, VectorStoreIndex
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.embeddings.cohere import CohereEmbedding
from pinecone import Pinecone
import os
from datetime import datetime

load_dotenv()


def ingest_data():
    pc = Pinecone(api_key=os.environ["GROQ_API_KEY"])
    pinecone_index = pc.Index(os.environ["GROQ_API_KEY"])

    # הגדרת מודל ה-Embedding של Cohere
    embed_model = CohereEmbedding(api_key=os.environ["GROQ_API_KEY"], model_name="embed-multilingual-v3.0")

    tools = ["cursor", "claude", "kiro"]
    all_docs = []

    for tool in tools:
        path = f"./data/{tool}"
        if os.path.exists(path):
            # טעינה והוספת Metadata לכל מסמך
            reader = SimpleDirectoryReader(path)
            docs = reader.load_data()
            for doc in docs:
                doc.metadata["tool"] = tool
            all_docs.extend(docs)

    vector_store = PineconeVectorStore(pinecone_index=pinecone_index)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    index = VectorStoreIndex.from_documents(
        all_docs, storage_context=storage_context, embed_model=embed_model
    )
    print(f"✅ הועלו {len(all_docs)} מסמכים ל-Pinecone עם Metadata!")


if __name__ == "__main__":
    ingest_data()


    # בתוך הלולאה ב-ingest_data:
    stats = os.stat(doc_path)
    doc.metadata["last_modified"] = datetime.fromtimestamp(stats.st_mtime).isoformat()
    doc.metadata["file_path"] = doc_path