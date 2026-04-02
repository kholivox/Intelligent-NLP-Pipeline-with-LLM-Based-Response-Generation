import re
import urllib.parse
from string import punctuation

class PreProcessor:
    """
    Standardizes the raw user input into a clean string for processing.
    Handles URL decoding and structural cleanup without losing context.
    """
    def __init__(self):

        pass

    def clean_query(self, raw_text):
        """Perform basic structural cleanup and typo fixing."""
        if not raw_input_str or not isinstance(raw_input_str, str):
            return ""


        text = urllib.parse.unquote(raw_text)
        

        match = re.search(r'\/\?q=([^ ]+)', text)
        if match:
            text = match.group(1).replace('%20', ' ')
        

        text = re.sub(r'HTTP\/\d+\.\d+', '', text).strip()


        corrections = {
            r'\bmanage\b': "manager",
            r'\bticke\b': "ticket",
            r'\bremin\b': "remind",
            r'\bsechedule\b': "schedule"
        }
        for pattern, replacement in corrections.items():
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)

        return text


_preprocessor = None

def get_preprocessor():
    """Access the central pre-processor instance manually."""
    global _preprocessor
    if _preprocessor is None:
        _preprocessor = PreProcessor()
    return _preprocessor

def standardize_text(text):
    """Entry point for normalizing text while preserving its original meaning."""
    global raw_input_str
    raw_input_str = text
    return get_preprocessor().clean_query(text)

if __name__ == "__main__":
    test_case = "Book%20a%20ticke%20tonight"
    print(f"Original: {test_case}")
    print(f"Cleaned:  {standardize_text(test_case)}")
