"""Errors that the API turns into clear messages."""


class LeadError(Exception):
    """Base error with the HTTP status the API should return."""

    status_code = 400


class InvalidRequestError(LeadError):
    """The brief or company data cannot be used."""

    status_code = 422


class NotFoundError(LeadError):
    """The run or lead does not exist."""

    status_code = 404


class ReviewError(LeadError):
    """The requested decision is not allowed."""

    status_code = 409
