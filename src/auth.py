from src.config import API_EMAIL, API_PASSWORD, logger


def authenticate(client):
    response = client.post("/v2/authenticate", json={
        "email": API_EMAIL,
        "password": API_PASSWORD
    })
    if response.status_code == 200:
        token = response.json()["data"]["token"]
        client.headers.update({"Authorization": f"Bearer {token}"})
        logger.info("Authentication successful")
        return True
    else:
        logger.error(f"Authentication failed: {response.status_code}")
        return False
