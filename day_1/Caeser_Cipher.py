def encrypt(plaintext, key):
    ciphertext = ""

    for char in plaintext:
        if char.isupper():
            ciphertext += chr((ord(char) - 65 + key) % 26 + 65)

        elif char.islower():
            ciphertext += chr((ord(char) - 97 + key) % 26 + 97)

        else:
            ciphertext += char

    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""

    for char in ciphertext:
        if char.isupper():
            plaintext += chr((ord(char) - 65 - key) % 26 + 65)

        elif char.islower():
            plaintext += chr((ord(char) - 97 - key) % 26 + 97)

        else:
            plaintext += char

    return plaintext


print("1. Encryption")
print("2. Decryption")

choice = int(input("Enter your choice: "))
key = int(input("Enter the key: "))

if choice == 1:
    plaintext = input("Enter plaintext: ")
    ciphertext = encrypt(plaintext, key)
    print("Ciphertext:", ciphertext)

elif choice == 2:
    ciphertext = input("Enter ciphertext: ")
    plaintext = decrypt(ciphertext, key)
    print("Plaintext:", plaintext)

else:
    print("Invalid choice!")
