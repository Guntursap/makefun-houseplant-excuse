"""Print a houseplant's one-sentence excuse for dying during a vacation."""


def excuse() -> str:
    """Return the plant's petty, wounded, absurdly dignified excuse."""
    return (
        "I survived two weeks without water just fine, thank you; I resigned "
        "the moment you came home tanned and called a souvenir succulent "
        "'just a little friend.'"
    )


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
