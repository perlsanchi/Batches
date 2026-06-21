def send_email(token, email, subject, body):

    print("\nSending Email")
    print(f"JWT: {token}")
    print(f"To: {email}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")

    return True