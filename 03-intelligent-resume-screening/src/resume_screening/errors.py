"""Errors that the API turns into clear messages."""


class ScreeningError(Exception):
    """The input cannot be used."""

    status_code = 422
