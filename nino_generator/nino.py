import random
# The characters D, F, I, Q, U, and V are not used as either the first or second letter of a NINO prefix.
# The letter O is not used as the second letter of a prefix.
# Prefixes BG, GB, KN, NK, NT, TN and ZZ are not to be used
# Last letter is either A, B, C, or D

prefix_letters = "ABCEGHJKLMNOPRSTWXYZ"
suffix_letters = "ABCD"
illegal_prefixes = ["BG", "GB", "KN", "NK", "NT", "TN", "ZZ"]

# i want to create a two letter prefix from the letters variable
# i want to then check that that prefix is not in illegal prefixes
# also check that second letter in prefix is not O
# if it is - throw it away

# create the numbers - could use itertools.product again - could also use zfill with a range of 1000000

# exercise asks for 'random' ninos - so will likely have to use random

# creates ninos sequentially
# for a in prefix_letters:
#     for b in prefix_letters:
#         prefix = a+b
#         if prefix not in illegal_prefixes and prefix[1] != "O":
#             for n in range(1000000):
#                 numbers = str(n).zfill(6)
#                 for suffix in suffix_letters:
#                     nino = prefix + numbers + suffix
#                     print(nino)


ninos = []

while len(ninos) < 1000:
    a = random.choice(prefix_letters)
    b = random.choice(prefix_letters)
    prefix = a + b
    if prefix not in illegal_prefixes and prefix[1] != "0":
        numbers = str(random.randint(0, 999999)).zfill(6)
        suffix = random.choice(suffix_letters)
        nino = prefix + numbers + suffix
        ninos.append(nino)


with open("random_ninos.txt", "w", encoding="utf-8") as f:
    for nino in ninos:
        f.write(nino + '\n')