from langchain_core.messages import AIMessage, HumanMessage
from llm import llm
from datetime import datetime

def writer_agent(state):
    prompt = f"""Create an executive report using:\nResearch:\n{state.get('research_data','')}\nAnalysis:\n{state.get('analysis','')}"""
    response = llm.invoke([HumanMessage(content=prompt)])
    final_report = f"""FINAL REPORT\n{'='*50}\nTopic: {state.get('current_task','')}\nGenerated: {datetime.now()}\n\n{response.content}\n{'='*50}"""
    return {'messages':[AIMessage(content='Final report generated.')],
            'final_report': final_report,
            'task_complete': True,
            'next_agent': 'end'}
