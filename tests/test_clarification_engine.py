
from app.clarification_engine import check_clarification


def test_clear_question(monkeypatch):

    monkeypatch.setattr(
        "app.clarification_engine.ask_gemini",
        lambda prompt: "CLEAR"
    )

    result = check_clarification(
        "Show all customers from Pune.",
        {"customers": ["name", "city"]}
    )

    assert result == ("CLEAR", None)


def test_ambiguous_question(monkeypatch):

    monkeypatch.setattr(
        "app.clarification_engine.ask_gemini",
        lambda prompt: (
            "CLARIFY: Should customers be ranked "
            "by total spending or number of orders?"
        )
    )

    result = check_clarification(
        "Show top customers.",
        {"customers": ["name"]}
    )

    assert result[0] == "CLARIFY"
    assert "total spending" in result[1]


def test_empty_response(monkeypatch):

    monkeypatch.setattr(
        "app.clarification_engine.ask_gemini",
        lambda prompt: ""
    )

    try:
        check_clarification("Show customers", {})
        assert False, "Expected RuntimeError"

    except RuntimeError:
        assert True


def test_api_failure(monkeypatch):

    def raise_error(prompt):
        raise Exception("API connection failed")

    monkeypatch.setattr(
        "app.clarification_engine.ask_gemini",
        raise_error
    )

    try:
        check_clarification("Show customers", {})
        assert False, "Expected API exception"

    except Exception as e:
        assert str(e) == "API connection failed"


def test_unexpected_response(monkeypatch):

    monkeypatch.setattr(
        "app.clarification_engine.ask_gemini",
        lambda prompt: "MAYBE"
    )

    try:
        check_clarification("Show customers", {})
        assert False, "Expected RuntimeError"

    except RuntimeError:
        assert True
