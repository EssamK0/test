def sentiment_analyser(text):
    """
    Analyzes sentiment based on word count.
    Returns True if word count is more than 5, False otherwise.
    """
    words = text.split()
    word_count = len(words)
    
    return word_count > 5


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "Hello",                           # 1 word -> False
        "Hello world",                      # 2 words -> False
        "Hello world today",                # 3 words -> False
        "Hello world today here",           # 4 words -> False
        "Hello world today here now",       # 5 words -> False
        "Hello world today here now there", # 6 words -> True
    ]
    
    for test in test_cases:
        result = sentiment_analyser(test)
        print(f"'{test}' ({len(test.split())} words): {result}")