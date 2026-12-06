"""
pythonAssessment.py
Text analysis tasks on a news article.
"""

import re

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
    words = get_words(text)
    target = word.lower()
    count = 0
    for current in words:
        if current == target:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the most common word in `text`, or None for an empty string."""
    words = get_words(text)
    if len(words) == 0:
        return None

    counts = {}
    for current in words:
        if current in counts:
            counts[current] += 1
        else:
            counts[current] = 1

    most_common = None
    highest = 0
    for current, total in counts.items():
        if total > highest:
            highest = total
            most_common = current
    return most_common


def calculate_average_word_length(text):
    """Return the average word length as a float (0 for an empty string)."""
    words = get_words(text)
    if len(words) == 0:
        return 0

    total_letters = 0
    for current in words:
        total_letters += len(current)
    return total_letters / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs (blocks separated by empty lines). Empty string -> 1."""
    if text.strip() == "":
        return 1

    lines = text.split("\n")
    count = 0
    inside_paragraph = False
    index = 0
    while index < len(lines):
        if lines[index].strip() == "":
            inside_paragraph = False
        elif not inside_paragraph:
            count += 1
            inside_paragraph = True
        index += 1
    return count


def count_sentences(text):
    """Return the number of sentences (ending in . ! or ?). Empty string -> 1."""
    if text.strip() == "":
        return 1

    count = 0
    for piece in re.split(r"[.!?]+", text):
        if piece.strip() != "":
            count += 1
    return count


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