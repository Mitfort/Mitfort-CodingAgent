def cli() -> None:
    """Command line interface for Mitfort."""
    import argparse
    from importlib.metadata import version

    VERSION = version("mitfort")

    parser = argparse.ArgumentParser(description="Mitfort CLI")
    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="Specify the model to use for the agent.",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"Mitfort {VERSION}"
    )

    args = parser.parse_args()
