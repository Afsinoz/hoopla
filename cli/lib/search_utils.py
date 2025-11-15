import json
import os 


DEFAULT_SEARCH_LIMIT = 5

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

DATA_PATH = os.path.join(PROJECT_ROOT, "data", "movies.json")

STOPWORD_DATA_PATH = os.path.join(PROJECT_ROOT, 'data', 'stopwords.txt')


def load_movies() -> list[dict]:
    with open(DATA_PATH, "r") as f:
        data = json.load(f)
    return data["movies"]


def load_stopwords() -> list[str]:
    
    with open(STOPWORD_DATA_PATH, "r") as f:
        words = f.read()
    stopwords_list = words.splitlines()

    return stopwords_list 



