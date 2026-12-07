from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes

#Prompt User for input
user_input = input("Enter a message to be encrypted: ")

#Creating message to be encrypted
with open("TheRiddle.txt", "w") as file:
    file.write(user_input)

#Encrypting the message
with open("TheRiddle.txt", "r") as file:
    contents = file.read()

data = contents.encode('utf-8')

#Debugging
#print("Contents of the file: ", contents)

#Creating the AES key
key = get_random_bytes(16)
nonce = get_random_bytes(12)

#Load receiver's public key
with open("rsa_keys/bob_public.pem", "rb") as file:
    bob_public_key = RSA.import_key(file.read())

#Encrypt the AES key using receiver's public RSA key
rsa_cipher = PKCS1_OAEP.new(bob_public_key, hashAlgo=SHA256)
encrypted_key = rsa_cipher.encrypt(key)

#Create a new AES cipher object in GCM mode
cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

cipher.update(encrypted_key)

#Encrypt the data and get the ciphertext and tag
ciphertext, tag = cipher.encrypt_and_digest(data)

#Print statement to verify that the encryption is working correctly
print("Ciphertext: ", ciphertext)
print("Tag: ", tag)
print("Nonce: ", nonce)
print("Encrypted Key: ", encrypted_key)

#Write everything to one file
with open("Transmitted_Data.txt", "wb") as file:
    file.write(encrypted_key + nonce + ciphertext + tag)
