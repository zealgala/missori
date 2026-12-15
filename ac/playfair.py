# 3. Playfair Cipher (Encryption only)
table = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

key = input("Enter key: ").upper().replace("J", "I").replace(" ", "")
text = input("Enter plain text: ").upper().replace("J", "I").replace(" ", "")

# Build 5x5 matrix
matrix = ""
for c in key + table:
    if c not in matrix:
        matrix += c

print("Key matrix:")
for i in range(0, 25, 5):
    print(matrix[i:i + 5])

# Make pairs
pairs = ""
i = 0
while i < len(text):
    a = text[i]
    if i + 1 < len(text):
        b = text[i + 1]
    else:
        b = "X"
    if a == b:
        pairs += a + "X"
        i += 1
    else:
        pairs += a + b
        i += 2

if len(pairs) % 2 != 0:
    pairs += "X"

# Encryption
cipher = ""
for i in range(0, len(pairs), 2):
    p1 = matrix.index(pairs[i])
    p2 = matrix.index(pairs[i + 1])
    r1 = p1 // 5
    c1 = p1 % 5
    r2 = p2 // 5
    c2 = p2 % 5

    if r1 == r2:
        cipher += matrix[r1 * 5 + (c1 + 1) % 5]
        cipher += matrix[r2 * 5 + (c2 + 1) % 5]
    elif c1 == c2:
        cipher += matrix[((r1 + 1) % 5) * 5 + c1]
        cipher += matrix[((r2 + 1) % 5) * 5 + c2]
    else:
        cipher += matrix[r1 * 5 + c2]
        cipher += matrix[r2 * 5 + c1]

print("Cipher text:", cipher)