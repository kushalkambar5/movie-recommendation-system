from embedder import embed_vector
from loader import load_data
from preprocessor import create_documents


data = load_data("data/processed/processed_data.csv")
docs = create_documents(data)
embed_vector(docs)
