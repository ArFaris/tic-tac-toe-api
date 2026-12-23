from uuid import uuid4, UUID

class User:
    def __init__(self, uuid: UUID | None, login: str, password_hash: str) -> None:
        self.uuid = uuid if uuid is not None else uuid4()
        self.login = login
        self.password_hash = password_hash
