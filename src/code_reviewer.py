from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableLambda, RunnablePassthrough
from src.config import get_fast_llm, get_reasoning_llm
from src.ingestion import get_retriever


def build_code_reviewer_chain():
    fast_llm = get_fast_llm()
    reasoning_llm = get_reasoning_llm()
    parser = StrOutputParser()

    # 1. Bug & Edge-Case Hunter Chain
    bug_prompt = ChatPromptTemplate.from_messages([
        ("system", "Find bugs, edge cases, and unsafe patterns in this code. Be concise (bullet points)."),
        ("human", "Code:\n```python\n{code}\n```"),
    ])
    # TODO 1: bug_prompt | fast_llm | parser ko pipe karo
    bug_chain = bug_prompt|fast_llm|parser 

    # 2. Time & Space Complexity Chain
    complexity_prompt = ChatPromptTemplate.from_messages([
        ("system", "Analyze Time and Space complexity (Big-O) and suggest 1 optimization if possible. Be concise."),
        ("human", "Code:\n```python\n{code}\n```"),
    ])
    # TODO 2: complexity_prompt | fast_llm | parser ko pipe karo
    complexity_chain = complexity_prompt|fast_llm|parser

    # 3. Repo Context Fetcher (ye helper function main likh de raha hoon)
    def fetch_related_code(inputs: dict) -> str:
        docs = get_retriever(k=2).invoke(inputs["code"])
        if not docs:
            return "No related local files found."
        return "\n\n".join(f"[{d.metadata.get('file_name', 'file')}]\n{d.page_content}" for d in docs)

    # TODO 3: RunnableParallel banao jisme 4 keys hon:
    # "bugs": bug_chain
    # "complexity": complexity_chain
    # "repo_context": RunnableLambda(fetch_related_code)
    # "code": lambda x: x["code"]
    parallel_analysis = RunnableParallel({"bugs":bug_chain,"complexity":complexity_chain,"repo_context":RunnableLambda(fetch_related_code),"code":lambda x:x["code"]})

    # 4. Final Synthesizer Chain
    merge_prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a senior code reviewer. Combine the parallel analysis below into a clean, structured Markdown review "
            "(Sections: 1. Bugs & Edge Cases, 2. Complexity & Optimization, 3. Codebase Alignment & Refactor)."
        )),
        ("human", (
            "Original Code:\n```python\n{code}\n```\n\n"
            "Bug Report:\n{bugs}\n\n"
            "Complexity Report:\n{complexity}\n\n"
            "Related Repo Context:\n{repo_context}"
        )),
    ])
    # TODO 4: parallel_analysis | merge_prompt | reasoning_llm | parser ko pipe karo
    full_reviewer_chain = parallel_analysis|merge_prompt|reasoning_llm|parser

    return full_reviewer_chain