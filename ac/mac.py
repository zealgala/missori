# hmac_code.py
import hmac
import hashlib

key = input("Enter secret key: ").encode()
msg = input("Enter message: ").encode()
mac = hmac.new(key, msg, hashlib.sha1).hexdigest()
print("HMAC:", mac)

# verification at receiver
msg2 = input("Enter received message: ").encode()
mac2 = input("Enter received MAC: ")
calc = hmac.new(key, msg2, hashlib.sha1).hexdigest()

if calc == mac2:
    print("Message is authentic")
else:
    print("Message has been modified")