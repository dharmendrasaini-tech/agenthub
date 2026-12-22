class InvalidReferenceError(Exception):
    """The request points to an agent or staff member that doesn't exist."""


class IssueNotFoundError(Exception):
    """The request points to an issue that doesn't exist."""


class ActionNotAllowedError(Exception):
    """The action is not allowed for the issue."""
