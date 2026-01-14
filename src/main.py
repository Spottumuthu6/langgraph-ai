from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from graph import build_graph

load_dotenv()
graph = build_graph()
result = graph.invoke(HumanMessage(content='What are the benefits and risks of AI in healthcare?'))
print(result.get('final_report','No report generated'))
