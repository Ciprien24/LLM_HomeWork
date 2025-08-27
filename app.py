import os
import streamlit as st
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
from tools import get_summary_by_title
load_dotenv()
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"] 
DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")
client = chromadb.PersistentClient(path=DB_DIR)
embedder = embedding_functions.OpenAIEmbeddingFunction(
    api_key=OPENAI_API_KEY,
    model_name="text-embedding-3-small"
)

collection = client.get_collection(name="books", embedding_function=embedder)

st.set_page_config(page_title="Smart Librarian", page_icon="📚")
st.title("📚 Smart Librarian")
q = st.text_input("Ce carte cauți? (ex: „magie și aventură”)")
k = st.slider("Câte rezultate să caut?", 1, 5, 3)
if st.button("Caută") and q:
    try:
        res = collection.query(query_texts=[q], n_results=k)
        titles = [m["title"] for m in res.get("metadatas", [[]])[0]]
        if not titles:
            st.warning("Nu am găsit nimic. Încearcă alte cuvinte-cheie (ex: „prietenie”, „război”).")
        else:
            best = titles[0]
            st.success(f"Recomandare: {best}")
            st.markdown("**Rezumat (tool):**")
            st.write(get_summary_by_title(best))

            with st.expander("Alte potriviri"):
                st.write(titles)
    except Exception as e:
        st.error(f"Eroare la căutare: {e}")
