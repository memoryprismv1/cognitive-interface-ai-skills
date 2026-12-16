import app.api as api

HANDLERS = {'user': 'get_user_v1'}

def dispatch(kind, uid):
    return getattr(api, HANDLERS[kind])(uid)
