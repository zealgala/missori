# affine.py
table = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

text = input("Enter plaintext: ").upper()
a = int(input("Enter key a: "))
b = int(input("Enter key b: "))

# Encryption
cipher = ""
for ch in text:
    if ch in table:
        x = table.index(ch)
        y = (a * x + b) % 26
        cipher += table[y]
    else:
        cipher += ch

print("Encrypted text:", cipher)

# Decryption
plain = ""
a_inv = pow(a, -1, 26)

for ch in cipher:
    if ch in table:
        y = table.index(ch)
        x = (a_inv * (y - b)) % 26
        plain += table[x]
    else:
        plain += ch

print("Decrypted text:", plain)