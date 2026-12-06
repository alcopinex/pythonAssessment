# pythonAssessment.py
# Text analysis of a news article.
# The article must be saved in a file called article.txt (same folder as this script).


def get_words(text):
    """Turn text into a list of lowercase words with no punctuation."""
    text = text.lower()

    # Replace dashes with spaces so joined words get separated
    text = text.replace("-", " ")
    text = text.replace("—", " ")
    text = text.replace("–", " ")

    # Remove punctuation marks
    punctuation = ".,!?;:\"'()[]{}“”‘’…"
    for mark in punctuation:
        text = text.replace(mark, "")

    # split() breaks the text into words (spaces and new lines are removed)
    return text.split()


def count_specific_word(text, search_word):
    """Count how many times search_word appears in text. Returns 0 if none."""
    words = get_words(text)
    search_word = search_word.lower().strip()

    count = 0
    for word in words:
        if word == search_word:
            count = count + 1
    return count


def identify_most_common_word(text):
    """Return the most common word. Returns None for an empty string."""
    words = get_words(text)
    if len(words) == 0:
        return None

    # Dictionary to store each word and how many times it appears
    word_counts = {}
    for word in words:
        if word in word_counts:
            word_counts[word] = word_counts[word] + 1
        else:
            word_counts[word] = 1

    # Find the word with the biggest count
    most_common_word = None
    highest_count = 0
    for word in word_counts:
        if word_counts[word] > highest_count:
            highest_count = word_counts[word]
            most_common_word = word
    return most_common_word


def calculate_average_word_length(text):
    """Return the average word length as a float. Returns 0 for an empty string."""
    words = get_words(text)
    if len(words) == 0:
        return 0

    total_letters = 0
    for word in words:
        total_letters = total_letters + len(word)
    return total_letters / len(words)


def count_paragraphs(text):
    """Count paragraphs (blocks of text separated by empty lines).
    Returns 1 for an empty string."""
    paragraph_count = 0
    in_paragraph = False  # True while we are reading lines of a paragraph

    for line in text.split("\n"):
        if line.strip() == "":
            in_paragraph = False  # empty line = the paragraph has ended
        else:
            if not in_paragraph:
                paragraph_count = paragraph_count + 1  # a new paragraph begins
                in_paragraph = True

    if paragraph_count == 0:
        return 1
    return paragraph_count


def count_sentences(text):
    """Count sentences (they end with . ! or ?). Returns 1 for an empty string."""
    # Make every sentence end with a full stop, then split on full stops
    text = text.replace("!", ".")
    text = text.replace("?", ".")
    parts = text.split(".")

    sentence_count = 0
    for part in parts:
        if part.strip() != "":  # ignore empty pieces
            sentence_count = sentence_count + 1

    if sentence_count == 0:
        return 1
    return sentence_count


def main():
    # Read the article into a string
    try:
        with open("article.txt", "r", encoding="utf-8", errors="ignore") as file:
            article = file.read()
    except FileNotFoundError:
        print("Could not find article.txt. Save the article in this folder first.")
        return

    print("=== News Article Analysis ===")

    # Keep asking for a word until the user types 'quit'
    # (If no keyboard input is available, we simply skip this step)
    try:
        word = input("Enter a word to count (or type 'quit'): ")
        while word.lower() != "quit":
            if word.strip() == "":
                print("Please enter a word.")
            else:
                print("The word", word, "appears", count_specific_word(article, word), "time(s).")
            word = input("Enter another word (or type 'quit'): ")
    except EOFError:
        print()

    print()
    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", round(calculate_average_word_length(article), 2))
    print("Number of paragraphs:", count_paragraphs(article))
    print("Number of sentences:", count_sentences(article))

    # A for loop that counts a few common words
    print()
    print("Counts for some common words:")
    for common_word in ["the", "and", "of", "to", "in"]:
        print(common_word, "->", count_specific_word(article, common_word))


# This line makes main() run only when you run this file directly
if __name__ == "__main__":
    main()