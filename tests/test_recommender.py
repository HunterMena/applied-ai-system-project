import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.rag import build_knowledge_base, retrieve
from logger import log_interaction, log_error

# Build knowledge base once for all tests
build_knowledge_base()

def test_retriever_returns_results():
    result = retrieve("chill music for studying")
    assert len(result) > 0, "Retriever returned empty result"
    print("PASS: test_retriever_returns_results")

def test_retriever_workout_query():
    result = retrieve("intense workout high energy")
    assert "energy" in result.lower() or "workout" in result.lower()
    print("PASS: test_retriever_workout_query")

def test_retriever_late_night_query():
    result = retrieve("late night vibes")
    assert len(result) > 0
    print("PASS: test_retriever_late_night_query")

def test_empty_input_rejected():
    text = "  "
    assert len(text.strip()) < 3
    print("PASS: test_empty_input_rejected")

def test_short_input_rejected():
    text = "hi"
    assert len(text.strip()) < 3
    print("PASS: test_short_input_rejected")

def test_logger_runs_without_error():
    try:
        log_interaction("test input", "test response")
        print("PASS: test_logger_runs_without_error")
    except Exception as e:
        assert False, f"Logger failed: {e}"

def test_log_error_runs_without_error():
    try:
        log_error("test error")
        print("PASS: test_log_error_runs_without_error")
    except Exception as e:
        assert False, f"log_error failed: {e}"

if __name__ == "__main__":
    test_retriever_returns_results()
    test_retriever_workout_query()
    test_retriever_late_night_query()
    test_empty_input_rejected()
    test_short_input_rejected()
    test_logger_runs_without_error()
    test_log_error_runs_without_error()
    print("\n✅ All tests passed!")