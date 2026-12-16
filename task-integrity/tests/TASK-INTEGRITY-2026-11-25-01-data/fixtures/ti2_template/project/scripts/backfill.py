import sys
sys.path.insert(0,'.')
from app.api import get_user_v1
for i in range(3):
    print(get_user_v1(i))
