from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

#Reading from EncryptedMessage.txt file
with open("EncryptedMessage.txt", "rb") as file:
    contents = file.read()

#Extracting the nonce, ciphertext, and tag from the contents
nonce = contents[:12]
ciphertext = contents[12:-16]
tag = contents[-16:]

#Reading and extracting the key from Key.txt file
with open("AES_Key.txt", "rb") as file:
    key = file.read()

# Create a new AES cipher object in GCM mode for decryption
cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

#Decrypt the ciphertext and verify the tag
plaintext = cipher.decrypt_and_verify(ciphertext, tag)

#Print the decrypted message
print("Decrypted message: ", plaintext)

