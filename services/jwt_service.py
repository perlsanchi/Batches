import os
from datetime import datetime, timedelta

import jwt
from dotenv import load_dotenv

load_dotenv()


def generate_token(uploaded_by):

    payload = {
        "uploaded_by": uploaded_by,
        "exp": datetime.utcnow() + timedelta(minutes=30)
    }

    token = jwt.encode(
        payload,
        os.getenv("JWT_SECRET"),
        algorithm="HS256"
    )

    return token