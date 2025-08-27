import os
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
from tools import get_summary_by_title
from better_profanity import profanity
from gtts import gTTS
import os

def tts_save_and_open(text, out="summary.mp3"):
    try:
        tts = gTTS(text=text, lang="ro") 
        tts.save(out)
        os.startfile(out)
    except Exception as e:
        print(f"(TTS a eșuat) {e}")

profanity.load_censor_words()
load_dotenv()
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
client = chromadb.PersistentClient(path=DB_DIR)
embedder = embedding_functions.OpenAIEmbeddingFunction(
    api_key=OPENAI_API_KEY,
    model_name="text-embedding-3-small"
)
collection = client.get_collection(name="books", embedding_function=embedder)

def search_books(query: str, k: int = 3):
    query = (query or "").strip()
    if not query:
        return []
    res = collection.query(query_texts=[query], n_results=k)
    return [m["title"] for m in res.get("metadatas", [[]])[0]]

def chat():
    print("Salut! Spune-mi ce fel de carte cauți (scrie 'exit' ca să ieși).")
    while True:
        user = input("Tu: ").strip()
        if user.lower() in {"exit", "quit"}:
            print("La revedere! ")
            break
        if profanity.contains_profanity(user):
            print("Te rog formulează civilizat. Îți pot recomanda cărți când reformulezi.")
            continue
        titles = search_books(user, k=3)
        if not titles:
            print("Nu am găsit nimic. Încearcă alte cuvinte-cheie (ex: 'magie', 'război', 'aventură').")
            continue

        best = titles[0]
        print(f"\n Recomandare: {best}")
        print(" Rezumat (tool):")
        print(get_summary_by_title(best))
        full_text = f"Recomandare: {best}. Rezumat: {summary}"
        tts_save_and_open(full_text)

        print("-" * 60)

if __name__ == "__main__":
    chat()
