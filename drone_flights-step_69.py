# === Stage 69: Профили пользователей ===
# Project: DroneFlights
class UserProfile:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.is_active = False

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def __repr__(self):
        return f"UserProfile(id={self.user_id}, name={self.name}, active={self.is_active})"


class ProfileRegistry:
    def __init__(self):
        self._profiles = {}
        self._active_id = None

    def add_profile(self, profile):
        self._profiles[profile.user_id] = profile
        if self._active_id is None:
            self._active_id = profile.user_id

    def get_profile(self, user_id):
        return self._profiles.get(user_id)

    def set_active(self, user_id):
        if user_id not in self._profiles:
            return False
        for profile in self._profiles.values():
            profile.deactivate()
        self._profiles[user_id].activate()
        self._active_id = user_id
        return True

    def active_profile(self):
        if self._active_id is None:
            return None
        return self._profiles.get(self._active_id)

    def list_profiles(self):
        return list(self._profiles.values())

    def __len__(self):
        return len(self._profiles)
