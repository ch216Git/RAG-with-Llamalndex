from llama_index.core.workflow import (
    Event,
    StartEvent,
    StopEvent,
    Workflow,
    step,
)
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.vector_stores.pinecone import PineconeVectorStore
from pinecone import Pinecone
import os


# הגדרת אירועים מותאמים אישית
class RouterEvent(Event):
    query: str
    route: str


class RetrievalEvent(Event):
    relevant_nodes: list
    query: str


class RAGWorkflow(Workflow):

    @step
    async def route_query(self, ev: StartEvent) -> RouterEvent:
        query = ev.query.lower()
        # לוגיקת ניתוב פשוטה (ניתן לשדרג ל-LLM Router)
        if any(word in query for word in ["רשימה", "כל ההחלטות", "סיכום", "טבלה"]):
            route = "structured"
        else:
            route = "semantic"
        return RouterEvent(query=query, route=route)

    @step
    async def retrieve_semantic(self, ev: RouterEvent) -> RetrievalEvent:
        if ev.route != "semantic":
            return None

        # חיבור לאינדקס הקיים ב-Pinecone
        pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
        pinecone_index = pc.Index(os.environ["PINECONE_INDEX_NAME"])
        vector_store = PineconeVectorStore(pinecone_index=pinecone_index)
        index = VectorStoreIndex.from_vector_store(vector_store)

        retriever = index.as_retriever(similarity_top_k=3)
        nodes = retriever.retrieve(ev.query)
        return RetrievalEvent(relevant_nodes=nodes, query=ev.query)

    @step
    async def synthesize_response(self, ev: RetrievalEvent) -> StopEvent:
        if not ev: return None

        # כאן ה-LLM מייצר תשובה מה-Nodes (בקיצור לצורך הדוגמה)
        context = "\n".join([n.get_content() for n in ev.relevant_nodes])
        response = f"מבוסס על התיעוד: {context[:200]}..."
        return StopEvent(result=response)

# הרצה (לשימוש ב-Gradio)
# workflow = RAGWorkflow(timeout=60)
# result = await workflow.run(query="מה ההחלטה לגבי ה-DB?")
import asyncio


async def main():
    print("התחלת הרצה של ה-Workflow...")

    # יצירת המופע של ה-Workflow
    workflow = RAGWorkflow(timeout=60)

    # הרצת שאילתה לדוגמה (שני כאן לשאלה שקשורה למסמכים שלך)
    print("שולח שאילתה למערכת...")
    result = await workflow.run(query="מה ההחלטה לגבי ה-DB?")

    print("\n" + "=" * 30)
    print("תוצאה מהמערכת:")
    print(result)
    print("=" * 30)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyError as e:
        print(f"\nשגיאה: חסר משתנה סביבה: {e}")
        print("ודאי שקובץ ה-.env שלך מוגדר כראוי עם PINECONE_API_KEY ו-PINECONE_INDEX_NAME")
    except Exception as e:
        print(f"\nקרתה שגיאה: {e}")