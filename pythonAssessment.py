"""
pythonAssessment.py
Text analysis tasks on a news article.
"""

import re
from collections import Counter

ARTICLE_FILE = "news_article.txt"


def read_article(filename):
    """Read the article text file into a single string."""
    with open(filename, "r", encoding="utf-8-sig") as file:
        return file.read()


def get_words(text):
    """Lowercase the text, strip punctuation/special characters, return a list of words."""
    cleaned = re.sub(r"[^\w\s]", "", text.lower())
    return cleaned.split()


def count_specific_word(text, word):
    """Return how many times `word` appears in `text` (0 if none)."""
    return get_words(text).count(word.lower())


def identify_most_common_word(text):
    """Return the most common word in `text`, or None for an empty string."""
    words = get_words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length as a float (0 for an empty string)."""
    words = get_words(text)
    if not words:
        return 0
    return sum(len(word) for word in words) / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs (blocks separated by empty lines). Empty string -> 1."""
    if not text.strip():
        return 1
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """Return the number of sentences (ending in . ! or ?). Empty string -> 1."""
    if not text.strip():
        return 1
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    return len(sentences)


def main():
    article = read_article(ARTICLE_FILE)

    search_word = input("Enter a word to count: ")
    print(f"'{search_word}' appears {count_specific_word(article, search_word)} time(s).")

    print(f"Most common word: {identify_most_common_word(article)}")
    print(f"Average word length: {calculate_average_word_length(article):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(article)}")
    print(f"Number of sentences: {count_sentences(article)}")


if __name__ == "__main__":
    main()