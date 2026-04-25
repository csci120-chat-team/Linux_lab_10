import sys

# 1. Get the shift amount from command line arguments
# sys.argv[0] is the filename, sys.argv[1] is the shift number
if len(sys.argv) < 2:
    exit()

shift = int(sys.argv[1])
full_text = ""

# 2. Read from Stdin (the keyboard or a redirected file)
for line in sys.stdin:
    for char in line:
        if char.isalpha():
            # Normalize to 0-25, shift, wrap with modulo, convert back to ASCII
            # We use .upper() because the assignment requires uppercase output
            char = char.upper()
            encoded_char = chr(((ord(char) - ord('A') + shift) % 26) + ord('A'))
            full_text += encoded_char

# 3. Print in blocks of five, ten blocks per line (50 characters per line)
char_count = 0
for i in range(len(full_text)):
    print(full_text[i], end="")
    char_count += 1
    
    # After every 5 characters, add a space
    if char_count % 5 == 0:
        # After 10 blocks (50 chars), start a new line; otherwise, just a space
        if char_count % 50 == 0:
            print()
        else:
            # Check to make sure we don't add a trailing space at the very end of the text
            if i != len(full_text) - 1:
                print(" ", end="")

# Final newline if the text didn't end exactly on a 50-char boundary
if char_count % 50 != 0:
    print()
