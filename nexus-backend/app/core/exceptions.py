class NexusError(Exception):
    pass


class EmailAlreadyExistsError(NexusError):
    pass


class InvalidCredentialsError(NexusError):
    pass


class InactiveUserError(NexusError):
    pass