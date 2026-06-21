from services.jwt_service import generate_token


def test_generate_token():
    token = generate_token("tasha")

    assert token is not None
    assert len(token) > 0