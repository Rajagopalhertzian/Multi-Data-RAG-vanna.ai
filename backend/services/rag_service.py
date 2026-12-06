import chromadb
from sentence_transformers import SentenceTransformer
from backend.core.config import settings

class RAGService:
    def __init__(self):
        self.client=chromadb.PersistentClient(path=settings.chroma_path)
        self.collection=self.client.get_or_create_collection("insightflow")
        self.encoder=SentenceTransformer(settings.embedding_model)
    @staticmethod
    def chunk_text(content:str,size:int=900,overlap:int=120)->list[str]:
        clean=" ".join(content.split())
        if not clean:return []
        chunks=[]; start=0
        while start<len(clean):
            end=min(start+size,len(clean)); chunks.append(clean[start:end])
            if end==len(clean):break
            start=end-overlap
        return chunks
    def add_document(self,doc_id:int,filename:str,content:str)->int:
        chunks=self.chunk_text(content)
        if not chunks:return 0
        vectors=self.encoder.encode(chunks).tolist()
        self.collection.add(ids=[f"{doc_id}-{i}" for i in range(len(chunks))],
            documents=chunks,embeddings=vectors,
            metadatas=[{"document_id":doc_id,"filename":filename} for _ in chunks])
        return len(chunks)
    def search(self,query:str,k:int=5)->list[dict]:
        count=self.collection.count()
        if not count:return []
        result=self.collection.query(query_embeddings=self.encoder.encode([query]).tolist(),
                                      n_results=min(k,count))
        docs=result.get("documents",[[]])[0]; metas=result.get("metadatas",[[]])[0]
        return [{"content":d,"metadata":m} for d,m in zip(docs,metas)]
