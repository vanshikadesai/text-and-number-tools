# Text and Number Tools

A single-file Python script that reports word count, longest word, and reversed text for a sentence, and checks whether a given integer is prime.

## Requirements

- Python 3.8 or higher (uses standard library only; no external packages required)

## How to Run

1. Clone or download the repository and open a terminal in the project folder.
2. Run the script:

```bash
python text_and_number_tools.py
```

3. Follow the prompts to enter a sentence and an integer.

## Decisions Made

- **Character reversal:** Reverses the sentence string directly (`[::-1]`) so the entire string is mirrored.
- **Punctuation handling:** Strips common outer punctuation when finding the longest word so `word.` is evaluated as `word`.
- **Input guardrails:** Re-prompts if a non-integer is entered for the primality check.
