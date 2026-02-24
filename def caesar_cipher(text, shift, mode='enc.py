def caesar_cipher(text, shift, mode='encrypt'):
    """
    Encrypts or decrypts text using Caesar Cipher.
    - mode: 'encrypt' or 'decrypt'
    """
    result = ""
    direction = 1 if mode == 'encrypt' else -1
    shift = (shift * direction) % 26
    
    for char in text:
        if char.isupper():
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        elif char.islower():
            result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char
    return result

def main():
    while True:
        print("\n=== Caesar Cipher ===")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")
        
        choice = input("Choose (1-3): ").strip()
        
        if choice == '3':
            print("Goodbye!")
            break
        
        message = input("Enter message: ").strip()
        try:
            shift = int(input("Enter shift value (1-25): "))
            if 1 <= shift <= 25:
                if choice == '1':
                    output = caesar_cipher(message, shift, 'encrypt')
                    print(f"Encrypted: {output}")
                elif choice == '2':
                    output = caesar_cipher(message, shift, 'decrypt')
                    print(f"Decrypted: {output}")
                else:
                    print("Invalid choice.")
            else:
                print("Shift must be 1-25.")
        except ValueError:
            print("Invalid shift value. Use a number.")

if __name__ == "__main__":
    main()
