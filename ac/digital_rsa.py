# rsa_signature.py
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

# Signing (using private key)
msg = input("Enter message: ")

signature = []
for ch in msg:
    m = ord(ch)
    s = pow(m, d, n)
    signature.append(s)

print("Signature:", signature)

# Verification (using public key)
msg2 = input("Enter message to verify: ")

verified = ""
for s in signature:
    m = pow(s, e, n)
    verified += chr(m)

if verified == msg2:
    print("Signature is valid")
else:
    print("Signature is invalid")