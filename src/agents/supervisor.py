from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import AIMessage
from llm import llm

def supervisor_agent(state):
    task = state['messages'][-1].content if state['messages'] else 'No task'
    prompt = ChatPromptTemplate.from_messages([
        ('system', """You manage agents: researcher, analyst, writer.
Decide who should act next or DONE. Respond with one word only."""),
        ('human', '{task}')
    ])
    decision = (prompt | llm).invoke({'task': task}).content.lower()
    if 'done' in decision:
        return {'next_agent': 'end'}
    return {'messages': [AIMessage(content=f'Supervisor assigned: {decision}')],
            'next_agent': decision,
            'current_task': task}
