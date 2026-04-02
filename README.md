# INTELLIGENT NLP PIPELINE WITH LLM-BASED RESPONSE GENERATION

## OVERVIEW
This system follows a production-grade pipeline architecture:
**User Input** -> **Preprocessing** -> **Intent Classification** -> **Entity Extraction** -> **LLM Generation** -> **Response**

## PROJECT STRUCTURE
- `src/preprocess.py`: Text normalization and cleaning.
- `src/intent_classifier.py`: Predicts intent using ML (SVM) or rule-based logic.
- `src/entity_extractor.py`: Extracts specific entities via regex.
- `src/llm_module.py`: Orchestrates LLM prompt styles and response generation.
- `src/pipeline.py`: Main integration module.
- `app/app.py`: FastAPI application serving the `/predict` endpoint.
- `src/tests.py`: Comprehensive test suite with 10 production examples.

## LLM & PROMPT ENGINEERING

### WHAT IS AN LLM?
A **Large Language Model (LLM)** is a sophisticated AI model trained on massive datasets to understand context, reason, and generate human-like text.

### WHAT IS PROMPT ENGINEERING?
**Prompt Engineering** is the art of crafting specific, high-context instructions to guide an LLM toward producing a desired output format, tone, and accuracy.

### PROMPT COMPARISON (STEP 8)
We compared two distinct prompt styles to optimize response quality:

| Feature | style="basic" | style="structured" (Selected) |
| :--- | :--- | :--- |
| **Template** | "Convert this: intent {intent}, entities {entities}" | Multi-line instruction with Persona and Rules |
| **Output Tone** | Robotic, brief, sometimes lacks grammar. | Professional, helpful, and natural. |
| **Control** | Low: Model often hallucinates intent names. | High: Rules prevent hallucination and enforce brevity. |
| **Result** | Inconsistent | High Quality |

**Why Structured wins:** By defining a **Persona** (Intelligent Assistant) and **Rules** (Be clear, concise), the model understands its role and constraints, resulting in a much more "human" experience.

## HOW IT WORKS: STRUCTURED DATA TO NATURAL RESPONSE
1. **Extraction**: The system identifies that the user wants to `book_flight` to `Paris`.
2. **Templating**: These variables are injected into the *Structured Prompt*.
3. **Synthesis**: The LLM reads the intent and entity, then "wraps" them in a natural sentence based on its language training: *"Sure! I've started looking for flight options to Paris for you."*

## LIMITATIONS
- **External Dependencies**: Requires connection to HuggingFace/OpenAI.
- **Rule-Based Extraction**: Limited to the patterns defined in `entity_extractor.py`.
- **Inference Latency**: Network-based LLM calls may take 1-2 seconds.

## QUICK START

### INSTALLATION
You can install the necessary dependencies using the provided `requirements.txt` file or manually via pip:
```bash
pip install -r requirements.txt
```

### RUN API
```bash
uvicorn app.app:app --reload
```

### RUN TESTS
```bash
python src/tests.py
```
