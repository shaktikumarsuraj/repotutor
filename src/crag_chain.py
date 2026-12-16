from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from langchain_community.tools import DuckDuckGoSearchRun
from src.config import get_fast_llm, get_reasoning_llm
from src.ingestion import get_retriever


# 1. Pydantic Schema (ye main likh de raha hoon)
class ChunkGrade(BaseModel):
    binary_score: Literal["yes", "no"] = Field(
        description="Is the chunk relevant to answering the question? 'yes' or 'no'."
    )


def build_crag_chain():
    fast_llm = get_fast_llm()
    reasoning_llm = get_reasoning_llm()
    web_search = DuckDuckGoSearchRun()

    # Grader Prompt + Structured Output Chain
    grader_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a strict grader. Return 'yes' if the chunk helps answer the question, else 'no'."),
        ("human", "Question: {question}\n\nChunk:\n{chunk}"),
    ])
    # TODO 1: grader_prompt ko fast_llm.with_structured_output(ChunkGrade) ke saath pipe (|) karo
    grader_chain= grader_prompt | fast_llm.with_structured_output(ChunkGrade)
    

    # Answer Generation Chain
    answer_prompt = ChatPromptTemplate.from_messages([
        ("system", "Answer the question concisely using ONLY the context below.\n\nContext:\n{context}"),
        ("human", "{question}"),
    ])
    # TODO 2: answer_prompt | reasoning_llm | StrOutputParser() ko pipe (|) karo
    
    answer_chain = answer_prompt| reasoning_llm | StrOutputParser()

    # Step A: Retrieve & Grade
    def retrieve_and_grade(inputs: dict) -> dict:
        question = inputs["question"]
        docs = get_retriever(k=3).invoke(question)

        relevant_docs = []
        for doc in docs:
            # TODO 3: grader_chain.invoke({"question": question, "chunk": doc.page_content}) call karo
            # Agar result.binary_score == "yes" ho, toh doc.page_content ko relevant_docs mein append karo
            result= grader_chain.invoke({'question':question, 'chunk': doc.page_content})
            if result.binary_score=='yes':
                relevant_docs.append(doc.page_content)

            

        return {
            "question": question,
            "relevant_docs": relevant_docs,
            "needs_web": len(relevant_docs) == 0,
        }

    # Branch Functions (ye main likh de raha hoon)
    def use_local(state: dict) -> dict:
        return {
            "question": state["question"],
            "context": "\n\n---\n\n".join(state["relevant_docs"]),
            "source": "Local PDF/Code",
        }

    def use_web(state: dict) -> dict:
        web_text = web_search.invoke(state["question"])
        return {
            "question": state["question"],
            "context": web_text,
            "source": "DuckDuckGo Web Search",
        }

    # TODO 4: RunnableBranch banao:
    # Condition: lambda x: x["needs_web"] -> RunnableLambda(use_web)
    # Default: RunnableLambda(use_local)
    
    router = RunnableBranch((lambda x:x["needs_web"], RunnableLambda(use_web)), RunnableLambda(use_local))

    def generate(state: dict) -> dict:
        ans = answer_chain.invoke({"context": state["context"], "question": state["question"]})
        return {"answer": ans, "source": state["source"]}

    return RunnableLambda(retrieve_and_grade) | router | RunnableLambda(generate)