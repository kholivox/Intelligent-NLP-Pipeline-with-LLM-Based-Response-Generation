import re

class RegexSlotFinder:
    """
    High-speed, regex-based entity scanner. Used when the 
    primary LLM intelligence is unavailable or offline.
    """
    def __init__(self):

        pass

    def scan(self, text):
        """Identify entities like time, date, and people locally."""
        matches = {}
        clean_input = text.lower()


        time_pat = re.search(r'\b\d{1,2}(?::\d{2})?\s*(?:am|pm)\b', clean_input)
        if time_pat:
            t = time_pat.group(0).strip()
            matches['time'] = re.sub(r'(\d+)\s*(am|pm)', r'\1 \2', t).upper()


        date_kws = r'\b(today|tomorrow|tonight|monday|tuesday|wednesday|thursday|friday|saturday|sunday|next week)\b'
        date_pat = re.search(date_kws, clean_input)
        if date_pat:
            matches['date'] = date_pat.group(0)


        person_pat = re.search(r'\b(?:with|call|my)\s+(?:my\s+)?([a-z]+)\b', text, re.IGNORECASE)
        if person_pat:
            matches['person'] = person_pat.group(1).lower()


        route_pat = re.search(r'\b([a-z]+)\s+to\s+([a-z]+)\b', text, re.IGNORECASE)
        if route_pat:
            matches['origin'] = route_pat.group(1).lower()
            matches['destination'] = route_pat.group(2).lower()
        

        if re.search(r'\bflight\b', clean_input):
            matches['event'] = 'flight'

        return matches


_slot_scanner = None

def find_entities(text):
    """Entry point for searching entities in a string locally."""
    global _slot_scanner
    if _slot_scanner is None:
        _slot_scanner = RegexSlotFinder()
    return _slot_scanner.scan(text)

if __name__ == "__main__":
    example = "Book a flight from Paris to London tomorrow at 10am"
    print(f"Results: {find_entities(example)}")
