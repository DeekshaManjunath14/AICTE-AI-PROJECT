import streamlit as st
import time
import random

# --- Configuration and Setup ---
st.set_page_config(
    page_title="Study Buddy AI Chatbot",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- 1. LLM Simulation Function (Placeholder for LLaMA Integration) ---
def get_llm_response(prompt):
    """
    Placeholder function to simulate the LLaMA-based LLM response.
    In a real deployment, this would connect to an LLM API (e.g., using Hugging Face 
    or a custom endpoint for a LLaMA-based model).
    """
    # Simple keyword detection to vary academic responses
    academic_keywords = ["stuck", "confused", "concept", "exam", "assignment", "explain", "quiz", "deadline"]
    study_strategies = [
        "That concept can be tricky! Let me break down the core idea into three simple steps for you. What specific part are you currently reviewing?",
        "If you're stuck on a problem, let's work through a similar example together. Or, I can generate a quick **5-question quiz** on the topic to check your understanding.",
        "It sounds like you need a plan. Let's create a **micro-schedule** for your assignment. What's the deadline and the main task you need to complete?",
        "I can help summarize that large chapter. What are the three most important keywords from your reading? I'll explain them in detail."
    ]

    # Check for study/confusion keywords
    if any(keyword in prompt.lower() for keyword in academic_keywords):
        return random.choice(study_strategies)
    
    # Generic academic response for other inputs
    return f"I hear you! As your Study Buddy, I'm ready to help you learn. What subject or topic are you working on right now?"

# --- 2. Streamlit UI and Chat Logic ---

def main():
    st.title("🧠 Study Buddy: Your AI Academic Assistant")
    st.markdown("Your personalized companion for concept explanation, quiz generation, and study planning. I am here to enhance your learning experience!")
    st.divider()

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Welcome! I'm your Study Buddy. What subject are you studying today, and where can I help you get started?"}
        ]

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("I'm confused about..."):
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Get assistant response
        with st.chat_message("assistant"):
            with st.spinner("Analyzing concepts..."):
                # Simulate processing delay (Performance requirement)
                time.sleep(random.uniform(0.5, 1.5)) 
                
                response = get_llm_response(prompt)
                st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})

# --- Run the App ---
if __name__ == '__main__':
    main()

# --- Design Suggestion (Custom CSS via Streamlit's markdown) ---
# Note: Streamlit's theming handles mobile responsiveness well
# Adding some basic custom styling here
st.markdown("""
<style>
    .stApp {
        background-color: #f7f9fc; 
        padding: 10px;
    }
    .st-emotion-cache-p5mges { /* Adjusts the chat bubble appearance for a friendlier look */
        background-color: #e6f7ff;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    .st-emotion-cache-1c7ybix { /* Targetting user input container */
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)
