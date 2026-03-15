# RAG Movie Recommendation System

A Retrieval-Augmented Generation (RAG) based movie recommendation system built using FAISS, LangChain, and Hugging Face sentence transformers.

## Prerequisites
- Python 3.10+
- [uv](https://github.com/astral-sh/uv) package manager (recommended) or `pip`

## Setup & Installation

1. Clone this repository to your local machine:
   ```bash
   git clone <your-repo-link>
   cd RAG_Movie_Recommendation_System
   ```

2. Install the required dependencies:
   If you are using `uv`:
   ```bash
   uv sync
   ```
   Or using pip:
   ```bash
   pip install langchain-community langchain-core sentence-transformers faiss-cpu pandas
   ```

## Creating the Vector Index

Before querying the recommendation system, you will need to generate the vector index. The system uses a local FAISS vector store that embeds movie metadata (title, overview, tagline, genres, keywords).

> **⚠️ IMPORTANT:** Creating the vector index is a highly compute-intensive process. Depending on your machine's hardware, it is expected to take **approximately 1 hour** to completely process and embed the dataset.

To build the index, run the initialization script which generates and saves the local Faiss index into `data/vector_index/movie_index`:

```bash
python src/__init__.py
```

## Running the Model

Once the vector index has been successfully created, you can query the RAG model to get movie recommendations.

To run a query, execute the `query.py` script:

```bash
python src/query.py
```

*Note: By default, `query.py` searches for "car racing". You can easily modify the script to search for any other genres, keywords, or plots you are interested in.*

## Project Structure
- `src/embedder.py` - Logic to generate Hugging Face embeddings and save the FAISS vector store.
- `src/loader.py` - Loads and cleans the raw movie dataset (`processed_data.csv`).
- `src/preprocessor.py` - Converts the Pandas dataframe into LangChain `Document` format for embedding.
- `src/query.py` - Loads the stored FAISS vector index and performs similarity searches.
- `data/` - Holds your processed CSV data and the FAISS vector index output.
