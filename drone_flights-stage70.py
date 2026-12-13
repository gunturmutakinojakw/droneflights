# === Stage 70: Роли доступа ===
# Project: DroneFlights
# permissions.py - Role-based access control for DroneFlights flight journal.
# Defines simple roles (reader, editor) and enforces permissions before
# any data mutation is attempted.

# Role identifiers.
READER = "reader"
EDITOR = "editor"

# Permission flags.
READ = "read"
WRITE = "write"


class PermissionDenied(Exception):
    """Raised when a user lacks the required permission for an action."""


class User:
    """Represents a user with a fixed role and a set of granted permissions."""

    def __init__(self, name, role):
        self.name = name
        self.role = role
        self._permissions = set()
        self._authorize_by_role()

    def _authorize_by_role(self):
        if self.role == READER:
            self._permissions.add(READ)
        elif self.role == EDITOR:
            self._permissions.add(READ)
            self._permissions.add(WRITE)

    def has_permission(self, required):
        """Return True if the user holds the required permission."""
        return required in self._permissions

    def can_read(self):
        return self.has_permission(READ)

    def can_write(self):
        return self.has_permission(WRITE)

    def __repr__(self):
        return "User(name=%r, role=%r)" % (self.name, self.role)


def require_read(user, action):
    """Guard for read operations; raises PermissionDenied if not allowed."""
    if not user.can_read():
        raise PermissionDenied(
            "%s cannot %s: read permission required." % (user.name, action))
    return True


def require_write(user, action):
    """Guard for write operations; raises PermissionDenied if not allowed."""
    if not user.can_write():
        raise PermissionDenied(
            "%s cannot %s: write permission required." % (user.name, action))
    return True
