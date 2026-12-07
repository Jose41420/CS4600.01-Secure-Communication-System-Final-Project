from Crypto.PublicKey import RSA
import os

# Create a folder for storing RSA keys if it doesn't exist yet
os.makedirs("rsa_keys", exist_ok=True)

def generate_rsa_keys(name):
    private_path = f"rsa_keys/{name}_private.pem"
    public_path = f"rsa_keys/{name}_public.pem"

    # Check if keys exist already
    if os.path.exists(private_path) and os.path.exists(public_path):
        print(f"RSA keys already exist for {name}.")
        return

    # Check if one of the key files are missing
    if os.path.exists(private_path) or os.path.exists(public_path):
        print(f"Incomplete key pair for {name}. Check the rsa_keys folder.")
        print(f"Generating new key pair for {name}...")

    # Generate a 2048-bit RSA key pair
    rsa_key = RSA.generate(2048)

    private_key = rsa_key.export_key()
    public_key = rsa_key.publickey().export_key()

    # Save the keys as PEM files
    with open(private_path, "wb") as file:
        file.write(private_key)

    with open(public_path, "wb") as file:
        file.write(public_key)

    print(f"RSA key pair generated for {name}.")

# Generate separate key pairs for both parties
if __name__ == "__main__":
    generate_rsa_keys("alice")
    generate_rsa_keys("bob")