from app.hello import greet

def test_greet_returns_expected_message():
    assert greet("Sai") == "Hello, Sai!"
