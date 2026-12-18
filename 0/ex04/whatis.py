import sys


def main() -> None:
    """Check if the single integer CLI argument is even or odd."""
    try:
        if len(sys.argv) == 1:
            return
        assert len(sys.argv) == 2, "more than one argument is provided"
        try:
            num = int(sys.argv[1])
        except ValueError:
            raise AssertionError("argument is not an integer")

        if num % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
    except AssertionError as err:
        print(f"AssertionError: {err}")


if __name__ == "__main__":
    main()
