
p = int(input("Enter prime p: "))
g = int(input("Enter primitive root g: "))
x = int(input("Enter private key x: "))

y = pow(g, x, p)
print("Public key:", p, g, y)

# Signing
H = int(input("Enter message (number): "))

k = int(input("Enter k: "))

# Check GCD
while True:
    a = k
    b = p - 1

    while b != 0:
        a, b = b, a % b

    if a == 1:
        break

    print("Invalid k")
    k = int(input("Enter k again: "))

r = pow(g, k, p)
k_inv = pow(k, -1, p - 1)

s = ((H - x * r) * k_inv) % (p - 1)

print("Signature:", r, s)

# Verification
H2 = int(input("Enter message to verify: "))

v1 = pow(g, H2, p)
v2 = (pow(y, r, p) * pow(r, s, p)) % p

if v1 == v2:
    print("Signature is valid")
else:
    print("Signature is invalid")
