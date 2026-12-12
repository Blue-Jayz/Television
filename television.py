class Television:
    """
    A class representing a television with power, volume, and channel controls.
    """
    MIN_VOLUME = 0
    MAX_VOLUME = 100
    MIN_CHANNEL = 0
    MAX_CHANNEL = 5

    def __init__(self):
        """
        Sets default values of the Television with default off,
        unmuted, min volume, and min channel.
        """
        self.__status = False
        self.__muted = False
        self.__volume = self.MIN_VOLUME
        self.__channel = self.MIN_CHANNEL

    def power(self):
        """Switches between on and off."""
        self.__status = not self.__status

    def mute(self):
        """Switches between mute and unmute if the television is on."""
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self):
        """Increases the television channel by one wrapping back to MIN_CHANNEL when reaches MAX_CHANNEL."""
        if self.__status:
            self.__channel += 1
            if self.__channel > self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL

    def channel_down(self):
        """Decreases the television channel by one wrapping back to MAX_CHANNEL when reaches MIN_CHANNEL."""
        if self.__status:
            self.__channel -= 1
            if self.__channel < self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL

    def volume_up(self):
        """Increases the television volume by one and unmutes stops at MAX_VOLUME."""
        if self.__status:
            self.__muted = False
            self.__volume += 5
            if self.__volume > self.MAX_VOLUME:
                self.__volume = self.MAX_VOLUME

    def volume_down(self):
        """Decreases the volume by one and unmutes stops at MIN_VOLUME."""
        if self.__status:
            self.__muted = False
            self.__volume -= 5
            if self.__volume < self.MIN_VOLUME:
                self.__volume = self.MIN_VOLUME

    def jump_to_channel(self, channel):
        """
        Jumps directly to the specified channel if the TV is on.
        Raises a ValueError if channel value doesn't exist.
        """
        if not self.__status:
            return

        if self.MIN_CHANNEL <= channel <= self.MAX_CHANNEL:
            self.__channel = channel
        else:
            raise ValueError(f"Channel has to be between {self.MIN_CHANNEL} and {self.MAX_CHANNEL}.")

    def get_status(self):
        """Returns TV on or off."""
        return self.__status

    def get_muted(self):
        """Returns whether or not the television is muted."""
        return self.__muted

    def get_volume(self):
        """Returns what the volume level also considers if muted."""
        return 0 if self.__muted else self.__volume

    def get_channel(self):
        """Returns the current channel."""
        return self.__channel

    def __str__(self):
        """Returns the television status."""
        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.get_volume()}'