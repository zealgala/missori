# 5. Diffie-Hellman Key Exchange
p = int(input("Enter prime number p: "))
g = int(input("Enter primitive root g: "))
a = int(input("Enter Alice private key: "))
b = int(input("Enter Bob private key: "))

A = pow(g, a, p)
B = pow(g, b, p)
print("Alice public key:", A)
print("Bob public key:", B)

key_alice = pow(B, a, p)
key_bob = pow(A, b, p)
print("Alice shared secret key:", key_alice)
print("Bob shared secret key:", key_bob)

if key_alice == key_bob:
    print("Keys match")
else:
    print("Keys do not match")