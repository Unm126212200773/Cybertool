def hide_message(cover_text, secret_message, key):
    """
    Hides a secret message within a cover text by replacing words at positions determined by the key.

    Args:
    cover_text (str): The original text (story or paragraph) to hide the message in.
    secret_message (str): The message to hide.
    key (int): The interval for replacing words (e.g., every 3rd word).

    Returns:
    str: The steganographic text with the secret message embedded.
    """
    if key < 1:
        raise ValueError("Key must be a positive integer.")

    cover_words = cover_text.split()
    secret_words = (secret_message + " END").split()

    steg_words = cover_words[:]
    for i in range(len(secret_words)):
        pos = (i + 1) * key - 1
        if pos < len(steg_words):
            steg_words[pos] = secret_words[i]

    return ' '.join(steg_words)


def reveal_message(steg_text, key):
    """
    Reveals the hidden message from a steganographic text using the key.

    Args:
    steg_text (str): The text containing the hidden message.
    key (int): The interval used for hiding (e.g., every 3rd word).

    Returns:
    str: The extracted hidden message.
    """
    if key < 1:
        raise ValueError("Key must be a positive integer.")

    words = steg_text.split()
    hidden_words = []

    for i in range(key - 1, len(words), key):
        word = words[i]
        if word == "END":
            break
        hidden_words.append(word)

    return ' '.join(hidden_words)


# Example usage
if __name__ == "__main__":
    cover_text = "The quick brown fox jumps over the lazy dog. This is a sample story for demonstration purposes."

    # Get user input for secret message and key
    secret_message = input("Enter the secret message to hide: ")
    while True:
        try:
            key = int(input("Enter the key (positive integer, e.g., 3 for every 3rd word): "))
            if key < 1:
                raise ValueError
            break
        except ValueError:
            print("Invalid key. Please enter a positive integer.")

    print("\nOriginal Cover Text:")
    print(cover_text)
    print("\nSecret Message:")
    print(secret_message)
    print(f"\nKey: {key}")

    # Hide the message
    steg_text = hide_message(cover_text, secret_message, key)
    print("\nSteganographic Text:")
    print(steg_text)

    # Reveal the message
    revealed_message = reveal_message(steg_text, key)
    print("\nRevealed Message:")
    print(revealed_message)
