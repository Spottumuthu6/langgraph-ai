from langgraph.graph import END

def router(state):
    if state.get('task_complete'):
        return END
    return state.get('next_agent', 'supervisor')
