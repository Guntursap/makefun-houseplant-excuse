"""Print a houseplant's one-sentence excuse for dying during a vacation."""


def excuse() -> str:
    """Return the plant's petty, wounded, absurdly dignified excuse."""
    return (
        "Yes, I could have held on, but you came back tanned and calling "
        "that hotel cactus 'cute,' so I let go out of principle."
    )


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
