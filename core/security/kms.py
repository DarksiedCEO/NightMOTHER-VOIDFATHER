STATE = {'current_key':'k_0001'}
def rotate() -> str:
    cur = STATE['current_key']
    n = int(cur.split('_')[1]) + 1
    STATE['current_key'] = f'k_{n:04d}'
    return STATE['current_key']
