
from .user import User


class Admin(User):
    def __init__(self, user_id, name, email, permissions=None):
        super().__init__(user_id, name, email)
        self.permissions = permissions or []

    @property
    def permissions(self):
        return self._permissions.copy()

    @permissions.setter
    def permissions(self, value):
        if not isinstance(value, list):
            raise ValueError("Permissions must be a list.")
        self._permissions = value.copy()

    def manage_reports(self, reports):
        return reports

    def to_dict(self):
        data = super().to_dict()
        data["permissions"] = self.permissions
        return data
