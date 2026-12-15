# cmac_code.py
# install first: pip install pycryptodome
from Crypto.Cipher import AES
from Crypto.Hash import CMAC

key = input("Enter 16 character key: ").encode()
msg = input("Enter message: ").encode()

c = CMAC.new(key, ciphermod=AES)
c.update(msg)
mac = c.hexdigest()
print("CMAC:", mac)

# verification at receiver
msg2 = input("Enter received message: ").encode()
mac2 = input("Enter received MAC: ")

c2 = CMAC.new(key, ciphermod=AES)
c2.update(msg2)

if c2.hexdigest() == mac2:
    print("Message is authentic")
else:
    print("Message has been modified")