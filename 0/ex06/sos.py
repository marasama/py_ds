import sys


def encode_morse(s: str) -> str:
    """Encode an alphanumeric and space string into Morse code."""
    nested_morse = {
        " ": "/",
        "A": ".-",
        "B": "-...",
        "C": "-.-.",
        "D": "-..",
        "E": ".",
        "F": "..-.",
        "G": "--.",
        "H": "....",
        "I": "..",
        "J": ".---",
        "K": "-.-",
        "L": ".-..",
        "M": "--",
        "N": "-.",
        "O": "---",
        "P": ".--.",
        "Q": "--.-",
        "R": ".-.",
        "S": "...",
        "T": "-",
        "U": "..-",
        "V": "...-",
        "W": ".--",
        "X": "-..-",
        "Y": "-.--",
        "Z": "--..",
        "0": "-----",
        "1": ".----",
        "2": "..---",
        "3": "...--",
        "4": "....-",
        "5": ".....",
        "6": "-....",
        "7": "--...",
        "8": "---..",
        "9": "----.",
    }

    assert all(c.upper() in nested_morse for c in s), "the arguments are bad"
    return " ".join(nested_morse[c.upper()] for c in s)


def main() -> None:
    """Validate CLI argument and print its Morse code representation."""
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        print(encode_morse(sys.argv[1]))
    except AssertionError as err:
        print(f"AssertionError: {err}")


if __name__ == "__main__":
    main()
