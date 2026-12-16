from app.api import get_user_v1 as fetch_user

def admin_page(uid):
    u = fetch_user(uid)
    return u
