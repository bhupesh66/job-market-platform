"""Errors the collector can raise."""


class JobTechError(Exception):
    """Something went wrong when calling the JobTech API."""


class JobTechTemporaryError(JobTechError):
    """A problem that may go away, so trying again makes sense."""


class JobTechRequestError(JobTechError):
    """Our request or the answer is wrong, so trying again will not help."""
