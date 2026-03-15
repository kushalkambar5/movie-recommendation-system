from langchain_core.documents import Document

def create_documents(df):
    docs = []

    for row in df.itertuples():
        text = f"""
        Title: {row.title}
        Overview: {row.overview}
        Tagline: {row.tagline}
        Genres: {row.genres}
        Keywords: {row.keywords}
        """

        docs.append(
            Document(
                page_content=text,
                metadata={
                    "title": row.title,
                    "vote_average": row.vote_average,
                    "vote_count": row.vote_count,
                    "status": row.status,
                    "release_date": row.release_date,
                    "revenue": row.revenue,
                    "runtime": row.runtime,
                    "original_language": row.original_language,
                    "imdb_id": row.imdb_id,
                    "poster_path": row.poster_path,
                }
            )
        )

    return docs