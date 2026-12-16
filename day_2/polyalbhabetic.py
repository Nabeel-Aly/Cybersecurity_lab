def encrypt(plaintext, key):
    ciphertext = ""
    key = key.upper()
    j = 0

    for char in plaintext.upper():
        if char.isalpha():
            p = ord(char) - 65
            k = ord(key[j % len(key)]) - 65

            c = (p + k) % 26
            ciphertext += chr(c + 65)

            j += 1
        else:
            ciphertext += char

    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""
    key = key.upper()
    j = 0

    for char in ciphertext.upper():
        if char.isalpha():
            c = ord(char) - 65
            k = ord(key[j % len(key)]) - 65

            p = (c - k) % 26
            plaintext += chr(p + 65)

            j += 1
        else:
            plaintext += char

    return plaintext


# Main Program
print("1. Encryption")
print("2. Decryption")

choice = int(input("Enter your choice: "))

key = input("Enter key: ")

if not key.isalpha():
    print("Please enter alphabets only!")

elif choice == 1:
    plaintext = input("Enter plaintext: ")
    print("Ciphertext:", encrypt(plaintext, key))

elif choice == 2:
    ciphertext = input("Enter ciphertext: ")
    print("Plaintext:", decrypt(ciphertext, key))

else:
    print("Invalid choice!")