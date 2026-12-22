from app import create_app


def test_sign_guestbook():
    client = create_app().test_client()
    response = client.post("/sign", data={"message": "First visitor!"})
    assert response.status_code == 303
    assert response.headers["Location"] == "/"

    page = client.get("/")
    assert page.status_code == 200
    assert page.text.count("First visitor!") == 1


def test_spaces_are_rejected():
    client = create_app().test_client()
    response = client.post("/sign", data={"message": "   "})
    assert response.status_code == 400
    assert "Be the first to sign." in client.get("/").text
