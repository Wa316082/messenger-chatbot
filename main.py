from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from tools import get_price_details, get_product_details
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY") ,
     model="llama-3.1-8b-instant"
)

tools = [get_price_details, get_product_details]

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful customer service assistant for Rafflestag. 
    You help customers find product prices, customization options, and availability.
    Always be polite and professional. If you don't know something, say so honestly."""),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

agent = create_tool_calling_agent(llm=llm, tools=tools, prompt=prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)