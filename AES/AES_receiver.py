import sys
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes

#Reading from EncryptedMessage.txt file
with open("Transmitted_Data.txt", "rb") as file:
    contents = file.read()

#Extracting the key, nonce, ciphertext, and tag from the contents
encrypted_key = contents[:256]  # Assuming RSA key size is 2048 bits (256 bytes)
nonce = contents[256:268]  # Assuming nonce size is 12 bytes
ciphertext = contents[268:-16]
tag = contents[-16:]

#Load receiver's RSA private key
with open("rsa_keys/bob_private.pem", "rb") as file:
    bob_private_key = RSA.import_key(file.read())

#Recover AES key by decrypting it with receiver's private key
rsa_cipher = PKCS1_OAEP.new(bob_private_key, hashAlgo=SHA256)
key = rsa_cipher.decrypt(encrypted_key)

#Create a new AES cipher object in GCM mode for decryption
cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

cipher.update(encrypted_key)

#Decrypt the ciphertext and verify the tag (MAC).
try:
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
except ValueError:
    sys.exit("Authentication failed.")

#Decode bytes to text and print the decrypted message
print("Decrypted message:", plaintext.decode('utf-8'))