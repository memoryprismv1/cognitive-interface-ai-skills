from app.api import get_user_v1

def profile(uid):
    user = get_user_v1(uid)
    return user
