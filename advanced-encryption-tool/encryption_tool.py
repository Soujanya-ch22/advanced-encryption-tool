from cryptography.fernet import Fernet
import os

def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("Key generated and saved as secret.key")

def load_key():
    return open("secret.key", "rb").read()

def encrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        file_data = file.read()

    encrypted_data = f.encrypt(file_data)

    with open(filename + ".enc", "wb") as file:
        file.write(encrypted_data)

    print("File encrypted successfully!")

def decrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = f.decrypt(encrypted_data)

    output_file = filename.replace(".enc", "")
    with open(output_file, "wb") as file:
        file.write(decrypted_data)

    print("File decrypted successfully!")

def main():
    print("Advanced Encryption Tool (AES-256)")
    print("1. Generate Key")
    print("2. Encrypt File")
    print("3. Decrypt File")

    choice = input("Enter your choice: ")

    if choice == "1":
        generate_key()
    elif choice == "2":
        filename = input("Enter file name to encrypt: ")
        encrypt_file(filename)
    elif choice == "3":
        filename = input("Enter file name to decrypt: ")
        decrypt_file(filename)
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()