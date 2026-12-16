# Lab Report: Implementation of Rail Fence Cipher in Python

## 1. Title

Implementation of Rail Fence Cipher Encryption and Decryption in Python

## 2. Objective

- To understand transposition ciphers in classical cryptography.
- To implement the Rail Fence cipher for encryption and decryption using Python.
- To see how the zigzag pattern and the number of rails change the ciphertext.

## 3. Theory

The **Rail Fence cipher** is a **transposition cipher**. The letters of the message are not changed. Only their **order** is rearranged. The plaintext is written diagonally in a zigzag pattern across a chosen number of rows (the **rails**), going down and then up again. The ciphertext is produced by reading the rails row by row, from top to bottom.

**Example** (plaintext `WEAREDISCOVEREDFLEEATONCE`, 3 rails):

```
W . . . E . . . C . . . R . . . L . . . T . . . E
. E . R . D . S . O . E . E . F . E . A . O . C .
. . A . . . I . . . V . . . D . . . E . . . N . .
```

Reading row by row gives:

- Rail 1: `WECRLTE`
- Rail 2: `ERDSOEEFEAOC`
- Rail 3: `AIVDEN`

Ciphertext: `WECRLTEERDSOEEFEAOCAIVDEN`

To decrypt, the same zigzag positions are marked, the ciphertext is filled into them row by row, and the zigzag is then read to recover the message. The key is the **number of rails**.

## 4. Requirements

- Python 3.x
- Any text editor or IDE (e.g., VS Code)

## 5. Algorithm

**Encryption**

1. Create a grid with `key` rows and one column per character of the plaintext.
2. Start at row 0 and move diagonally. Place each character in the grid at the current row and column.
3. Change direction when the top rail (row 0) or the bottom rail (row `key - 1`) is reached.
4. Read the grid row by row, skipping empty cells, to form the ciphertext.

**Decryption**

1. Create an empty grid of the same size.
2. Follow the zigzag path and mark each visited cell with `*`.
3. Fill the marked cells row by row with the characters of the ciphertext.
4. Follow the zigzag path again and read the characters in order to get the plaintext.

**Special cases**

- If `key = 1`, the text is returned unchanged.
- If `key < 1`, an error message is shown.

## 6. Source Code

```python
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
```

## 7. Code Explanation

| Part | Description |
|------|-------------|
| `encrypt(plaintext, key)` | Writes the plaintext in a zigzag across `key` rails and reads it row by row. |
| `decrypt(ciphertext, key)` | Rebuilds the zigzag pattern and reads it to recover the plaintext. |
| `rail` | 2D list (grid) with `key` rows and one column per character. |
| `'\n'` | Placeholder for an empty cell in the grid. |
| `direction_down` | Tracks whether the zigzag is moving down or up. |
| `row == 0 or row == key - 1` | Detects the top or bottom rail, where the direction reverses. |
| `'*'` | Marks the zigzag positions during decryption before the ciphertext is filled in. |
| `key == 1` | No zigzag is possible, so the text is returned as it is. |

## 8. Sample Input and Output

**Test 1: Encryption**

```
RAIL FENCE CIPHER
1. Encryption
2. Decryption
Enter your choice: 1
Enter the text: WEAREDISCOVEREDFLEEATONCE
Enter the key (number of rails): 3
Ciphertext: WECRLTEERDSOEEFEAOCAIVDEN
```

**Test 2: Decryption**

```
RAIL FENCE CIPHER
1. Encryption
2. Decryption
Enter your choice: 2
Enter the text: WECRLTEERDSOEEFEAOCAIVDEN
Enter the key (number of rails): 3
Plaintext: WEAREDISCOVEREDFLEEATONCE
```

**Test 3: Text with a space (2 rails)**

```
RAIL FENCE CIPHER
1. Encryption
2. Decryption
Enter your choice: 1
Enter the text: HELLO WORLD
Enter the key (number of rails): 2
Ciphertext: HLOWRDEL OL
```

**Test 4: Key equal to 1**

```
RAIL FENCE CIPHER
1. Encryption
2. Decryption
Enter your choice: 1
Enter the text: HELLO
Enter the key (number of rails): 1
Result: HELLO
```

**Test 5: Invalid key**

```
RAIL FENCE CIPHER
1. Encryption
2. Decryption
Enter your choice: 1
Enter the text: HELLO
Enter the key (number of rails): 0
Key must be at least 1.
```

**Test 6: Invalid choice**

```
RAIL FENCE CIPHER
1. Encryption
2. Decryption
Enter your choice: 5
Invalid choice!
```

## 9. Result

The program encrypted a message by writing it in a zigzag across the given number of rails and decrypted it back to the original text using the same number of rails. Letter case and spaces were preserved, since only the positions of the characters change.

## 10. Discussion

Unlike the Caesar and Vigenère ciphers, the Rail Fence cipher does not substitute letters. Every letter in the ciphertext appears in the plaintext, only in a different position. Spaces and punctuation are treated as normal characters and are moved along with the letters. The program does not check that the menu choice or the key are numbers, so entering text instead of a number will raise an error. A key larger than the text length leaves each character on its own rail, so the ciphertext is not scrambled much.

## 11. Limitations

- Only a small number of useful keys (at most the length of the message), so it is easily broken by brute force.
- Letter frequencies are unchanged, which makes the cipher easy to analyze.
- Spaces and punctuation are not hidden.
- Not suitable for protecting real data.

## 12. Conclusion

The Rail Fence cipher was implemented in Python with working encryption and decryption. The lab showed how a transposition cipher hides a message by changing the order of its characters, which is different from the substitution approach of the Caesar and Vigenère ciphers. Combining both ideas is the basis of many modern ciphers.

