# 🤖 Agentic RAG for Coding Documentation

מערכת RAG מתקדמת לניהול ידע מתוך קבצי תיעוד (`.md`) של כלי Agentic Coding כמו Cursor, Claude Code ו-Kiro.

## 🚀 תכונות עיקריות
- **Hybrid Search**: שילוב בין חיפוש סמנטי (Vector Search) לחילוץ נתונים מובנה (Structured Extraction).
- **Event-Driven Architecture**: ניהול תהליך השאילתה באמצעות Workflow מבוסס אירועים.
- **Multi-Tool Context**: איחוד מידע ממספר כלי פיתוח במקביל תוך שמירה על Metadata.

## 📋 דוגמאות לשאילתות
| סוג שאלה | דוגמה | מה קורה מאחורי הקלעים |
| :--- | :--- | :--- |
| **שאלה על מושג** | "מה הצבע העיקרי שנבחר לדיזיין?" | המערכת מבצעת חיפוש סמנטי ב-Pinecone למציאת ה-Chunks הכי קרובים. |
| **שליפת רשימה** | "תן לי רשימה של כל ההחלטות הטכניות." | ה-Router מזהה צורך ברשימה ומפעיל את ה-Extractor לשליפה מובנית מתוך ה-JSON. |

## 🛠 הרצה
1. התקינו דרישות: `pip install llama-index pinecone-client cohere gradio`
2. הגדירו משתני סביבה ל-API Keys.
3. הריצו את `ingest.py` לטעינת נתונים.
4. הריצו את `app.py` לממשק המשתמש.
5. graph TD
    A[StartEvent: User Query] --> B{Router Step}
    B -- "שאלה כללית" --> C[Semantic Retrieval Event]
    B -- "בקשת רשימה/מידע מובנה" --> D[Structured Extraction Event]
    C --> E[Response Synthesis Step]
    D --> E
    E --> F[StopEvent: Final Answer]
    
    subgraph "Vector Store"
    C -.-> Pinecone[(Pinecone DB)]
    end
    
    subgraph "Structured Data"
    D -.-> JSON[(Extracted JSON)]
    end