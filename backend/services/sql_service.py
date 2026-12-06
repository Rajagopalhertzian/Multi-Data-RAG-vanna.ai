import sqlglot
from sqlglot import exp
from sqlalchemy import inspect, text
from sqlalchemy.orm import Session
from backend.services.llm import GroqLLM

class SQLService:
    def __init__(self): self.llm=GroqLLM()
    @staticmethod
    def schema_description(db:Session)->str:
        inspector=inspect(db.get_bind())
        return "\\n".join(f"{t}: "+", ".join(c["name"] for c in inspector.get_columns(t))
                           for t in inspector.get_table_names())
    @staticmethod
    def validate_sql(sql:str)->str:
        statements=sqlglot.parse(sql,read="sqlite")
        if len(statements)!=1 or statements[0] is None:
            raise ValueError("Exactly one SQL statement is required.")
        tree=statements[0]
        if not isinstance(tree,(exp.Select,exp.Union)):
            raise ValueError("Only read-only SELECT queries are allowed.")
        forbidden=(exp.Insert,exp.Update,exp.Delete,exp.Drop,exp.Create,exp.Alter,exp.Command)
        if any(tree.find(kind) for kind in forbidden):
            raise ValueError("Mutating SQL operations are forbidden.")
        return tree.sql(dialect="sqlite")
    def generate_sql(self,question:str,schema:str)->str:
        raw=self.llm.complete(
            "Generate one read-only SQL SELECT query for SQLite. Return SQL only. Use only schema items. "
            "Never modify data. Include a sensible LIMIT of at most 500.",
            f"Schema:\\n{schema}\\nQuestion: {question}")
        return self.validate_sql(raw.replace("```sql","").replace("```","").strip())
    def run(self,db:Session,question:str):
        sql=self.generate_sql(question,self.schema_description(db))
        result=db.execute(text(sql))
        return sql,[dict(r._mapping) for r in result.fetchmany(500)]
