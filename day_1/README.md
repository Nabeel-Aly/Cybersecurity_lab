# Lab Report: Implementation of Caesar Cipher in Python

## 1. Title

Implementation of Caesar Cipher Encryption and Decryption in Python

## 2. Objective

- To understand the concept of substitution ciphers in classical cryptography.
- To implement the Caesar cipher for encryption and decryption using Python.
- To observe how a fixed key shift transforms plaintext into ciphertext and back.

## 3. Theory

The **Caesar cipher** is one of the simplest and oldest encryption techniques. It is a type of **substitution cipher** in which each letter of the plaintext is replaced by another letter a fixed number of positions down the alphabet. The number of positions is called the **key**.

For example, with a key of 3:

| Plain  | A | B | C | D | ... | X | Y | Z |
|--------|---|---|---|---|-----|---|---|---|
| Cipher | D | E | F | G | ... | A | B | C |

Letters are numbered A = 0, B = 1, ..., Z = 25. The formulas are:

- **Encryption:** `C = (P + K) mod 26`
- **Decryption:** `P = (C - K) mod 26`

where `P` is the plaintext letter position, `C` is the ciphertext letter position, and `K` is the key.

Since there are only 25 meaningful keys, the cipher can easily be broken by brute-force attack, so it is used only for learning purposes.

## 4. Requirements

- Python 3.x
- Any text editor or IDE (e.g., VS Code)

## 5. Algorithm

**Encryption**

1. Start with an empty ciphertext string.
2. For each character in the plaintext:
   - If uppercase, shift it by the key within A–Z using `(ord(char) - 65 + key) % 26 + 65`.
   - If lowercase, shift it by the key within a–z using `(ord(char) - 97 + key) % 26 + 97`.
   - Otherwise (digits, spaces, symbols), keep it unchanged.
3. Append the result to the ciphertext and return it.

**Decryption**

1. Start with an empty plaintext string.
2. For each character in the ciphertext, apply the same steps but subtract the key instead of adding it.
3. Append the result to the plaintext and return it.

## 6. Source Code

```python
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
```

## 7. Code Explanation

| Part | Description |
|------|-------------|
| `encrypt(plaintext, key)` | Shifts each letter forward by `key` positions and returns the ciphertext. |
| `decrypt(ciphertext, key)` | Shifts each letter backward by `key` positions and returns the original text. |
| `ord(char)` | Returns the ASCII value of a character. |
| `chr(value)` | Converts an ASCII value back to a character. |
| `isupper()` / `islower()` | Check the case of a letter so it can be handled separately. |
| `% 26` | Wraps the shift around the alphabet (e.g., Z shifted by 1 becomes A). |
| `65` and `97` | ASCII values of `A` and `a`, used as the starting point for each case. |
| `input()` / `print()` | Take user input and display results. |

## 8. Sample Input and Output

**Test 1: Encryption**

```
1. Encryption
2. Decryption
Enter your choice: 1
Enter the key: 3
Enter plaintext: Hello, World!
Ciphertext: Khoor, Zruog!
```

**Test 2: Decryption**

```
1. Encryption
2. Decryption
Enter your choice: 2
Enter the key: 3
Enter ciphertext: Khoor, Zruog!
Plaintext: Hello, World!
```

**Test 3: Wrap-around**

```
1. Encryption
2. Decryption
Enter your choice: 1
Enter the key: 5
Enter plaintext: xyz XYZ
Ciphertext: cde CDE
```

**Test 4: Invalid choice**

```
1. Encryption
2. Decryption
Enter your choice: 3
Enter the key: 4
Invalid choice!
```

## 9. Result

The program successfully encrypted plaintext into ciphertext and decrypted it back to the original message using the same key. Uppercase and lowercase letters were handled correctly, and non-alphabetic characters such as spaces, digits, and punctuation remained unchanged.

## 10. Discussion

The program demonstrates how modular arithmetic can be used to implement a simple substitution cipher. The modulo operation ensures letters wrap around the alphabet. Negative or very large keys also work correctly because of the `% 26` operation. However, the program does not validate that inputs are integers, so entering text instead of a number for the choice or key will raise an error.

## 11. Limitations

- Only 25 possible keys, so it is easily broken by brute force.
- Vulnerable to frequency analysis, since letter patterns are preserved.
- Handles only English alphabets.
- Not suitable for protecting real data.

## 12. Conclusion

The Caesar cipher was implemented in Python with working encryption and decryption. The lab provided an understanding of basic cryptographic concepts such as keys, plaintext, ciphertext, and substitution. Although it is insecure by modern standards, it serves as a good foundation for studying more advanced algorithms such as AES and RSA.

