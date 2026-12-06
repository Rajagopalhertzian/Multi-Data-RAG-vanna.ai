from sqlalchemy.orm import Session
from backend.services.llm import GroqLLM
from backend.services.sql_service import SQLService
from backend.services.rag_service import RAGService

class Orchestrator:
    def __init__(self):
        self.llm=GroqLLM(); self.sql=SQLService(); self.rag=RAGService()
    def answer(self,db:Session,question:str)->dict:
        route=self.llm.complete(
            "Classify as exactly sql, documents, or hybrid. hybrid means both sources are needed.",
            question).strip().lower()
        if route not in {"sql","documents","hybrid"}:route="hybrid"
        sql=None; rows=[]; docs=[]
        if route in {"sql","hybrid"}:
            try: sql,rows=self.sql.run(db,question)
            except Exception as exc:
                if route=="sql":
                    return {"answer":f"SQL could not be safely executed: {exc}","route":route,
                            "sql":None,"rows":[],"evidence":[]}
        if route in {"documents","hybrid"}:docs=self.rag.search(question)
        evidence=[{"source":d["metadata"].get("filename","document"),
                   "content":d["content"],"metadata":d["metadata"]} for d in docs]
        answer=self.llm.complete(
            "Answer only from evidence below. Never invent facts. State when evidence is insufficient. "
            "Distinguish computed SQL results from document statements.",
            f"Question: {question}\\nSQL: {sql}\\nRows: {rows}\\nDocument evidence: {evidence}",
            temperature=0.15)
        return {"answer":answer,"route":route,"sql":sql,"rows":rows,"evidence":evidence}
