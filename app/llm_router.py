from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from .analytics_tools import tools_list

def get_agent():
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    system_prompt = "You are a Restaurant Manager Assistant. Only use the provided tools."
    
   
    agent = create_agent(
        model=llm,
        tools=tools_list,
        system_prompt=system_prompt,
       
    )
    return agent