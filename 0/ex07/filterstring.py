import sys


def filter_words(function, words: list[str]) -> list[str]:
    """Return a list of words satisfying the given predicate function."""
    return [word for word in words if function(word)]


def main() -> None:
    """Filter words from string S whose length is greater than integer N."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        text = sys.argv[1]
        assert all(c.isalnum() or c == " " for c in text), (
            "the arguments are bad"
        )
        try:
            min_len = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")

        result = filter_words(lambda word: len(word) > min_len, text.split())
        print(result)
    except AssertionError as err:
        print(f"AssertionError: {err}")


if __name__ == "__main__":
    main()
