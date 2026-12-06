from backend.schemas import ChatRequest

def test_chat_question_bounds():
    assert ChatRequest(question="Show revenue").question == "Show revenue"
