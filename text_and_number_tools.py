
"""Text and number tools: sentence analysis and primality check."""

import math


def count_words(sentence: str) -> int:
    """Return the number of whitespace-separated words in a sentence."""
    return len(sentence.split())


def find_longest_word(sentence: str) -> str:
    """Return the longest word in a sentence, stripping outer punctuation."""
    words = [word.strip(".,!?;:\"'()[]{}") for word in sentence.split()]
    non_empty = [word for word in words if word]
    if not non_empty:
        return ""
    return max(non_empty, key=len)


def reverse_sentence(sentence: str) -> str:
    """Return the sentence with its characters reversed."""
    return sentence[::-1]


def is_prime(number: int) -> bool:
    """Return True if number is a prime integer, otherwise False."""
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    limit = math.isqrt(number)
    for divisor in range(3, limit + 1, 2):
        if number % divisor == 0:
            return False
    return True


def read_integer(prompt: str) -> int:
    """Prompt the user until a valid integer is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number (integer).")


def print_results(
    word_count: int,
    longest_word: str,
    reversed_text: str,
    number: int,
    prime_status: bool,
) -> None:
    """Print clearly labelled results to the terminal."""
    print("\n--- Results ---")
    print(f"Word count:    {word_count}")
    print(f"Longest word:  {longest_word if longest_word else 'None'}")
    print(f"Reversed text: {reversed_text}")
    print(f"Prime check:   {number} is {'prime' if prime_status else 'not prime'}")


def main() -> None:
    """Run the interactive text and number tools workflow."""
    sentence = input("Enter a sentence: ").strip()
    number = read_integer("Enter a number to check if it is prime: ")

    word_count = count_words(sentence)
    longest_word = find_longest_word(sentence)
    reversed_text = reverse_sentence(sentence)
    prime_status = is_prime(number)

    print_results(word_count, longest_word, reversed_text, number, prime_status)


if __name__ == "__main__":
    main()
