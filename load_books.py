import os
import chromadb
from dotenv import load_dotenv
from chromadb.utils import embedding_functions

load_dotenv()  
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY is not set. Set it in your environment or .env file.")
DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
os.makedirs(DB_DIR, exist_ok=True)

client = chromadb.PersistentClient(path=DB_DIR)
embedder = embedding_functions.OpenAIEmbeddingFunction(
    api_key=OPENAI_API_KEY,
    model_name="text-embedding-3-small"
)
collection = client.get_or_create_collection(
    name="books",
    embedding_function=embedder
)
with open("book_summaries.txt", "r", encoding="utf-8") as f:
    raw = f.read()

entries = [e.strip() for e in raw.split("## Title: ") if e.strip()]
docs, metas, ids = [], [], []
for i, entry in enumerate(entries):
    lines = entry.splitlines()
    title = lines[0].strip()
    summary = "\n".join(lines[1:]).strip()
    docs.append(summary)
    metas.append({"title": title})
    ids.append(f"book_{i}")
collection.upsert(documents=docs, metadatas=metas, ids=ids)
print(f"Loaded {len(ids)} books with OpenAI embeddings into ChromaDB at: {DB_DIR}")
