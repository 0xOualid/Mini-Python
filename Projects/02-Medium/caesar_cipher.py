### Caesar Cipher ###

# def caesar_cipher(text, shift):
#     result = ""

#     for char in text:
#         if char.isalpha():
#             start = ord('A') if char.isupper() else ord('a')
#             shifted = (ord(char) - start + shift) % 26 + start
#             result += chr(shifted)
#         else:
#             result += char

#     return result


# message = input("Enter a word or sentence: ")
# shift = int(input("Enter shift value: "))

# encrypted = caesar_cipher(message, shift)
# print("Encrypted text:", encrypted)

# decrypted = caesar_cipher(encrypted, -shift)
# print("Decrypted text:", decrypted)

# --------------------------------------------------------------------------------------

def get_shift() -> int:
    """Prompt the user for a valid shift value (1–25)."""
    while True:
        try:
            shift = int(input("Enter cipher shift value (1 to 25): "))
            if 1 <= shift <= 25:
                return shift
            print("Shift must be between 1 and 25.")
        except ValueError:
            print("Please enter a valid number.")


def caesar(text: str, shift: int, encrypt: bool = True) -> str:
    """
    Encrypt or decrypt text using a Caesar cipher.

    Args:
        text:    The message to process.
        shift:   Number of positions to shift (1–25, or negative).
        encrypt: True to encrypt, False to decrypt.

    Returns:
        The processed string with letters shifted; non-letters unchanged.
    """
    if not encrypt:
        shift = -shift

    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26
            result.append(chr(base + shifted))
        else:
            result.append(char)

    return "".join(result)


def main():
    print("=== Caesar Cipher ===\n")

    text = input("Enter message: ")
    if not text:
        print("No message entered. Exiting...")
        return

    mode = input("Encrypt or decrypt? [e/d]: ").strip().lower()
    encrypt = mode != 'd'

    shift = get_shift()

    output = caesar(text, shift, encrypt)
    action = "Encrypted" if encrypt else "Decrypted"
    print(f"\n{action} message: {output}")

    reverse = caesar(output, shift, not encrypt)
    print(f"Verification (reversed): {reverse}")


if __name__ == "__main__":
    main()


