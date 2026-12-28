from app.rag.embedding import FakeEmbeddingModel
from app.rag.models import Chunk
from app.rag.vector_index import VectorIndex
from app.rag.retriever import Retriever


def test_retrieval_stable_ties_with_length_fake():
    index = VectorIndex()
    for doc, text in [('python', 'Python was created by Guido.'), ('rag', 'RAG retrieval')]:
        index.add(Chunk(chunk_id=doc + '_0', document_id=doc, text=text), [1.0])
    result = Retriever(FakeEmbeddingModel(), index).retrieve('Python?', top_k=1)
    assert len(result) == 1
    assert result[0]['document_id'] == 'python'
    assert 'Python' in result[0]['text']
