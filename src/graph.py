from langgraph.graph import StateGraph
from state import SupervisorState
from router import router
from agents.supervisor import supervisor_agent
from agents.researcher import researcher_agent
from agents.analyst import analyst_agent
from agents.writer import writer_agent

def build_graph():
    workflow = StateGraph(SupervisorState)
    workflow.add_node('supervisor', supervisor_agent)
    workflow.add_node('researcher', researcher_agent)
    workflow.add_node('analyst', analyst_agent)
    workflow.add_node('writer', writer_agent)
    workflow.set_entry_point('supervisor')
    for node in ['supervisor','researcher','analyst','writer']:
        workflow.add_conditional_edges(node, router)
    return workflow.compile()
