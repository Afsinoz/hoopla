import string

from .search_utils import load_stopwords


def remove_punctuation(txt:str) -> str:
    translation_table = str.maketrans("", "", string.punctuation)

    return txt.translate(translation_table)


def process_tokenize(txt: str) -> list[str]:
    stopwords_list = load_stopwords()
    processed_txt = remove_punctuation(txt.lower())

    tokenized_txt = processed_txt.split()

    filtered_tokenized_txt = [token for token in tokenized_txt if token not in stopwords_list]

    

    return filtered_tokenized_txt


