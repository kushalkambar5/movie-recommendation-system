import pandas as pd

x= "data/processed/processed_data.csv"

def load_data(path):
    df = pd.read_csv(path)

    columns_to_keep = [
        "title",
        "vote_average",
        "vote_count",
        "status",
        "release_date",
        "revenue",
        "runtime",
        "imdb_id",
        "original_language",
        "overview",
        "poster_path",
        "tagline",
        "genres",
        "keywords"
    ]

    df = df[columns_to_keep]

    # remove movies without description
    df = df.dropna(subset=["overview"])

    return df