from langchain_core.messages import AIMessage, HumanMessage
from llm import llm

def researcher_agent(state):
    task = state.get('current_task','research topic')
    prompt = f"""Research the topic: {task}
Include key facts, trends, statistics, examples."""
    response = llm.invoke([HumanMessage(content=prompt)])
    return {'messages': [AIMessage(content='Research completed.')],
            'research_data': response.content,
            'next_agent': 'supervisor'}
