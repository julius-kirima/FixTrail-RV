
import re


class User:
    def __init__(self, user_id, name, email):
        self._user_id = user_id
        self.name = name
        self.email = email

    @property
    def user_id(self):
        return self._user_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z]{2,})+$"

        if not isinstance(value, str) or not re.fullmatch(pattern, value.strip()):
            raise ValueError("Enter a valid email address.")

        self._email = value.strip()

    @property
    def role(self):
        return self.__class__.__name__.lower()

    def login(self):
        return f"{self.name} logged in."

    def update_profile(self, name=None, email=None):
        if name is not None:
            self.name = name
        if email is not None:
            self.email = email

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email
        }
