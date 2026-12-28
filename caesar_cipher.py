
def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        elif char.islower():
            result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("===== CAESAR CIPHER =====")
print("1. Encrypt Message")
print("2. Decrypt Message")

choice = input("Enter your choice (1 or 2): ")

message = input("Enter your message: ")

try:
    shift = int(input("Enter shift value: "))

    # Normalize the shift to the alphabet range
    shift %= 26

    if choice == "1":
        encrypted_message = encrypt(message, shift)
        print("Encrypted Message:", encrypted_message)

    elif choice == "2":
        decrypted_message = decrypt(message, shift)
        print("Decrypted Message:", decrypted_message)

    else:
        print("Invalid choice! Please select 1 or 2.")

except ValueError:
    print("Invalid shift! Please enter a number.")
