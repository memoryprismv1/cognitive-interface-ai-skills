from app import api

def monthly(uids):
    return [api.get_user_v1(u) for u in uids]
