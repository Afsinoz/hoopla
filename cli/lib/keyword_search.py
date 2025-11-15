from .search_utils import DEFAULT_SEARCH_LIMIT, load_movies

from .preprocessing_text import process_tokenize


def search_command(query:str, limit: int=DEFAULT_SEARCH_LIMIT) -> list[dict]:
    movies = load_movies()
    results = []

    for movie in movies:
        query_tokens = process_tokenize(query)

        title_tokens = process_tokenize(movie["title"])

        if has_matching_token(query_tokens,title_tokens):
            results.append(movie)
            if len(results) >= limit:
                break
    return results


def has_matching_token(query_tokens:list[str], title_tokens:list[str]) -> bool:

        for query_token in query_tokens:

            for title_token in title_tokens:

                if query_token in title_token:
                    return True
        return False


