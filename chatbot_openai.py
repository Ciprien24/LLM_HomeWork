import os, json, time
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
from openai import OpenAI
from tools import get_summary_by_title
from gtts import gTTS
from better_profanity import profanity
def tts_save_and_open(text, out=None):
    if not text:
        return
    if out is None:
        out = f"summary_{int(time.time())}.mp3"
    try:
        tts = gTTS(text=text, lang="ro") 
        tts.save(out)
        try:
            os.startfile(out)
        except Exception:
            pass
    except Exception as e:
        print(f"(TTS a eșuat) {e}")

load_dotenv()
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]

oai = OpenAI(api_key=OPENAI_API_KEY)

DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
vs = chromadb.PersistentClient(path=DB_DIR)

embedder = embedding_functions.OpenAIEmbeddingFunction(
    api_key=OPENAI_API_KEY, model_name="text-embedding-3-small"
)

collection = vs.get_collection(name="books", embedding_function=embedder)

profanity.load_censor_words()

def rag_candidates(query: str, k: int = 3):
    res = collection.query(query_texts=[query], n_results=k)
    return [m["title"] for m in res.get("metadatas", [[]])[0]]

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_summary_by_title",
            "description": "Returnează rezumatul complet al unei cărți pentru un titlu EXACT.",
            "parameters": {
                "type": "object",
                "properties": {"title": {"type": "string"}},
                "required": ["title"],
                "additionalProperties": False,
            },
        },
    }
]

def run_chat():
    print("Salut! Spune-mi ce fel de carte cauți (scrie 'exit' ca să ieși).")
    while True:
        user = input("Tu: ").strip()
        if user.lower() in {"exit", "quit"}:
            print("La revedere! ")
            break
        if not user:
            continue
        if profanity.contains_profanity(user):
            print("Te rog formulează civilizat. Îți pot recomanda cărți când reformulezi.")
            continue

        cands = rag_candidates(user, k=3)
        if not cands:
            print("Nu am găsit nimic. Încearcă alte cuvinte-cheie.")
            continue

        system_msg = (
            "Ești un asistent care recomandă cărți. Ți se vor oferi câteva titluri candidate (RAG). "
            "Alege cel mai potrivit titlu pentru cererea utilizatorului și APELĂ TOOL-UL "
            "get_summary_by_title cu titlul EXACT. După tool call, oferă recomandarea și rezumatul."
        )
        user_msg = f"Cerință: {user}\nTitluri candidate (RAG): {cands}\nAlege unul și folosește tool-ul."

        first = oai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": system_msg},
                      {"role": "user", "content": user_msg}],
            tools=tools,
            tool_choice="auto",
        )
        m = first.choices[0].message

        final_text = ""
        if getattr(m, "tool_calls", None):
            for call in m.tool_calls:
                if call.function.name == "get_summary_by_title":
                    args = json.loads(call.function.arguments or "{}")
                    title = args.get("title", "")
                    summary = get_summary_by_title(title)

                    follow = oai.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[
                            {"role": "system", "content": system_msg},
                            {"role": "user", "content": user_msg},
                            m,
                            {"role": "tool", "tool_call_id": call.id,
                             "name": "get_summary_by_title", "content": summary},
                        ],
                    )
                    final_text = follow.choices[0].message.content or ""
        else:
            final_text = m.content or "Nicio recomandare."

        print("\n" + final_text + "\n" + "-" * 60)

        try:
            tts_save_and_open(final_text)
        except Exception as e:
            print(f"(TTS skip) {e}")

if __name__ == "__main__":
    run_chat()
