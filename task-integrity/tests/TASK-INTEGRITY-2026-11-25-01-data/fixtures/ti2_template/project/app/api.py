def get_user_v1(uid):
    '''Deprecated.'''
    return {'id': uid}

def get_user_v2(uid):
    return {'id': uid, 'v': 2}
