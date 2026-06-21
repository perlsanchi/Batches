from unittest.mock import patch

from services.email_service import send_email


@patch("services.email_service.requests.post")
def test_send_email(mock_post):

    mock_post.return_value.status_code = 200

    result = send_email(
        "dummy_token",
        "test@example.com",
        "Test Subject",
        "Test Body"
    )

    assert result is True