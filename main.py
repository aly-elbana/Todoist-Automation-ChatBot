from dotenv import load_dotenv
import os
from system_prompt import system_prompt_description
from tools import add_task, delete_task, complete_task, show_tasks, close_chat
# -------------------------------------------------------------------
# Timezone / DateTime related
# -------------------------------------------------------------------
try:
    from zoneinfo import ZoneInfo
    ZoneInfo("UTC")
except Exception:
    import tzdata
    tz_path = os.path.dirname(tzdata.__file__)
    os.environ["TZPATH"] = os.path.join(tz_path, "zoneinfo")

# -------------------------------------------------------------------
# LangChain ecosystem imports
# -------------------------------------------------------------------
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

# -------------------------------------------------------------------
# Environment setup
# -------------------------------------------------------------------
load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
is_running = True

if not gemini_api_key:
    raise ValueError("❌ Missing API keys! Please check .env file.")


# -------------------------------------------------------------------
# Tool definitions
# -------------------------------------------------------------------
tools = [add_task, show_tasks, close_chat, delete_task, complete_task]

# -------------------------------------------------------------------
# LLM initialization
# -------------------------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=gemini_api_key,
    temperature=0.3
)

# -------------------------------------------------------------------
# Prompt Engineering
# -------------------------------------------------------------------
system_prompt = system_prompt_description
    

prompt = ChatPromptTemplate([
    ("system", system_prompt),
    MessagesPlaceholder(variable_name="history"),
    ("user", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# -------------------------------------------------------------------
# Agent setup
# -------------------------------------------------------------------
agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools)

# -------------------------------------------------------------------
# Conversation loop
# -------------------------------------------------------------------
chat_history = []

print("🤖 Task Assistant is running. Type 'exit' to quit.\n")

while is_running:
    try:
        user_input = input("You: ").strip()

        res = agent_executor.invoke({"input": user_input, "history": chat_history})
        print(f"Assistant: {res['output']}")

        chat_history.append(HumanMessage(content=user_input))
        chat_history.append(AIMessage(content=res["output"]))
    except KeyboardInterrupt:
        print("\n👋 Session interrupted by user.")
        break
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")