from backend.services.rag_service import RAGService
def test_empty(): assert RAGService.chunk_text("  ") == []
def test_chunks_cover_text():
    chunks=RAGService.chunk_text("x"*2000,500,50)
    assert len(chunks)>1 and all(chunks)
