from .preprocess import standardize_text
from .llm_module import get_integrated_output

def analyze_request(user_input):
    """
    Main entry point for the NLP pipeline. 
    1. Standardizes text for processing.
    2. Calls the Integrated Intelligence Hub (LLM-First).
    3. Returns the structured JSON.
    """
    

    text = standardize_text(user_input)
    
    
    result = get_integrated_output(text)
    
    return result

if __name__ == "__main__":

    query = "Book a flight ticket me with my friend tomorrow at 9pm Chennai to Madurai"
    print(f"Goal: {query}")
    print(f"AI:   {analyze_request(query)}")
