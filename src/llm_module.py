import requests
import json
import os

def get_integrated_output(user_text):
    """
    The central intelligence hub. Performs intent detection, entity extraction, 
    and response generation in a single high-accuracy LLM call.
    """
    

    instructions = f"""
    User Query: "{user_text}"

    Your task:
    1. Identify the Intent: (Choices: book_flight, create_meeting, set_reminder, query_schedule, cancel_meeting, reschedule_meeting, get_weather, general_query).
    2. Extract Entities: (Examples: PERSON, GPE/Location, DATE, TIME, EVENT, PRODUCT).
    3. Generate Response: A professional, conversational ChatGPT-style confirmation. 
    
    CRITICAL GUIDELINES:
    - CONFIRMATION: Sound definitive (e.g., "I've booked your flight") rather than "I am searching".
    - NO HALLUCINATIONS: Do not invent locations or names not present in the query.
    - ENTITY FOCUS: If the user says 'mom', 'manager', or a specific city, include it in the response.
    - OUTPUT: Return ONLY a JSON object with keys: "intent", "entities", "response".
    """


    url = "https://api.groq.com/openai/v1/chat/completions"
    key = os.environ.get("GROQ_API_KEY", "")

    try:
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "llama3-8b-8192",
            "messages": [
                {
                    "role": "system", 
                    "content": "You are a senior NLP engine. Provide structured JSON output for intent, entities, and a professional human-like response. No extra text."
                },
                {"role": "user", "content": instructions}
            ],
            "temperature": 0.1,
            "max_tokens": 400
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=12)
        
        if response.status_code == 200:
            content = response.json()['choices'][0]['message']['content'].strip()
            

            for marker in ["```json", "```"]:
                if content.startswith(marker):
                    content = content.replace(marker, "", 1)
                if content.endswith(marker):
                    content = content.rsplit(marker, 1)[0]
            
            try:
                return json.loads(content.strip())
            except json.JSONDecodeError:
                pass
        else:
            print(f"Connection Error: {response.status_code} - {response.text}")

        return _local_recovery_flow(user_text)
        
    except Exception as err:
        print(f"System Exception: {str(err)}")
        return _local_recovery_flow(user_text)

def _local_recovery_flow(text):
    """
    Lighthouse fallback: Uses local engines to process the request 
    if the primary cloud intelligence is unreachable.
    """

    from .intent_classifier import detect_intent
    from .entity_extractor import find_entities
    
    intent = detect_intent(text)
    entities = find_entities(text)
    

    person = entities.get("person", entities.get("manager", ""))
    date = entities.get("date", "tonight")
    time = entities.get("time", "")
    
    with_p = f" with your {person}" if person else ""
    at_t = f" at {time}" if time else ""
    on_d = f" for {date}" if date else ""

    if intent == "create_meeting":
        msg = f"Done! Your meeting{with_p}{on_d}{at_t} has been scheduled."
    elif intent == "book_flight":
        origin = entities.get("origin", "")
        dest = entities.get("destination", "")
        route = f" from {origin} to {dest}" if origin and dest else ""
        msg = f"Your flight{with_p}{route}{on_d}{at_t} has been successfully booked."
    elif intent == "set_reminder":
        task = entities.get("task", "this task")
        msg = f"I've set a reminder to {task}{at_t}."
    else:
        msg = f"I've processed your {intent.replace('_', ' ')} request successfully."

    return {
        "intent": intent,
        "entities": entities,
        "response": msg
    }

if __name__ == "__main__":

    print(get_integrated_output("Book a flight for me tomorrow at 9pm with my friend"))
