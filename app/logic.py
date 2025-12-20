def analyze_text(text):
    """
    Simple logic function that analyzes user input
    """
    text_length = len(text)
    word_count = len(text.split())

    return {
        "original_text": text,
        "length": text_length,
        "word_count": word_count
    }
