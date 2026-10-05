import os


def decrypt_message():
    """Decrypt the message from message.csv using Caesar Cipher with shift 11"""
    # File paths
    INPUT_FILE = "message.csv"
    OUTPUT_FILE = "decrypted_file.csv"

    # Check if input file exists
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} not found in the current directory.")
        return

    # Read the encrypted message
    with open(INPUT_FILE, 'r') as file:
        encrypted_lines = file.readlines()

    # Display original content
    print("\nOriginal Encrypted Content:")
    for line in encrypted_lines:
        print(line.strip())

    # Get shift value (should be 11)
    while True:
        try:
            shift = int(input("\nEnter the shift value (should be 11): "))
            if shift == 11:
                break
            else:
                print("Error: The shift value must be 11. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    # Define the alphabet with space added after 'z'
    original_alpha = "abcdefghijklmnopqrstuvwxyz "
    decrypted_lines = []

    # Decrypt each line
    for line in encrypted_lines:
        decrypted_line = ""
        for char in line.lower():
            if char in ['!', ',', '.', '?']:  # Special characters to leave unchanged
                decrypted_line += char
            elif char in original_alpha:
                # Find original position
                original_pos = original_alpha.index(char)
                # Calculate decrypted position (with wrap-around)
                decrypted_pos = (original_pos - shift) % len(original_alpha)
                decrypted_line += original_alpha[decrypted_pos]
            else:
                decrypted_line += char  # Leave other characters unchanged
        decrypted_lines.append(decrypted_line)

    # Write decrypted content to file
    with open(OUTPUT_FILE, 'w') as file:
        for line in decrypted_lines:
            file.write(line)

    # Display decrypted content
    print("\nDecrypted Content:")
    for line in decrypted_lines:
        print(line.strip())

    print(f"\nDecryption complete. Results saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    decrypt_message()
