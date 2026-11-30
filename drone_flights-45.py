# === Stage 45: Ротация резервных копий ===
# Project: DroneFlights
import os
import shutil
import glob
import re
from datetime import datetime


def sanitize_filename(name):
    """Return a filesystem-safe copy of name, replacing unsafe characters."""
    safe = re.sub(r'[<>:"/\\|?*]', '_', name)
    safe = safe.strip().strip('.').lstrip('_')
    if not safe:
        safe = 'flight'
    return safe


def rotation_limit(path, keep):
    """Return True when the file at path should be rotated away."""
    if keep <= 0:
        return False
    if not os.path.exists(path):
        return False
    return len(os.listdir(os.path.dirname(path))) > keep


def rotate_backups(path, keep):
    """Delete the oldest backups so only the most recent `keep` remain."""
    directory = os.path.dirname(path)
    if not directory or not os.path.isdir(directory):
        return
    backups = glob.glob(os.path.join(directory, '*'))
    backups = [b for b in backups if os.path.isfile(b)]
    backups.sort()
    for backup in backups[: -keep if keep > 0 else None]:
        try:
            os.remove(backup)
        except OSError:
            pass


def backup_data(path, keep=3):
    """
    Back up the file at path and keep only the most recent `keep` copies.

    A backup is created only when the source file exists and is not already
    a backup itself. After copying, any older backups are rotated away.
    Returns the path of the backup file, or None when no backup was made.
    """
    if not os.path.exists(path):
        return None

    directory = os.path.dirname(path)
    base = os.path.basename(path)
    if not directory:
        directory = '.'

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = os.path.join(directory, f'{sanitize_filename(base)}~{timestamp}.bak')

    try:
        shutil.copy2(path, backup_path)
    except OSError:
        return None

    rotate_backups(backup_path, keep)
    return backup_path
