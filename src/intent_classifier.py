import re

class LocalIntentFinder:
    """
    High-speed, keyword-based intent fallback. Used when the 
    primary LLM intelligence is unavailable or offline.
    """
    def __init__(self):

        pass

    def check(self, text):
        """Identify intent using local heuristic rules."""
        raw = text.lower()
        

        if any(k in raw for k in ["meeting", "appointment", "calendar"]):
            if any(k in raw for k in ["cancel", "delete"]): return "cancel_meeting"
            if any(k in raw for k in ["reschedule", "change"]): return "reschedule_meeting"
            if any(k in raw for k in ["check", "list"]): return "query_schedule"
            return "create_meeting"
        

        if any(k in raw for k in ["remind", "reminder", "call"]): return "set_reminder"
        if any(k in raw for k in ["task", "todo", "do"]): 
            if any(k in raw for k in ["remove", "delete"]): return "delete_task"
            return "add_task"


        if any(k in raw for k in ["weather", "temp"]): return "get_weather"
        if any(k in raw for k in ["flight", "booking", "travel"]): return "book_flight"
        
        return "general_query"


_intent_engine = None

def detect_intent(text):
    """Entry point for identifying the user's primary goal locally."""
    global _intent_engine
    if _intent_engine is None:
        _intent_engine = LocalIntentFinder()
    return _intent_engine.check(text)

if __name__ == "__main__":
    query = "Set a meeting with the team"
    print(f"Goal: {query}")
    print(f"Detected: {detect_intent(query)}")
