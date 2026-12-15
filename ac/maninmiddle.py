# 6. Mitigation of Man-in-the-Middle attack on Diffie-Hellman (using RSA signatures)

# Alice RSA keys
p1 = int(input("Enter Alice RSA prime p: "))
q1 = int(input("Enter Alice RSA prime q: "))
n1 = p1 * q1
e1 = int(input("Enter Alice RSA public key e: "))
d1 = pow(e1, -1, (p1 - 1) * (q1 - 1))

# Bob RSA keys
p2 = int(input("Enter Bob RSA prime p: "))
q2 = int(input("Enter Bob RSA prime q: "))
n2 = p2 * q2
e2 = int(input("Enter Bob RSA public key e: "))
d2 = pow(e2, -1, (p2 - 1) * (q2 - 1))

# Diffie-Hellman values
p = int(input("Enter prime p: "))
g = int(input("Enter g: "))
a = int(input("Enter Alice private key: "))
b = int(input("Enter Bob private key: "))
m = int(input("Enter Mallory private key: "))

A = pow(g, a, p)
B = pow(g, b, p)
M = pow(g, m, p)

# Alice and Bob sign their DH public values
sigA = pow(A, d1, n1)
sigB = pow(B, d2, n2)

print("\n--- Without attack ---")
if pow(sigA, e1, n1) == A and pow(sigB, e2, n2) == B:
    print("Signatures verified")
    print("Alice key:", pow(B, a, p))
    print("Bob key:", pow(A, b, p))

print("\n--- With Man in the Middle attack ---")
print("Mallory sends her value", M, "to Bob instead of Alice's value")
if pow(sigA, e1, n1) == M:
    print("Attack succeeded")
else:
    print("Signature verification failed, attack detected")