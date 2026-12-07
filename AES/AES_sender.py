from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

#Creating message to be encrypted
with open("TheRiddle.txt", "w") as file:
    file.write("Window Shopping")

#Encrypting the message
with open("TheRiddle.txt", "r") as file:
    contents = file.read()

data = contents.encode('utf-8')

#Debugging
#print("Contents of the file: ", contents)

#Creating the AES key
key = get_random_bytes(16)
nonce = get_random_bytes(12)

#Create a new AES cipher object in GCM mode
cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

#Encrypt the data and get the ciphertext and tag
ciphertext, tag = cipher.encrypt_and_digest(data)

#Debugging
#print("Ciphertext: ", ciphertext)

#Creating text file with encrypted message
with open("EncryptedMessage.txt", "wb") as file:
    file.write(nonce + ciphertext + tag)

#Creating file with the key for decryption
with open("AES_Key.txt", "wb") as file:
    file.write(key)