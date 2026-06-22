import re
from collections import Counter

def count_specific_word(text, word):
    # Normalize case and split by non-alphabetic characters
    words = re.findall(r'\b\w+\b', text.lower())
    return words.count(word.lower())

def identify_most_common_word(text):
    words = re.findall(r'\b\w+\b', text.lower())
    counter = Counter(words)
    return counter.most_common(1)[0][0] if counter else None

def calculate_average_word_length(text):
    words = re.findall(r'\b\w+\b', text)
    if not words:
        return 0.0
    total_length = sum(len(word) for word in words)
    return total_length / len(words)

def count_paragraphs(text):
    # Paragraphs separated by two or more newlines
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    return len(paragraphs)

def count_sentences(text):
    # Split by ., ?, !
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return len(sentences)

# Example usage with a sample article text
if __name__ == "__main__":
    # Replace this with the actual article text you’re analyzing
    article_text = """This is a sample news article.
It has multiple sentences. Some are short! Others are longer?

This is a new paragraph with more content.
It continues with another sentence."""

    # Demonstrate while loop (rubric requirement)
    i = 0
    words = re.findall(r'\b\w+\b', article_text)
    while i < len(words):
        if len(words[i]) > 6:  # if/else usage
            print(f"Long word found: {words[i]}")
        else:
            pass
        i += 1

    # For loop usage
    for w in words[:5]:
        print("Word:", w)

    print("Specific word count (article):", count_specific_word(article_text, "article"))
    print("Most common word:", identify_most_common_word(article_text))
    print("Average word length:", calculate_average_word_length(article_text))
    print("Paragraph count:", count_paragraphs(article_text))
    print("Sentence count:", count_sentences(article_text))
