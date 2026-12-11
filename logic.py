from PyQt6.QtGui import QPixmap
from gui import Ui_MainWindow
from PyQt6.QtWidgets import QMainWindow
from television import Television

class Logic(QMainWindow, Ui_MainWindow):
    """
    Function storing the logic that connects the television GUI controls to the television class.
    """

    def __init__(self) -> None:
        """
        Initialize the television's default settings and connect each button to its function action.
        """
        super().__init__()
        self.setupUi(self)

        self.tv: Television = Television()
        self.update_screen()

        self.power_button.clicked.connect(self.on_power)
        self.mute_button.clicked.connect(self.on_mute)
        self.volume_up_button.clicked.connect(self.on_volume_up)
        self.volume_down_button.clicked.connect(self.on_volume_down)
        self.channel_up_button.clicked.connect(self.on_channel_up)
        self.channel_down_button.clicked.connect(self.on_channel_down)

    def on_power(self) -> None:
        """
        Turns the power on/off using the television class and refreshes the interface.
        """
        self.tv.power()
        self.update_screen()

    def on_mute(self) -> None:
        """
        Mutes/unmutes the television using the television class and refreshes the interface.
        """
        self.tv.mute()
        self.update_screen()

    def on_volume_up(self) -> None:
        """
        Increases the television volume using the television class and refreshes the interface.
        """
        self.tv.volume_up()
        self.update_screen()

    def on_volume_down(self) -> None:
        """
        Decrease the television volume using the television class and refreshes the interface.
        """
        self.tv.volume_down()
        self.update_screen()

    def on_channel_up(self) -> None:
        """
        Increase the television channel using the television class and refreshes the interface.
        """
        self.tv.channel_up()
        self.update_screen()

    def on_channel_down(self) -> None:
        """
        Decrease the television channel using the television class and refreshes the interface.
        """
        self.tv.channel_down()
        self.update_screen()

    def update_screen(self) -> None:
        """
        Update the channel display, volume slider, and button states.
        """
        on: bool = self.tv.get_power()

        # channel
        if on:
            self.channel_photo.setPixmap(QPixmap(f"assets/channels/channel_{self.tv.get_channel()}.jpg"))
        else:
            self.channel_photo.setPixmap(QPixmap("assets/channels/black_image.jpg"))

        # buttons on/off
        self.mute_button.setEnabled(on)
        self.volume_up_button.setEnabled(on)
        self.volume_down_button.setEnabled(on)
        self.channel_up_button.setEnabled(on)
        self.channel_down_button.setEnabled(on)
        self.volume_slider.setEnabled(on)

        # volume slider
        self.volume_slider.setValue(self.tv.get_volume())
        if self.tv.get_mute():
            self.volume_slider.setEnabled(False)