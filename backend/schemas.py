from typing import Any
from pydantic import BaseModel, Field
class ChatRequest(BaseModel):
    question:str=Field(min_length=3,max_length=2000)
class Evidence(BaseModel):
    source:str
    content:str
    metadata:dict[str,Any]={}
class ChatResponse(BaseModel):
    answer:str
    route:str
    sql:str|None=None
    rows:list[dict[str,Any]]=[]
    evidence:list[Evidence]=[]
class DocumentResponse(BaseModel):
    document_id:int
    filename:str
    chunks:int
    status:str
