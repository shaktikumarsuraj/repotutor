from typing import Annotated, TypedDict
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver

from src.config import get_reasoning_llm
from src.crag_chain import build_crag_chain
from src.code_reviewer import build_code_reviewer_chain

# Lazily initialized chains (built once on first use)
_crag_chain = None
_reviewer_chain = None


@tool
def search_and_answer(question: str) -> str:
    """Answer questions about the local codebase/documents, falling back to web search if needed."""
    global _crag_chain
    if _crag_chain is None:
        _crag_chain = build_crag_chain()
    return _crag_chain.invoke({"question": question})


@tool
def review_code(code: str) -> str:
    """Run a parallel code review (bugs, complexity, repo context) on a Python snippet."""
    global _reviewer_chain
    if _reviewer_chain is None:
        _reviewer_chain = build_code_reviewer_chain()
    return _reviewer_chain.invoke({"code": code})


class AgentState(TypedDict):
    # TODO 1: messages field define karo using Annotated[list, add_messages]
    messages: Annotated[list,add_messages]
    


def build_agent_graph():
    tools = [search_and_answer, review_code]
    llm = get_reasoning_llm().bind_tools(tools)

    def agent_node(state: AgentState):
        # TODO 2: llm.invoke(state["messages"]) call karke {"messages": [response]} return karo
        response=llm.invoke(state["messages"])
        return {'messages':[response]}

    # TODO 3: StateGraph(AgentState) banao, "agent" aur "tools" (ToolNode(tools)) nodes add karo,
    # START -> "agent", conditional edge ("agent" -> tools_condition), aur "tools" -> "agent" add karo
    graph_builder = StateGraph(AgentState)
    graph_builder.add_node('agent',agent_node)
    graph_builder.add_node('tools',ToolNode(tools=tools))
    graph_builder.add_edge(START,"agent")
    graph_builder.add_conditional_edges("agent",tools_condition)
    graph_builder.add_edge("tools","agent")

    # TODO 4: MemorySaver() pass karke graph_builder.compile(checkpointer=...) return karo
    memory = MemorySaver()
    return graph_builder.compile(checkpointer=memory)