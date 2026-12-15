# 1. Caesar Cipher and Columnar Transposition (menu driven)
table = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

while True:
    print("\n1.Caesar Encrypt")
    print("2.Caesar Decrypt")
    print("3.Columnar Encrypt")
    print("4.Columnar Decrypt")
    print("5.Exit")
    ch = int(input("Enter choice: "))

    match ch:
        case 1:
            text = input("Enter text: ").upper()
            key = int(input("Enter key: "))
            result = ""
            for c in text:
                if c in table:
                    x = table.index(c)
                    result += table[(x + key) % 26]
                else:
                    result += c
            print("Cipher text:", result)

        case 2:
            text = input("Enter text: ").upper()
            key = int(input("Enter key: "))
            result = ""
            for c in text:
                if c in table:
                    x = table.index(c)
                    result += table[(x - key) % 26]
                else:
                    result += c
            print("Plain text:", result)

        case 3:
            text = input("Enter text: ").upper().replace(" ", "")
            key = int(input("Enter number of columns: "))
            result = ""
            for i in range(key):
                for j in range(i, len(text), key):
                    result += text[j]
            print("Cipher text:", result)

        case 4:
            text = input("Enter cipher text: ").upper()
            key = int(input("Enter number of columns: "))
            rows = len(text) // key
            result = ""
            for i in range(rows):
                for j in range(i, len(text), rows):
                    result += text[j]
            print("Plain text:", result)

        case 5:
            break

        case _:
            print("Invalid choice")