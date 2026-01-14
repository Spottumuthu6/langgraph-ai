from langchain_core.messages import AIMessage, HumanMessage
from llm import llm

def analyst_agent(state):
    prompt = f"""Analyze the following research:\n{state.get('research_data','')}
Provide insights, risks, and recommendations."""
    response = llm.invoke([HumanMessage(content=prompt)])
    return {'messages':[AIMessage(content='Analysis completed.')],
            'analysis': response.content,
            'next_agent': 'supervisor'}
