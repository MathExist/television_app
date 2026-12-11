class Television:
    """Class to represent a television and control its power, mute, channel, and volume."""

    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """
        Initialize the television in the off state with minimum settings for volume and channel.
        """
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Turn the television on/off.
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Mute/unmute when the television is on.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Increase the television channel.
        Note: If the channel is already at the maximum, it goes back to the minimum channel.
        """
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel = self.__channel + 1

    def channel_down(self) -> None:
        """
        Decrease the television channel.
        Note: If the channel is already at the minimum, it goes back to the maximum channel.
        """
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel = self.__channel - 1

    def volume_up(self) -> None:
        """
        Increase the television volume.
        Note: If the television is muted, calling this method unmutes the television and increases the volume.
        """
        if self.__status:
            self.__muted = False
            if self.__volume == Television.MAX_VOLUME:
                self.__volume = Television.MAX_VOLUME
            else:
                self.__volume = self.__volume + 1

    def volume_down(self) -> None:
        """
        Decrease the television volume.
        Note: If the television is muted, calling this method unmutes the television and decreases the volume.
        """
        if self.__status:
            self.__muted = False
            if self.__volume == Television.MIN_VOLUME:
                self.__volume = Television.MIN_VOLUME
            else:
                self.__volume = self.__volume - 1

    def get_power(self) -> bool:
        """
        Returns false if the television is off and true if it's on.
        Returns:
            bool: If the television is on or off.
        """
        return self.__status

    def get_mute(self) -> bool:
        """
        Return false if the television is muted and true if it's unmuted.
        Returns:
            bool: If the television is muted or not.
        """
        return self.__muted

    def get_channel(self) -> int:
        """
        Returns the current channel of the television.
        Returns:
            int: The current channel.
        """
        return self.__channel

    def get_volume(self) -> int:
        """
        Returns the volume of the television (Will show volume without mute).
        Returns:
            int: The volume disregarding mute.
        """
        return self.__volume

    def __str__(self) -> str:
        """
        Return a description of the television state, displaying its power status, volume, and channel.
        Returns:
            str: String with the information of power status, volume, and channel.
        """
        if self.__muted:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {Television.MIN_VOLUME}'
        else:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'
