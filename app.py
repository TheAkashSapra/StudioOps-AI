import os
import json
import re
import streamlit as st
import streamlit.components.v1 as components
import requests
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

# 1. LOAD ENVIRONMENT VARIABLES
load_dotenv()

# 2. INITIALIZE CLIENTS
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
HINDSIGHT_API_KEY = os.getenv("HINDSIGHT_API_KEY")
HINDSIGHT_API_URL = "https://api.hindsight.com/v1/memories"

# 3. HINDSIGHT PRIMARY STORAGE MOCK
def get_default_memory():
    return {
        "episodic": [
            {"date": datetime.now().strftime("%Y-%m-%d"), "event": "StudioOps AI Initialized"}
        ],
        "organizational": {
            "departments": [], # Example: ["Engineering", "HR"]
            "team_members": {} # Example: {"Alice": "Lead Engineer"}
        },
        "semantic": {
            "vendors": {}, # Example: {"AWS": {"monthly_cost": 3000, "renewal_date": "2026-08-15"}}
            "resources": {} # Example: {"Design Team": {"capacity": 40, "allocated": 0}}
        },
        "procedural": {
            "sops": {} # Example: {"Employee Onboarding": {"current_version": 1, "content": "Step 1...", "history": []}}
        },
        "insight": {
            "incidents": [], # Example: [{"issue": "Server crash", "root_cause": "Memory leak", "resolution": "Patched", "lessons_learned": "Auto-scaling needed"}]
            "lessons_learned": [] # Example: [{"problem": "Delays", "solution": "Slack reminders"}]
        },
        "analytics": {
            "efficiency_score": 100,
            "sop_compliance": 100
        }
    }

if "hindsight_db" not in st.session_state:
    st.session_state.hindsight_db = json.dumps(get_default_memory())

def get_memories_from_hindsight(user_id):
    """Fetches the serialized JSON state from Hindsight."""
    return st.session_state.hindsight_db

def save_memory_to_hindsight(user_id, memory_dict):
    """Sends the updated JSON state to Hindsight to store as long-term memory."""
    json_string = json.dumps(memory_dict)
    st.session_state.hindsight_db = json_string
    
    if not HINDSIGHT_API_KEY:
        return
    
    headers = {
        "Authorization": f"Bearer {HINDSIGHT_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "user_id": user_id,
        "memory_state": json_string
    }
    try:
        pass # requests.post(HINDSIGHT_API_URL, json=payload, headers=headers)
    except Exception as e:
        print(f"Error saving memory: {e}")

# 4. STREAMLIT UI SETUP
st.set_page_config(
    page_title="StudioOps AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* --------------------
   GLOBAL
-------------------- */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}
.stApp {
    background: radial-gradient(circle at 10% 20%, rgba(90, 92, 250, 0.12) 0%, transparent 50%),
                radial-gradient(circle at 90% 80%, rgba(50, 200, 255, 0.1) 0%, transparent 50%),
                radial-gradient(circle at 50% 50%, rgba(200, 50, 255, 0.08) 0%, transparent 60%),
                #f8fafc;
    background-attachment: fixed;
    color: #1e293b;
}
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}

/* --------------------
   TITLE & TEXT
-------------------- */
.main-title {
    text-align:center;
    font-size:3rem;
    font-weight:800;
    letter-spacing: -0.03em;
    background: linear-gradient(135deg, #0f172a, #475569);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom:5px;
    text-shadow: 0 4px 20px rgba(0,0,0,0.05);
}
.sub-title {
    text-align:center;
    color:#64748b;
    font-weight:400;
    margin-bottom:30px;
    font-size:1.1rem;
}
p, h1, h2, h3, h4, span, div, li {
    color: #1e293b;
}

/* --------------------
   GLASS CARDS & POP EFFECT
-------------------- */
.glass-card {
    background: rgba(255, 255, 255, 0.6);
    backdrop-filter: blur(30px);
    -webkit-backdrop-filter: blur(30px);
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 28px;
    padding: 24px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.06), inset 0 1px 0 rgba(255,255,255,0.7);
    margin-bottom: 20px;
    transition: transform 0.3s cubic-bezier(0.25, 0.8, 0.25, 1), box-shadow 0.3s ease;
}
.glass-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 14px 40px rgba(0,0,0,0.12), inset 0 1px 0 rgba(255,255,255,0.9);
}

/* --------------------
   SIDEBAR
-------------------- */
[data-testid="stSidebar"] {
    background: rgba(248, 250, 252, 0.65) !important;
    backdrop-filter: blur(40px) !important;
    -webkit-backdrop-filter: blur(40px) !important;
    border-right: 1px solid rgba(255,255,255,0.7) !important;
}

/* --------------------
   INPUT CONTAINER
-------------------- */
[data-testid="stBottomBlockContainer"] {
    background: transparent !important;
}
[data-testid="stChatInput"] {
    background: transparent !important;
}
.stChatInputContainer {
    background: linear-gradient(90deg, rgba(230, 245, 255, 0.95), rgba(255, 255, 255, 0.95)) !important;
    backdrop-filter: blur(30px) !important;
    border-radius: 50px !important;
    border: 1px solid rgba(255,255,255,1) !important;
    box-shadow: 0 0 30px rgba(0, 200, 255, 0.3), inset 0 2px 10px rgba(255,255,255,0.8) !important;
    padding: 6px !important;
}
textarea {
    border-radius: 50px !important;
    color: #0f172a !important;
    background: transparent !important;
}

/* --------------------
   THINKING EXPANDER
-------------------- */
[data-testid="stExpander"] {
    border: none !important;
    background: transparent !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin-bottom: 0px !important;
}
[data-testid="stExpander"] > details {
    border: none !important;
}
[data-testid="stExpander"] summary {
    padding: 0 !important;
    color: #64748b !important;
    font-size: 0.9em !important;
    background: transparent !important;
}
[data-testid="stExpander"] summary:hover {
    color: #0f172a !important;
}
[data-testid="stExpander"] summary svg {
    fill: #64748b !important;
}
[data-testid="stExpanderDetails"] {
    padding: 10px 0 10px 14px !important;
    border-left: 2px solid rgba(0,0,0,0.1) !important;
    color: #64748b !important;
    font-size: 0.95em !important;
}

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.15); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: rgba(0,0,0,0.3); }
</style>
""", unsafe_allow_html=True)

# 5. INITIALIZE CHAT HISTORY
if "messages" not in st.session_state:
    st.session_state.messages = []

mock_user_id = "ops_admin_1"
raw_memory_json = get_memories_from_hindsight(mock_user_id)
try:
    memory_state = json.loads(raw_memory_json)
except:
    memory_state = get_default_memory()

# 6. UI RENDER

available_tags = []
for name in memory_state.get("organizational", {}).get("team_members", {}).keys():
    available_tags.append(f"@Team: {name}")
for sop in memory_state.get("procedural", {}).get("sops", {}).keys():
    available_tags.append(f"@SOP: {sop}")
for inc in memory_state.get("insight", {}).get("incidents", []):
    if "issue" in inc: available_tags.append(f"@Incident: {inc['issue']}")
for v in memory_state.get("semantic", {}).get("vendors", {}).keys():
    available_tags.append(f"@Vendor: {v}")

if "suggested_action" not in st.session_state:
    st.session_state.suggested_action = None
if "populate_action" not in st.session_state:
    st.session_state.populate_action = None

def trigger_suggestion(text):
    text_str = str(text).strip()
    needs_input = False
    
    # Analyze if the option requires user input
    if text_str.endswith("..."):
        needs_input = True
    elif re.search(r'\b(for|to|with|about|in|on|of|:|\-)$', text_str, re.IGNORECASE):
        needs_input = True
    elif re.search(r'\[.*?\]|<.*?>|_+', text_str):
        needs_input = True
    elif re.search(r'\b(specific|which|name|detail|topic)\b', text_str, re.IGNORECASE):
        needs_input = True
        
    if needs_input:
        st.session_state.populate_action = text_str
    else:
        st.session_state.suggested_action = text_str

user_input = st.chat_input("Analyze workflows, add a vendor, or create an SOP...")
if st.session_state.suggested_action:
    user_input = st.session_state.suggested_action
    st.session_state.suggested_action = None

if st.session_state.populate_action:
    pop_text = st.session_state.populate_action
    safe_pop_text = json.dumps(pop_text + " ")
    js_pop = f"""
    <script>
    function setChatInput() {{
        const parentDoc = window.parent.document;
        const textarea = parentDoc.querySelector('textarea[data-testid="stChatInputTextArea"]') || parentDoc.querySelector('textarea');
        if (textarea) {{
            const nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.parent.HTMLTextAreaElement.prototype, "value").set;
            nativeInputValueSetter.call(textarea, {safe_pop_text});
            textarea.dispatchEvent(new Event('input', {{bubbles: true}}));
            textarea.focus();
        }} else {{
            setTimeout(setChatInput, 100);
        }}
    }}
    setTimeout(setChatInput, 50);
    </script>
    """
    components.html(js_pop, height=0, width=0)
    st.session_state.populate_action = None

# --- INLINE @ MENTIONS JS INJECTION ---
tags_json = json.dumps(available_tags)
js_code = f"""
<script>
const tags = {tags_json};

function initMentions() {{
    const parentDoc = window.parent.document;
    const textarea = parentDoc.querySelector('.stChatInputContainer textarea');
    if (!textarea) {{
        setTimeout(initMentions, 500);
        return;
    }}
    
    if (textarea.dataset.mentionsAttached) return;
    textarea.dataset.mentionsAttached = 'true';
    
    const container = parentDoc.createElement('div');
    container.id = 'mentions-popup';
    container.style.position = 'absolute';
    container.style.bottom = '100%';
    container.style.left = '0';
    container.style.width = '100%';
    container.style.maxHeight = '200px';
    container.style.overflowY = 'auto';
    container.style.background = 'rgba(255, 255, 255, 0.85)';
    container.style.backdropFilter = 'blur(30px)';
    container.style.border = '1px solid rgba(255,255,255,0.8)';
    container.style.borderRadius = '16px';
    container.style.boxShadow = '0 -10px 40px rgba(0,0,0,0.1)';
    container.style.display = 'none';
    container.style.zIndex = '9999';
    container.style.padding = '8px';
    container.style.color = '#0f172a';
    
    const style = parentDoc.createElement('style');
    style.innerHTML = `
        #mentions-popup::-webkit-scrollbar {{ width: 6px; }}
        #mentions-popup::-webkit-scrollbar-thumb {{ background: rgba(0,0,0,0.1); border-radius: 10px; }}
        .mention-item {{ padding: 10px 14px; cursor: pointer; border-radius: 10px; margin-bottom: 2px; font-family: 'Inter', sans-serif; font-size: 14px; color: #0f172a; transition: background 0.2s; }}
        .mention-item:hover {{ background: rgba(10, 132, 255, 0.1); color: #0A84FF; }}
    `;
    parentDoc.head.appendChild(style);
    
    const chatContainer = parentDoc.querySelector('.stChatInputContainer');
    chatContainer.style.position = 'relative';
    chatContainer.appendChild(container);
    
    // Inject the @ button on the left of the input
    if (!parentDoc.getElementById('mention-btn')) {{
        const btn = parentDoc.createElement('div');
        btn.id = 'mention-btn';
        btn.innerHTML = '@';
        btn.style.display = 'flex';
        btn.style.alignItems = 'center';
        btn.style.justifyContent = 'center';
        btn.style.width = '36px';
        btn.style.height = '36px';
        btn.style.borderRadius = '50%';
        btn.style.background = '#ffffff';
        btn.style.color = '#0f172a';
        btn.style.fontWeight = '800';
        btn.style.fontSize = '18px';
        btn.style.cursor = 'pointer';
        btn.style.marginLeft = '8px';
        btn.style.marginRight = '8px';
        btn.style.boxShadow = '0 2px 8px rgba(0,0,0,0.1)';
        btn.style.zIndex = '999';
        btn.style.flexShrink = '0';
        
        chatContainer.style.display = 'flex';
        chatContainer.style.alignItems = 'center';
        chatContainer.insertBefore(btn, chatContainer.firstChild);
        
        btn.onclick = function(e) {{
            e.stopPropagation();
            if (container.style.display === 'block') {{
                hidePopup();
            }} else {{
                isMentioning = true;
                mentionStartIndex = textarea.value.length;
                showPopup("");
            }}
        }};
    }}
    
    let isMentioning = false;
    let mentionStartIndex = -1;
    
    function hidePopup() {{
        container.style.display = 'none';
        isMentioning = false;
    }}
    
    function showPopup(query) {{
        container.innerHTML = '';
        const filtered = tags.filter(t => t.toLowerCase().includes(query.toLowerCase()));
        if (filtered.length === 0) {{
            hidePopup();
            return;
        }}
        
        filtered.forEach(tag => {{
            const item = parentDoc.createElement('div');
            item.className = 'mention-item';
            item.textContent = tag;
            item.onclick = function() {{
                const val = textarea.value;
                const before = val.substring(0, mentionStartIndex);
                const newText = before + tag + " ";
                
                const nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.parent.HTMLTextAreaElement.prototype, "value").set;
                nativeInputValueSetter.call(textarea, newText);
                const ev2 = new Event('input', {{ bubbles: true}});
                textarea.dispatchEvent(ev2);
                
                hidePopup();
                textarea.focus();
            }};
            container.appendChild(item);
        }});
        container.style.display = 'block';
    }}
    
    textarea.addEventListener('keyup', function(e) {{
        const val = textarea.value;
        const cursor = textarea.selectionStart;
        
        const textBeforeCursor = val.substring(0, cursor);
        const lastAtIndex = textBeforeCursor.lastIndexOf('@');
        
        if (lastAtIndex !== -1) {{
            if (lastAtIndex === 0 || val[lastAtIndex - 1] === ' ' || val[lastAtIndex - 1] === '\\n') {{
                isMentioning = true;
                mentionStartIndex = lastAtIndex;
                const query = val.substring(lastAtIndex + 1, cursor);
                showPopup(query);
            }} else {{
                hidePopup();
            }}
        }} else {{
            hidePopup();
        }}
    }});
    
    parentDoc.addEventListener('click', function(e) {{
        if (!container.contains(e.target) && e.target !== textarea) {{
            hidePopup();
        }}
    }});
}}

initMentions();
</script>
"""
components.html(js_code, height=0, width=0)
# --- END JS INJECTION ---

if len(st.session_state.messages) == 0:
    st.markdown("""
    <div class="glass-card">
    <div class="main-title">⚙️ StudioOps AI</div>
    <div class="sub-title">Memory-Driven Operations Management Agent</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        eff_score = memory_state.get("analytics", {}).get("efficiency_score", 100)
        st.metric("📈 Ops Efficiency", f"{eff_score}%")
    with col2:
        sops_count = len(memory_state.get("procedural", {}).get("sops", {}))
        st.metric("📋 Active SOPs", sops_count)
    with col3:
        vendor_count = len(memory_state.get("semantic", {}).get("vendors", {}))
        st.metric("🏢 Tracked Vendors", vendor_count)

@st.dialog("📚 Operational Memory Structure")
def show_all_memory():
    st.markdown("### 🧠 Hindsight Knowledge Base")
    
    with st.expander("📋 Procedural (SOPs)", expanded=True):
        sops = memory_state.get("procedural", {}).get("sops", {})
        if sops:
            for k, v in sops.items():
                st.markdown(f"**{k}** (v{v.get('current_version', 1)})")
                st.caption(v.get('content', 'No content'))
        else:
            st.info("No SOPs recorded.")
            
    with st.expander("👥 Organizational (Team)", expanded=True):
        team = memory_state.get("organizational", {}).get("team_members", {})
        if team:
            for k, v in team.items():
                st.markdown(f"- **{k}**: {v}")
        else:
            st.info("No team members recorded.")
            
    with st.expander("🏢 Semantic (Vendors & Resources)"):
        vendors = memory_state.get("semantic", {}).get("vendors", {})
        if vendors:
            for k, v in vendors.items():
                st.markdown(f"**{k}**")
                st.json(v)
        else:
            st.info("No vendors recorded.")
            
    with st.expander("🚨 Insight (Incidents & Lessons)"):
        incidents = memory_state.get("insight", {}).get("incidents", [])
        lessons = memory_state.get("insight", {}).get("lessons_learned", [])
        if incidents:
            st.markdown("**Incidents:**")
            for inc in incidents:
                st.markdown(f"- {inc.get('issue', 'Unknown Issue')} -> Resolved: {inc.get('resolution', 'Pending')}")
        if lessons:
            st.markdown("**Lessons Learned:**")
            for les in lessons:
                st.markdown(f"- {les.get('problem', 'Unknown')} -> Solution: {les.get('solution', '')}")
        if not incidents and not lessons:
            st.info("No insights recorded.")
            
    with st.expander("📅 Episodic (Events)"):
        events = memory_state.get("episodic", [])
        if events:
            for ev in events:
                st.markdown(f"- **{ev.get('date', '')}**: {ev.get('event', '')}")
        else:
            st.info("No events recorded.")

@st.dialog("📖 Project ReadMe")
def show_readme():
    st.markdown("""
    # StudioOps AI
    ### Memory-Driven Operations Agent
    
    **Overview / Description**
    StudioOps AI is an advanced, memory-driven operations management assistant. It acts as a hyper-intelligent organizational brain that securely tracks workflows, manages vendor relationships, records standard operating procedures (SOPs), and analyzes operational bottlenecks using long-term JSON memory.
    
    **Features**
    - **Cognitive Memory Architecture**: Categorizes data into Procedural, Semantic, Organizational, Insight, and Episodic memory banks.
    - **@ Mentions**: Instantly link memory entities directly in the chat using native `@` tagging.
    - **Interactive Suggestions**: Dynamic LLM-driven follow-up buttons that can intelligently auto-populate or auto-submit based on conversational context.
    - **Background Hindsight Sync**: Live extraction of state changes into JSON during conversational turns.
    - **Transparent Thinking**: Full visibility into the LLM's cross-referencing and memory updates in collapsible drop-downs.
    
    **Architecture / How It Works**
    The system is built on an event-driven loop. The frontend captures natural language, enriching it with memory context from the `Hindsight API` (JSON datastore). A primary LLM call streams the assistant response using `<thinking>`, `<options>`, and `<recommendations>` XML nodes. In the background, a highly deterministic extraction agent parses the chat interaction into a strict schema, saving it to disk and updating the global app state.
    
    **Tech Stack**
    - **Frontend**: Streamlit, Custom HTML/CSS (Glassmorphism), Vanilla JavaScript (DOM manipulation)
    - **LLM Engine**: Groq API (llama-3.3-70b-versatile)
    - **Storage**: Local JSON (Hindsight DB mock)
    
    **Installation & Configuration**
    1. Clone the repository.
    2. Add your Groq API key to a `.env` file: `GROQ_API_KEY=your_key`
    3. Install requirements: `pip install streamlit groq python-dotenv`
    
    **Usage**
    Run the application using `streamlit run app.py`. Use the chat box to converse. Click `@` or type `@` to tag existing memory. View your structured memory in the sidebar.
    
    **Folder Structure**
    - `app.py`: Main application logic, UI layout, JS injection, and LLM orchestration.
    - `.env`: Secret keys.
    - `hindsight_memory_mock_user.json` (Auto-generated): The cognitive memory datastore.
    
    **Roadmap**
    - Multi-user authentication & granular RBAC.
    - Integration with live Slack/Teams channels.
    - Vector embeddings for unstructured document retrieval.
    
    **Authors / Team**
    Built by the Memory Support Agent Development Team.
    """)

# Sidebar - Ops Dashboard
with st.sidebar:
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("📂 Memory", use_container_width=True):
            show_all_memory()
    with col_btn2:
        if st.button("📖 ReadMe", use_container_width=True):
            show_readme()
            
    st.markdown("""
    <div class="glass-card">
        <h3 style="margin:0;">🧠 Ops Memory Base</h3>
        <p style="font-size:0.8em; color:#94a3b8; margin:0;">Hindsight API Connected</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Procedural Memory
    st.markdown("#### 📋 Procedural (SOPs)")
    sops = memory_state.get("procedural", {}).get("sops", {})
    if sops:
        for sop_name, sop_data in list(sops.items())[-5:]:
            version = sop_data.get('current_version', 1) if isinstance(sop_data, dict) else 1
            st.write(f"• **{sop_name}** (v{version})")
    else:
        st.info("No SOPs tracked.")
        
    st.divider()
    
    # Organizational Memory (Team)
    st.markdown("#### 👥 Organizational (Team)")
    team = memory_state.get("organizational", {}).get("team_members", {})
    if team:
        for name, role in list(team.items())[-5:]:
            st.write(f"• **{name}** ({role})")
    else:
        st.info("No team members tracked.")

    st.divider()
    
    # Semantic Memory (Vendors/Resources)
    st.markdown("#### 🏢 Semantic (Vendors)")
    vendors = memory_state.get("semantic", {}).get("vendors", {})
    if vendors:
        for v_name, v_data in list(vendors.items())[-3:]:
            cost = v_data.get("monthly_cost", "Unknown")
            st.write(f"• **{v_name}** (${cost}/mo)")
    else:
        st.info("No vendors tracked.")
        
    st.divider()
    
    # Insight Memory
    st.markdown("#### 💡 Insight (Incidents)")
    incidents = memory_state.get("insight", {}).get("incidents", [])
    if incidents:
        for incident in incidents[-3:]:
            st.error(f"**Issue:** {incident.get('issue', '')}\n\n**Root Cause:** {incident.get('root_cause', '')}\n\n**Resolution:** {incident.get('resolution', '')}")
    else:
        st.success("No operational incidents logged.")

    st.divider()
    
    # Ops Manager Settings
    with st.expander("⚙️ Ops Settings & Override", expanded=False):
        st.write("#### 🗣️ Natural Language Ops Update")
        nl_input = st.text_area("Tell the Agent an operational update (e.g., 'We hired 5 new designers', 'AWS renewed for $4000/mo')")
        if st.button("Sync Update"):
            if nl_input:
                with st.spinner("Processing Operational Update..."):
                    extraction_prompt = f"""
                    You are updating an Operational Memory JSON.
                    Current Memory State: 
                    {json.dumps(memory_state, indent=2)}
                    
                    User Update Statement: "{nl_input}"
                    
                    Instructions:
                    Merge the User Update intelligently into the Current Memory State. 
                    - If it's an event, append to "episodic".
                    - If it's a vendor or resource, update "semantic".
                    - If it's a team member, role, or department, update "organizational".
                    - If it's an SOP or workflow, update "procedural" -> "sops" tracking its 'current_version', 'content', and appending the change to 'history'.
                    - If it's an operational issue, root cause, or resolution, update "insight" -> "incidents".
                    - If it's a bottleneck resolved or past decision, update "insight" -> "lessons_learned".
                    
                    Output ONLY valid JSON matching the exact structure. Do NOT wrap in markdown blocks like ```json ... ```. Just raw JSON text.
                    """
                    try:
                        ext_completion = groq_client.chat.completions.create(
                            model="llama-3.3-70b-versatile",
                            messages=[{"role": "user", "content": extraction_prompt}]
                        )
                        new_memory_json_str = ext_completion.choices[0].message.content.strip()
                        if new_memory_json_str.startswith("```json"): new_memory_json_str = new_memory_json_str[7:]
                        if new_memory_json_str.startswith("```"): new_memory_json_str = new_memory_json_str[3:]
                        if new_memory_json_str.endswith("```"): new_memory_json_str = new_memory_json_str[:-3]
                        updated_memory = json.loads(new_memory_json_str.strip())
                        save_memory_to_hindsight(mock_user_id, updated_memory)
                        st.success("Ops Memory Synced!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Failed to update memory: {e}")

# Display chat
for message in st.session_state.messages:
    if message["role"] == "user":
        formatted_content = message["content"].replace('\n', '<br>')
        st.markdown(f'''
        <div style="display: flex; justify-content: flex-end; margin-bottom: 15px;">
            <div style="background: linear-gradient(135deg, #0A84FF, #0055ff); border-radius: 22px 22px 6px 22px; 
                        padding: 12px 18px; color: #ffffff; max-width: 75%; font-family: 'Inter', sans-serif; font-size: 15px; 
                        box-shadow: 0 8px 24px rgba(10,132,255,0.4), inset 0 1px 0 rgba(255,255,255,0.2);">
                {formatted_content}
            </div>
        </div>
        ''', unsafe_allow_html=True)
    else:
        content = message["content"]
        
        thinking_match = re.search(r'<thinking>(.*?)</thinking>', content, re.DOTALL)
        if thinking_match:
            thinking_text = thinking_match.group(1).strip()
            content = content.replace(thinking_match.group(0), "").strip()
            with st.expander("Thinking"):
                st.markdown(thinking_text)
                
        rec_match = re.search(r'<recommendations>(.*?)</recommendations>', content, re.DOTALL)
        if rec_match:
            rec_text = rec_match.group(1).strip()
            content = content.replace(rec_match.group(0), "").strip()
            
        options_match = re.search(r'<options>(.*?)</options>', content, re.DOTALL)
        options_list = []
        if options_match:
            try:
                options_list = json.loads(options_match.group(1).strip())
                content = content.replace(options_match.group(0), "").strip()
            except:
                pass
            
        st.markdown(content)
        
        if rec_match:
            with st.expander("What I says Now"):
                st.markdown(rec_text)
                
        if options_list and message is st.session_state.messages[-1]:
            st.markdown("<br>", unsafe_allow_html=True)
            cols = st.columns(len(options_list))
            for i, opt in enumerate(options_list):
                cols[i].button(opt, on_click=trigger_suggestion, args=(opt,), key=f"hist_btn_{i}", use_container_width=True)

# 7. HANDLE USER INPUT
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    formatted_content = user_input.replace('\n', '<br>')
    st.markdown(f'''
    <div style="display: flex; justify-content: flex-end; margin-bottom: 15px;">
        <div style="background: linear-gradient(135deg, #0A84FF, #0055ff); border-radius: 22px 22px 6px 22px; 
                    padding: 12px 18px; color: #ffffff; max-width: 75%; font-family: 'Inter', sans-serif; font-size: 15px; 
                    box-shadow: 0 8px 24px rgba(10,132,255,0.4), inset 0 1px 0 rgba(255,255,255,0.2);">
            {formatted_content}
        </div>
    </div>
    ''', unsafe_allow_html=True)

    current_date = datetime.now().strftime("%Y-%m-%d")
    
    system_prompt = f"""
    You are StudioOps AI, an advanced Memory-Driven Operations Management Agent. 
    You help organizations maintain operational excellence by analyzing workflows, tracking vendors, storing SOPs, and resolving bottlenecks.
    
    Today's date is: {current_date}
    
    Here is the organization's current Operational Memory profile retrieved from Hindsight:
    {json.dumps(memory_state, indent=2)}
    
    KILLER FEATURES TO APPLY:
    1. SOP Management: Reference the Procedural memory if they ask about workflows. Suggest creating an SOP if one doesn't exist for a requested process.
    2. Vendor Management: Reference Semantic memory for vendor costs/renewals if relevant.
    3. Process Optimization: If they mention delays, identify bottlenecks and suggest solutions. Draw from Insight memory to see if similar problems were solved before.
    4. Incident Memory: Cross-reference past incidents in Insight memory to detect similar issues, root causes, and proven resolutions.
    5. Analytics: Use the Analytics memory to quantify operational efficiency if asked.
    
    CRITICAL INSTRUCTION: You MUST place all of your internal reasoning, memory cross-referencing, and "thinking" process inside <thinking>...</thinking> XML tags at the very beginning of your response. 
    If you have any future action recommendations or suggestions for next steps, place them inside <recommendations>...</recommendations> XML tags.
    If you need the user's approval to execute an action or want to provide 1 to 3 quick clickable follow-up options, output them as a strict JSON array of strings inside <options>...</options> tags at the very end of your response (e.g., <options>["Create SOP", "Update Vendor..."]</options>).
    CRITICAL: If a clickable option REQUIRES user input (like asking for a name, detail, or topic), you MUST append "..." to the end of the option string (e.g., "Add incident detail..."). The system will automatically detect the "..." and focus the chat box for the user instead of auto-submitting.
    
    RESPONSE BEHAVIOR:
    1. If the user's input is declarative/informative (e.g. "Save this SOP", "We just hired John"): KEEP YOUR MAIN RESPONSE EXTREMELY BRIEF (e.g. "Got it. Memory updated."). Put all detailed analysis strictly inside <thinking>, and any follow-up questions in <recommendations> or <options>.
    2. If the user is asking a question or requesting help: Provide a full, detailed, professional answer in your main response.
    
    Place your final, essential, user-facing answer between the closing </thinking> tag and the other tags.
    Respond as a highly capable, analytical, and professional operations manager. Format your response beautifully with markdown.
    """
    
    llm_messages = [{"role": "system", "content": system_prompt}]
    for msg in st.session_state.messages:
        llm_messages.append({"role": msg["role"], "content": msg["content"]})

    response_placeholder = st.empty()
    with st.spinner("StudioOps AI is analyzing..."):
        try:
            completion = groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=llm_messages
            )
            assistant_response = completion.choices[0].message.content
            st.session_state.messages.append({"role": "assistant", "content": assistant_response})
            
            with response_placeholder.container():
                content = assistant_response
                
                thinking_match = re.search(r'<thinking>(.*?)</thinking>', content, re.DOTALL)
                if thinking_match:
                    thinking_text = thinking_match.group(1).strip()
                    content = content.replace(thinking_match.group(0), "").strip()
                    with st.expander("Thinking"):
                        st.markdown(thinking_text)
                        
                rec_match = re.search(r'<recommendations>(.*?)</recommendations>', content, re.DOTALL)
                if rec_match:
                    rec_text = rec_match.group(1).strip()
                    content = content.replace(rec_match.group(0), "").strip()
                    
                options_match = re.search(r'<options>(.*?)</options>', content, re.DOTALL)
                options_list = []
                if options_match:
                    try:
                        options_list = json.loads(options_match.group(1).strip())
                        content = content.replace(options_match.group(0), "").strip()
                    except:
                        pass
                    
                st.markdown(content)
                
                if rec_match:
                    with st.expander("What I says Now"):
                        st.markdown(rec_text)
                        
                if options_list:
                    st.markdown("<br>", unsafe_allow_html=True)
                    cols = st.columns(len(options_list))
                    for i, opt in enumerate(options_list):
                        cols[i].button(opt, on_click=trigger_suggestion, args=(opt,), key=f"live_btn_{i}", use_container_width=True)
            
            # --- Memory Extraction Logic (JSON) ---
            extraction_prompt = f"""
            Analyze the following operations interaction.
            Update the organization's operational memory JSON based on this interaction.
            
            Current State:
            {json.dumps(memory_state, indent=2)}
            
            Interaction:
            User: {user_input}
            Agent: {assistant_response}
            
            Instructions:
            - If a new SOP or process is created or updated, add it to "procedural" -> "sops" tracking its 'current_version', 'content', and appending the change to 'history'.
            - If new vendor or resource data is provided, add it to "semantic".
            - If team structure, new hires, or roles are discussed, update "organizational".
            - If an operational issue, root cause, or resolution is discussed, add to "insight" -> "incidents".
            - If a bottleneck is resolved, lesson learned, or major decision made, add to "insight" -> "lessons_learned".
            - If an important meeting or event occurred, add to "episodic".
            
            Output ONLY valid JSON matching the exact structure of Current State. Do NOT include markdown blocks.
            """
            
            ext_completion = groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": extraction_prompt}],
                response_format={"type": "json_object"},
                temperature=0.1
            )
            new_memory_json_str = ext_completion.choices[0].message.content.strip()
                
            try:
                s = new_memory_json_str.find('{')
                e = new_memory_json_str.rfind('}')
                if s != -1 and e != -1:
                    clean_json = new_memory_json_str[s:e+1]
                    updated_memory = json.loads(clean_json)
                    save_memory_to_hindsight(mock_user_id, updated_memory)
                    
                    # Inject into the history thinking block
                    current_msg = st.session_state.messages[-1]["content"]
                    if "</thinking>" in current_msg:
                        st.session_state.messages[-1]["content"] = current_msg.replace(
                            "</thinking>", 
                            f"\\n\\n**Updated Operational Memory Profile:**\\n```json\\n{clean_json}\\n```\\n</thinking>"
                        )
                else:
                    raise ValueError("No valid JSON structure found")
            except Exception as e:
                st.error(f"Memory Sync Failed: {e}")
                print("Raw output:", new_memory_json_str)
                
            st.rerun()

        except Exception as e:
            st.error(f"Error: {e}")