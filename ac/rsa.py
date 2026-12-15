# rsa.py
p = int(input("Enter prime number p: "))
q = int(input("Enter prime number q: "))

n = p * q
phi = (p - 1) * (q - 1)

e = int(input("Enter public key e: "))

# Calculate private key d
d = 1
while (d * e) % phi != 1:
    d += 1

print("Public key:", e, n)
print("Private key:", d, n)

msg = input("Enter message: ")

# Encryption (each character converted to its ASCII number)
cipher = []
for ch in msg:
    m = ord(ch)
    c = pow(m, e, n)
    cipher.append(c)

print("Encrypted message:", cipher)

# Decryption
plain = ""
for c in cipher:
    m = pow(c, d, n)
    plain += chr(m)

print("Decrypted message:", plain)