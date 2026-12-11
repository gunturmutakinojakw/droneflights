# === Stage 64: Алиасы команд ===
# Project: DroneFlights
# Stage 64/88: Command aliases and user shortcuts for DroneFlights CLI.
# Each alias maps a short keyword to a canonical command verb.
ALIASES = {
    "add":  "add_flight",
    "a":    "add_flight",
    "log":  "add_flight",
    "l":    "add_flight",
    "rec":  "add_flight",
    "view": "list_flights",
    "v":    "list_flights",
    "ls":   "list_flights",
    "show": "list_flights",
    "list": "list_flights",
    "battery": "list_batteries",
    "bat":   "list_batteries",
    "b":     "list_batteries",
    "places": "list_places",
    "p":     "list_places",
    "restrictions": "list_restrictions",
    "r":     "list_restrictions",
    "del":   "delete_flight",
    "rm":    "delete_flight",
    "delete":"delete_flight",
    "d":     "delete_flight",
    "quit":  "exit",
    "q":     "exit",
    "exit":  "exit",
}

# User-defined custom shortcuts, keyed by alias, value is the command verb.
CUSTOM_ALIASES = {}


def register_alias(alias, command):
    """Register or overwrite a command alias for the CLI dispatcher."""
    if alias in ("quit", "q", "exit"):
        raise ValueError("Reserved aliases cannot be overridden.")
    if not alias or not command:
        raise ValueError("Alias and command are required and non-empty.")
    CUSTOM_ALIASES[alias] = command


def resolve_command(verb):
    """Resolve a possibly aliased verb to a canonical command name.

    Returns the canonical command, or the original verb if not aliased.
    """
    return CUSTOM_ALIASES.get(verb, verb)


def has_alias(verb):
    """Return True if the given verb is a registered alias."""
    return verb in CUSTOM_ALIASES


def clear_aliases():
    """Remove all user-defined aliases."""
    CUSTOM_ALIASES.clear()
