# 🎯 Skill Map AI Agent

**An AI-powered career intelligence assistant that helps users explore in-demand skills, understand industry trends, and discover relevant job opportunities.**

## 📌 Overview

Choosing the right skills and understanding what the job market expects can be challenging, especially for students and aspiring developers.

**Skill Map AI Agent** is an AI-powered assistant designed to simplify this process. It combines Large Language Models (LLMs), external search tools, and real-time job-search APIs to provide career-related insights through a conversational interface.

Instead of manually researching different technologies and searching across multiple platforms, users can interact with an AI agent to explore industry-demanded skills, understand career opportunities, and search for relevant job listings.

## ✨ Key Features

- **Industry Skill Analysis:** Explore skills and technologies relevant to a selected career domain.
- **Industry Trends:** Retrieve information about current industry trends using web search.
- **Job Search Integration:** Search for job opportunities based on a skill and preferred location.
- **AI-Powered Conversations:** Interact with the agent using natural language.
- **Tool-Based AI Agent:** The LLM can use external tools to gather information instead of relying only on its internal knowledge.
- **Conversational Memory:** Maintain conversation context using LangGraph checkpointing.
- **Interactive Interface:** Access the agent through a Streamlit-based chat interface.

## 🏗️ System Architecture

The project follows a tool-augmented AI agent architecture.

```text
             USER
               |
               v
       STREAMLIT FRONTEND
               |
               v
        LANGCHAIN AGENT
               |
               v
          GEMINI LLM
               |
       +-------+-------+
       |               |
       v               v
 INDUSTRY SEARCH    JOB SEARCH
       |               |
       v               v
  TAVILY SEARCH     JSEARCH API
       |               |
       +-------+-------+
               |
               v
       RESULTS & INSIGHTS
               |
               v
          USER RESPONSE
```

### How It Works

1. The user enters a career-related query through the Streamlit interface.
2. The query is passed to the LangChain agent.
3. Gemini processes the request and determines whether external tools are needed.
4. The agent can invoke the industry-search tool or job-search tool.
5. External services return relevant information.
6. The agent processes the results and generates a conversational response.
7. LangGraph checkpointing helps maintain conversation state.

## 🛠️ Tech Stack

| Technology    | Purpose                                   |
| ------------- | ----------------------------------------- |
| Python        | Core programming language                 |
| LangChain     | AI agent development and tool integration |
| LangGraph     | Agent state and conversational memory     |
| Google Gemini | Large Language Model                      |
| Tavily Search | Industry research and web search          |
| JSearch API   | Job listing retrieval                     |
| Streamlit     | Interactive frontend                      |
| Requests      | External API communication                |
| Python-dotenv | Environment variable management           |

## 📂 Project Structure

```text
skill_map_agent/
│
├── backend.py          # AI agent, tools and model configuration
├── app.py              # Streamlit frontend
├── requirements.txt    # Project dependencies
├── .env                # API credentials (not uploaded)
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/skill_map_agent.git
```

```bash
cd skill_map_agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project root and add the API credentials required by the backend.

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
RAPIDAPI_KEY=your_rapidapi_key
```

Make sure the variable names match those used in `backend.py`.

**Important:** Never upload your `.env` file or expose API credentials in your GitHub repository.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to interact with the application.

## 💡 Example Queries

Users can interact with the agent using questions such as:

- What skills are currently in demand for Generative AI developers?
- What technologies should I learn to become an AI Engineer?
- Search for Python developer jobs in India.
- Find Generative AI job opportunities in Hyderabad.
- What are the important skills required for a LangChain developer?

## 🔮 Future Improvements

- Personalized skill-gap analysis based on a user's existing skills.
- Structured learning roadmaps for specific career roles.
- Job recommendations based on user profiles.
- Resume analysis and job-description matching.
- Persistent conversation history.
- Deployment as a publicly accessible web application.

## 🎯 Project Objective

The objective of Skill Map AI Agent is to demonstrate how LLMs, external APIs, and tool-calling agents can work together to build a practical AI-powered career assistance application.

This project explores the development of AI agents that can retrieve external information, interact with APIs, maintain conversational context, and deliver useful responses through a user-friendly interface.

## 👨‍💻 Author

**Vivaswath**

AI / Generative AI Developer | Computer Science Student

[GitHub](https://github.com/YOUR_USERNAME)

---

⭐ If you find this project interesting, consider giving the repository a star!
