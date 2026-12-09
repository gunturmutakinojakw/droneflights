# === Stage 62: Подсказки команд ===
# Project: DroneFlights
import difflib


def suggest_command(name, candidates, cutoff=0.6):
    """Return a list of likely command names for a possibly mistyped input.

    Uses difflib to rank candidate commands by similarity to the given name.
    Only candidates scoring above the cutoff are returned, in descending
    score order. An empty list means no reasonable suggestion exists.
    """
    if not name:
        return []

    ranked = difflib.get_close_matches(name, candidates, n=None, cutoff=cutoff)
    return ranked


def suggest_flight_location(name, locations, cutoff=0.6):
    """Return likely location names for a possibly mistyped flight location.

    Reuses the same difflib-based ranking as suggest_command so behaviour is
    consistent across command names and location names.
    """
    return suggest_command(name, locations, cutoff=cutoff)


def format_suggestion(name, candidates, cutoff=0.6):
    """Return a human-readable hint line for a mistyped command.

    Shows the original name alongside the top suggestion when one is found,
    otherwise reports that no matching command could be located.
    """
    suggestions = suggest_command(name, candidates, cutoff=cutoff)
    if suggestions:
        return 'Did you mean: {}?'.format(suggestions[0])
    return "No command found matching '{}'.".format(name)
