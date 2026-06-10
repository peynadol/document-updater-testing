import hmac
import hashlib
import itertools

# WARNING - this is code only for a course exercise and should not be used for
# passwords in the real world!

key = "super secret key which nobody knows"
hashedPw = b'$\xed\xb8v\x10\x1f\xe2\xa6\xc2\x0f\xaf[\x98|\xc7\x84l\xe1H\x02"\xed\xbf\xde\xd7>/;.\x9bI\xdf'


def hide_password(pw):
    return hmac.new(bytes(key, 'utf-8'), bytes(pw, 'utf-8'), hashlib.sha256).digest()

def check_password(sig, pw):
    return hmac.compare_digest(hide_password(pw), sig)

# check password takes in the hashed output and the 'potential' pw string
# loop to create potential candindate strings
# pass those strings into check password
# will get a true or false value

# will use nested loops - bit messy but all i know so far

def crack_password():
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789'

    # for a in chars:
    #     for b in chars:
    #         for c in chars:
    #             for d in chars:
    #                 potential_pw = a + b + c + d

    #                 if check_password(hashedPw, potential_pw):
    #                     print(potential_pw)
    #                     break


    for combination in itertools.product(chars, repeat=4):
        potential_pw = ''.join(combination)
        print(potential_pw)
        if check_password(hashedPw, potential_pw):
            print(potential_pw)
            break

# i get 1p4u