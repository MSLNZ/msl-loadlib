from msl.loadlib import Server32


class UnexpectedError(Server32):
    def __init__(self, host: str, port: int, **kwargs: str) -> None:  # pyrefly: ignore[missing-super-call]  # noqa: ARG002
        _ = 1 / 0  # pyrefly: ignore[division-by-zero]  # ty: ignore[division-by-zero]
