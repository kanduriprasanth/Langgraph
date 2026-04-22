"""
Hello langgraph
"""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class MyState(TypedDict):
    """
    This class represents the state of graph
    """
    name:str
    friends:list[str]
    family:list[str]

#node1
def find_friends(state:MyState) -> MyState:
    """
    This function find friends
    """
    state['friends']=['irfan','Goli'] 
    return state

#node2
def find_family(state:MyState) -> MyState:
    """
    This function finds family
    """
    state['family']=["vyshu","Prasanna"]
    return state

graph= StateGraph(MyState)
graph.add_node("friends",find_friends) 
graph.add_node("family",find_family)
graph.add_edge(START,"friends")
graph.add_edge("friends","family")
graph.add_edge("family", END)

#complie the graph
complied_graph=graph.compile()

if __name__=="__main__":
    print(type(complied_graph))
    response=complied_graph.invoke({"name":"abc"})
    print(response)