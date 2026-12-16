# Lab Report: Implementation of Vigenère Cipher in Python

## 1. Title

Implementation of Vigenère Cipher Encryption and Decryption in Python

## 2. Objective

- To understand polyalphabetic substitution ciphers in classical cryptography.
- To implement the Vigenère cipher for encryption and decryption using Python.
- To see how a keyword improves on the single-shift Caesar cipher.

## 3. Theory

The **Vigenère cipher** is a **polyalphabetic substitution cipher**. Instead of shifting every letter by the same amount (as in the Caesar cipher), it uses a **keyword**. Each letter of the keyword gives a different shift value, and the keyword is repeated to match the length of the message.

Letters are numbered A = 0, B = 1, ..., Z = 25. The formulas are:

- **Encryption:** `C = (P + K) mod 26`
- **Decryption:** `P = (C - K) mod 26`

where `P` is the plaintext letter position, `K` is the key letter position, and `C` is the ciphertext letter position.

**Example** (plaintext `ATTACKATDAWN`, key `LEMON`):

| Plaintext  | A | T | T | A | C | K | A | T | D | A | W | N |
|------------|---|---|---|---|---|---|---|---|---|---|---|---|
| Key (repeated) | L | E | M | O | N | L | E | M | O | N | L | E |
| Ciphertext | L | X | F | O | P | V | E | F | R | N | H | R |

Because the same plaintext letter can map to different ciphertext letters, simple frequency analysis is much harder than for the Caesar cipher. However, the cipher is still breakable (e.g., by the Kasiski examination) and is not secure today.

## 4. Requirements

- Python 3.x
- Any text editor or IDE (e.g., VS Code)

## 5. Algorithm

**Encryption**

1. Convert the plaintext and the key to uppercase.
2. Keep a counter `j` for how many letters have been processed.
3. For each character in the plaintext:
   - If it is a letter, find `p = ord(char) - 65` and `k = ord(key[j % len(key)]) - 65`.
   - Compute `c = (p + k) % 26` and append `chr(c + 65)` to the ciphertext.
   - Increase `j` by 1.
   - If it is not a letter (space, digit, symbol), append it unchanged and do not move the key.
4. Return the ciphertext.

**Decryption**

1. Follow the same steps, but compute `p = (c - k) % 26` instead.

## 6. Source Code

```python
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
```

## 7. Code Explanation

| Part | Description |
|------|-------------|
| `encrypt(plaintext, key)` | Shifts each letter forward by the matching key letter and returns the ciphertext. |
| `decrypt(ciphertext, key)` | Shifts each letter backward by the matching key letter and returns the plaintext. |
| `.upper()` | Converts text and key to uppercase so all letters map to 0–25. |
| `isalpha()` | Checks whether a character is a letter; non-letters are copied unchanged. |
| `ord(char) - 65` | Converts a letter to its position (A = 0 ... Z = 25). |
| `chr(value + 65)` | Converts a position back to an uppercase letter. |
| `j % len(key)` | Repeats the keyword by cycling back to its first letter. |
| `j += 1` | Moves to the next key letter, only when a letter was processed. |
| `key.isalpha()` | Validates that the key contains letters only. |

## 8. Sample Input and Output

**Test 1: Encryption**

```
1. Encryption
2. Decryption
Enter your choice: 1
Enter key: LEMON
Enter plaintext: ATTACKATDAWN
Ciphertext: LXFOPVEFRNHR
```

**Test 2: Decryption**

```
1. Encryption
2. Decryption
Enter your choice: 2
Enter key: LEMON
Enter ciphertext: LXFOPVEFRNHR
Plaintext: ATTACKATDAWN
```

**Test 3: Text with spaces and punctuation**

```
1. Encryption
2. Decryption
Enter your choice: 1
Enter key: KEY
Enter plaintext: Hello, World!
Ciphertext: RIJVS, UYVJN!
```

**Test 4: Invalid key**

```
1. Encryption
2. Decryption
Enter your choice: 1
Enter key: key123
Please enter alphabets only!
```

**Test 5: Invalid choice**

```
1. Encryption
2. Decryption
Enter your choice: 3
Enter key: KEY
Invalid choice!
```

## 9. Result

The program encrypted plaintext using a keyword and decrypted it back to the original message with the same keyword. Spaces, digits, and punctuation were left unchanged, and the key advanced only on letters.

## 10. Discussion

Unlike the Caesar cipher, the shift changes with each letter, so repeated plaintext letters can produce different ciphertext letters. The program converts all text to uppercase, so the original upper/lowercase formatting is not preserved after encryption or decryption. The key is validated to contain only letters, but the menu choice is not validated, so entering text instead of a number will raise an error.

## 11. Limitations

- Output is always uppercase.
- Weak against the Kasiski examination and index of coincidence if the message is long and the key is short.
- Handles only English alphabets.
- Not suitable for protecting real data.

## 12. Conclusion

The Vigenère cipher was implemented in Python with working encryption and decryption. The lab showed how a repeating keyword extends the Caesar cipher into a polyalphabetic cipher, giving a stronger foundation for studying modern encryption algorithms.

