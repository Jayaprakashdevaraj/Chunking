import asyncio
from typing import Any, Dict
from .agents.retrieval import RetrievalAgent
from .agents.analysis import AnalysisAgent
from .agents.summarizer import SummarizerAgent


async def run_pipeline(query: str, top_k: int = 5) -> Dict[str, Any]:
    retrieval = RetrievalAgent()
    r_res = await retrieval.run({"query": query, "top_k": top_k})

    analysis = AnalysisAgent()
    a_res = await analysis.run(r_res)

    summarizer = SummarizerAgent()
    s_res = await summarizer.run(a_res)

    return {"result": s_res, "retrieval": r_res, "analysis": a_res}


def run_pipeline_sync(query: str, top_k: int = 5) -> Dict[str, Any]:
    return asyncio.run(run_pipeline(query, top_k=top_k))
