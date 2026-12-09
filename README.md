A Streamlit chat interface for an AI study assistant that helps students with academic concerns such as confusing concepts, exams, assignments and deadlines.

## Current status
Prototype. The chat interface is complete, and the reply logic is a placeholder: responses are selected from predefined study-help messages using keyword matching. The `get_llm_response` function is the integration point for an LLM (for example a LLaMA-based model through an API).

## Features
- Chat interface with conversation history kept for the session
- Keyword detection for academic topics (stuck, confused, exam, assignment, quiz, deadline)
- Predefined study-help replies: concept breakdown, practice quiz offer, micro-schedule for assignments, chapter summary
- Custom page styling

## Tech stack
- Python
- Streamlit
