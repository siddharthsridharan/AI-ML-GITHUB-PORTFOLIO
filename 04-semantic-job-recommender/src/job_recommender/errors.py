"""Errors that the API turns into clear messages."""


class JobError(Exception):
    """Base error with the HTTP status the API should return."""

    status_code = 400


class InvalidRequestError(JobError):
    """The input cannot be used."""

    status_code = 422


class NotFoundError(JobError):
    """The job does not exist."""

    status_code = 404
