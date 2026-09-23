import random
import string

chars = string.whitespace + string.punctuation + string.digits + string.ascii_letters
print(chars)

chars =  string.punctuation + string.digits + string.ascii_letters
print(chars)

chars=list(chars)
print(chars)

key = chars.copy()

print(f"chars : {chars}")
print(f"key : {key}")
random.shuffle(key)
print(f"key : {key}")

#ENCRIPTION

plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text +=key[index]
print(f"Original message: {plain_text}")
print(f"encrypted message: {cipher_text}")

#DECRYPT
cipher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text +=chars[index]
print(f"Original message: {plain_text}")
print(f"encrypted message: {cipher_text}")




























