import secrets
import string 
def generate_short_code():
    chars = string.ascii_letters + string.digits
    code = ""
    for i in range(6):
        code+=secrets.choice(chars)
    return code

