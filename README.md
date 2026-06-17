StudioOps AI
Memory-Driven Operations Agent
26.6.2 [first version]

<img width="1918" height="802" alt="Screenshot 2026-06-17 175509" src="https://github.com/user-attachments/assets/5ca5e8af-d35d-4e4a-8881-77315eb1cacf" />

Overview / Description StudioOps AI is an advanced, memory-driven operations management assistant. It acts as a hyper-intelligent organizational brain that securely tracks workflows, manages vendor relationships, records standard operating procedures (SOPs), and analyzes operational bottlenecks using long-term JSON memory.

Features

Cognitive Memory Architecture: Categorizes data into Procedural, Semantic, Organizational, Insight, and Episodic memory banks.
@ Mentions: Instantly link memory entities directly in the chat using native @ tagging.
Interactive Suggestions: Dynamic LLM-driven follow-up buttons that can intelligently auto-populate or auto-submit based on conversational context.
Background Hindsight Sync: Live extraction of state changes into JSON during conversational turns.
Transparent Thinking: Full visibility into the LLM's cross-referencing and memory updates in collapsible drop-downs.
Architecture / How It Works The system is built on an event-driven loop. The frontend captures natural language, enriching it with memory context from the Hindsight API (JSON datastore). A primary LLM call streams the assistant response using <thinking>, <options>, and <recommendations> XML nodes. In the background, a highly deterministic extraction agent parses the chat interaction into a strict schema, saving it to disk and updating the global app state.

Tech Stack

Frontend: Streamlit, Custom HTML/CSS (Glassmorphism), Vanilla JavaScript (DOM manipulation)
LLM Engine: Groq API (llama-3.3-70b-versatile)
Storage: Local JSON (Hindsight DB mock)
Installation & Configuration

Clone the repository.
Add your Groq API key to a .env file: GROQ_API_KEY=your_key
Install requirements: pip install streamlit groq python-dotenv
Usage Run the application using streamlit run app.py. Use the chat box to converse. Click @ or type @ to tag existing memory. View your structured memory in the sidebar.

Folder Structure

app.py: Main application logic, UI layout, JS injection, and LLM orchestration.
.env: Secret keys.
hindsight_memory_mock_user.json (Auto-generated): The cognitive memory datastore.
Roadmap

Multi-user authentication & granular RBAC.
Integration with live Slack/Teams channels.
Vector embeddings for unstructured document retrieval.
Authors / Team Built by the Memory Support Agent Development Team.
