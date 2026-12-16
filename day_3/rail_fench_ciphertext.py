def encrypt(plaintext, key):
    rail = [['\n' for i in range(len(plaintext))]
            for j in range(key)]

    direction_down = False
    row = 0

    for col in range(len(plaintext)):
        rail[row][col] = plaintext[col]

        if row == 0 or row == key - 1:
            direction_down = not direction_down

        if direction_down:
            row += 1
        else:
            row -= 1

    ciphertext = ""

    for i in range(key):
        for j in range(len(plaintext)):
            if rail[i][j] != '\n':
                ciphertext += rail[i][j]

    return ciphertext


def decrypt(ciphertext, key):
    rail = [['\n' for i in range(len(ciphertext))]
            for j in range(key)]

    direction_down = None
    row = 0

    # Mark the positions
    for col in range(len(ciphertext)):
        rail[row][col] = '*'

        if row == 0:
            direction_down = True
        elif row == key - 1:
            direction_down = False

        if direction_down:
            row += 1
        else:
            row -= 1

    # Fill the rail with ciphertext
    index = 0

    for i in range(key):
        for j in range(len(ciphertext)):
            if rail[i][j] == '*' and index < len(ciphertext):
                rail[i][j] = ciphertext[index]
                index += 1

    # Read the zigzag pattern
    plaintext = ""
    direction_down = None
    row = 0

    for col in range(len(ciphertext)):
        plaintext += rail[row][col]

        if row == 0:
            direction_down = True
        elif row == key - 1:
            direction_down = False

        if direction_down:
            row += 1
        else:
            row -= 1

    return plaintext


# Main Program
print("RAIL FENCE CIPHER")
print("1. Encryption")
print("2. Decryption")

choice = int(input("Enter your choice: "))

if choice in [1, 2]:
    text = input("Enter the text: ")
    key = int(input("Enter the key (number of rails): "))

    if key < 1:
        print("Key must be at least 1.")

    elif key == 1:
        print("Result:", text)

    elif choice == 1:
        result = encrypt(text, key)
        print("Ciphertext:", result)

    else:
        result = decrypt(text, key)
        print("Plaintext:", result)

else:
    print("Invalid choice!")