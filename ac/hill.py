# hill_cipher.py (2x2 key matrix, Encryption only)
table = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))
d = int(input("Enter d: "))

text = input("Enter plain text: ").upper().replace(" ", "")
if len(text) % 2 != 0:
    text += "X"

# Encryption
cipher = ""
for i in range(0, len(text), 2):
    x = table.index(text[i])
    y = table.index(text[i + 1])
    cipher += table[(a * x + b * y) % 26]
    cipher += table[(c * x + d * y) % 26]

print("Cipher text:", cipher)

# Print cipher in matrix (2 letters per row)
print("Cipher matrix:")
for i in range(0, len(cipher), 2):
    print(cipher[i], cipher[i + 1])