
import streamlit as st
import uuid

from backend import agent


# ======================================
# PAGE CONFIGURATION
# ======================================

st.set_page_config(
    page_title="Skill Map AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ======================================
# CUSTOM CSS
# ======================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263244;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 5px;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 30px;
}

[data-testid="stChatMessage"] {
    background-color: #172235;
    border: 1px solid #26354b;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 12px;
}

div.stButton > button {
    width: 100%;
    border-radius: 10px;
    background-color: #2563eb;
    color: white;
    border: none;
    padding: 10px;
}

div.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ======================================
# SESSION STATE
# ======================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())


# ======================================
# SIDEBAR
# ======================================

with st.sidebar:

    st.markdown("# 🎯 Skill Map AI")

    st.caption("Your AI-powered career assistant")

    st.divider()

    st.markdown("### Navigation")

    if st.button("➕ New Conversation"):

        st.session_state.messages = []
        st.session_state.thread_id = str(uuid.uuid4())

        st.rerun()

    st.divider()

    st.markdown("### What can I help with?")

    st.markdown("""
    - 📊 Industry Skill Demand
    - 💼 Job Opportunities
    - 🎓 Skill Gap Analysis
    - 🚀 Career Roadmaps
    - 💰 Salary Insights
    """)

    st.divider()

    st.caption("Powered by LangChain + Gemini + Tavily")


# ======================================
# MAIN HEADER
# ======================================

st.markdown(
    '<div class="main-title">Skill Map AI 🚀</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Discover trending skills, explore real job opportunities '
    'and plan your career with AI.'
    '</div>',
    unsafe_allow_html=True
)


# ======================================
# WELCOME SCREEN
# ======================================

if not st.session_state.messages:

    st.markdown("### 👋 Welcome! What would you like to explore?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📊 Generative AI Industry Demand"):
            st.session_state.pending_query = (
                "Analyze the current demand for Generative AI in India."
            )
            st.rerun()

        if st.button("💼 Find AI Internships"):
            st.session_state.pending_query = (
                "Find AI and Generative AI internship opportunities in India."
            )
            st.rerun()

    with col2:
        if st.button("🎓 Skills to Become an AI Engineer"):
            st.session_state.pending_query = (
                "What skills should I learn to become an AI Engineer?"
            )
            st.rerun()

        if st.button("🚀 Create My Learning Roadmap"):
            st.session_state.pending_query = (
                "Create a learning roadmap for becoming a Generative AI Engineer."
            )
            st.rerun()


# ======================================
# DISPLAY CHAT HISTORY
# ======================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ======================================
# USER INPUT
# ======================================

prompt = st.chat_input(
    "Ask about skills, jobs, salaries or career opportunities..."
)

if "pending_query" in st.session_state:

    prompt = st.session_state.pending_query

    del st.session_state.pending_query


# ======================================
# CONNECT FRONTEND TO BACKEND
# ======================================

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Analyzing industry trends and searching jobs..."):

            try:

                response = agent.invoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ]
                    },
                    config={
                        "configurable": {
                            "thread_id": st.session_state.thread_id
                        }
                    }
                )

                answer = response["messages"][-1].content

                if isinstance(answer, list):
                    answer = "\n".join(
                        str(block.get("text", block))
                        if isinstance(block, dict)
                        else str(block)
                        for block in answer
                    )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                error_message = f"Something went wrong: {str(e)}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
