# 8. Simplified DES
P10 = [3, 5, 2, 7, 4, 10, 1, 9, 8, 6]
P8 = [6, 3, 7, 4, 8, 5, 10, 9]
IP = [2, 6, 3, 1, 4, 8, 5, 7]
IP_INV = [4, 1, 3, 5, 7, 2, 8, 6]
EP = [4, 1, 2, 3, 2, 3, 4, 1]
P4 = [2, 4, 3, 1]
S0 = [[1, 0, 3, 2], [3, 2, 1, 0], [0, 2, 1, 3], [3, 1, 3, 2]]
S1 = [[0, 1, 2, 3], [2, 0, 1, 3], [3, 0, 1, 2], [2, 1, 0, 3]]

def permute(bits, table):
    result = ""
    for i in table:
        result = result + bits[i - 1]
    return result

def xor(a, b):
    result = ""
    for i in range(len(a)):
        if a[i] == b[i]:
            result = result + "0"
        else:
            result = result + "1"
    return result

def fk(bits, key):
    left = bits[:4]
    right = bits[4:]
    temp = xor(permute(right, EP), key)

    row = int(temp[0] + temp[3], 2)
    col = int(temp[1] + temp[2], 2)
    s0 = format(S0[row][col], "02b")

    row = int(temp[4] + temp[7], 2)
    col = int(temp[5] + temp[6], 2)
    s1 = format(S1[row][col], "02b")

    p4 = permute(s0 + s1, P4)
    return xor(left, p4) + right

# key generation
key = input("Enter 10-bit key: ")
temp = permute(key, P10)
left = temp[:5]
right = temp[5:]

left = left[1:] + left[:1]
right = right[1:] + right[:1]
k1 = permute(left + right, P8)

left = left[2:] + left[:2]
right = right[2:] + right[:2]
k2 = permute(left + right, P8)

print("K1:", k1)
print("K2:", k2)

# encryption
plain = input("Enter 8-bit plain text: ")
bits = permute(plain, IP)
bits = fk(bits, k1)
bits = bits[4:] + bits[:4]
bits = fk(bits, k2)
cipher = permute(bits, IP_INV)
print("Cipher text:", cipher)

# decryption
bits = permute(cipher, IP)
bits = fk(bits, k2)
bits = bits[4:] + bits[:4]
bits = fk(bits, k1)
decrypted = permute(bits, IP_INV)
print("Decrypted text:", decrypted)