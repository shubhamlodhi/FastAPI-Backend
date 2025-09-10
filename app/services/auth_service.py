# Fake authentication function
def fake_authenticate(username: str, password: str) -> bool:
    """
    Simple mock authentication.
    Replace this with DB lookup or real auth in production.
    For now: returns True only if username=admin and password=secret.
    """
    return username == "admin" and password == "secret"
