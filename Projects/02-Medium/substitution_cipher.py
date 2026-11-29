### Substitution Cipher ###

import random
import string

# ── Character set ────────────────────────────────────────────────────────────
CHARS = list(string.punctuation + string.digits + string.ascii_letters)


# ── Key generation ───────────────────────────────────────────────────────────
def build_key(seed: str) -> list[str]:
    key = CHARS.copy()
    random.seed(seed)
    random.shuffle(key)
    return key


# ── Encrypt / Decrypt ────────────────────────────────────────────────────────
def encrypt(plain_text: str, key: list[str]) -> str:
    result = ""
    for ch in plain_text:
        if ch in CHARS:
            result += key[CHARS.index(ch)]
        else:
            result += ch         
    return result


def decrypt(cipher_text: str, key: list[str]) -> str:
    result = ""
    for ch in cipher_text:
        if ch in key:
            result += CHARS[key.index(ch)]
        else:
            result += ch
    return result


# ── UI helpers ───────────────────────────────────────────────────────────────
def divider():
    print("─" * 48)


def choose_mode() -> str:
    print("\n  Substitution Cipher")
    divider()
    print("  [1] Encrypt a message")
    print("  [2] Decrypt a message")
    print("  [3] Quit")
    divider()
    while True:
        choice = input("  Choose an option (1/2/3): ").strip()
        if choice in ("1", "2", "3"):
            return choice
        print("  Invalid choice. Enter 1, 2, or 3.")


# ── Main loop ────────────────────────────────────────────────────────────────
def main():
    print("\n  Welcome to Substitution Cipher!")
    secret = input("  Enter your secret key (shared between sender & receiver): ").strip()

    if not secret:
        print("  No key entered — using default key. (Not recommended for real use.)")
        secret = "default"

    key = build_key(secret)
    print(f"  Key built from seed '{secret}'. Keep it secret!\n")

    while True:
        choice = choose_mode()

        if choice == "3":
            print("\n  Goodbye!\n")
            break

        elif choice == "1":
            divider()
            plain = input("  Enter message to encrypt:\n  > ")
            cipher = encrypt(plain, key)
            divider()
            print(f"  Original : {plain}")
            print(f"  Encrypted: {cipher}")
            divider()

        elif choice == "2":
            divider()
            cipher = input("  Enter message to decrypt:\n  > ")
            plain = decrypt(cipher, key)
            divider()
            print(f"  Encrypted: {cipher}")
            print(f"  Decrypted: {plain}")
            divider()


if __name__ == "__main__":
    main()

