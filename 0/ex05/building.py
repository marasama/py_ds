import sys


def count_character(s: str) -> None:
    """Count and print upper, lower, punctuation, space, and digit totals."""
    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    upper = sum(1 for c in s if c.isupper())
    lower = sum(1 for c in s if c.islower())
    digit = sum(1 for c in s if c.isdigit())
    punct = sum(1 for c in s if c in punctuation)
    spaces = sum(1 for c in s if c.isspace())

    print(f"The text contains {len(s)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punct} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digit} digits")


def main() -> None:
    """Parse CLI argument or read stdin and display character counts."""
    try:
        assert len(sys.argv) <= 2, "more than one argument is provided"
        if len(sys.argv) == 1 or sys.argv[1] == "":
            print("What is the text to count?")
            s = sys.stdin.readline()
        else:
            s = sys.argv[1]
        count_character(s)
    except AssertionError as err:
        print(f"AssertionError: {err}")
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
