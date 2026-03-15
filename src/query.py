from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    "data/vector_index/movie_index",
    embedding_model,
    allow_dangerous_deserialization=True
)

results = vectorstore.similarity_search(
    "car racing",
    k=5
)

for r in results:
    print(r.metadata["title"])