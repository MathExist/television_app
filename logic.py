from PyQt6.QtGui import QPixmap
from gui import Ui_MainWindow
from PyQt6.QtWidgets import *
from gui import *
from television import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.tv = Television()
        self.update_screen()

        self.power_button.clicked.connect(self.on_power)
        self.mute_button.clicked.connect(self.on_mute)
        self.volume_up_button.clicked.connect(self.on_volume_up)
        self.volume_down_button.clicked.connect(self.on_volume_down)
        self.channel_up_button.clicked.connect(self.on_channel_up)
        self.channel_down_button.clicked.connect(self.on_channel_down)
        self.volume_slider.valueChanged.connect(self.on_slider)

    def on_power(self):
        self.tv.power()
        self.update_screen()
    
    def on_mute(self):
        self.tv.mute()
        self.update_screen()
    
    def on_volume_up(self):
        self.tv.volume_up()
        self.update_screen()
    
    def on_volume_down(self):
        self.tv.volume_down()
        self.update_screen()
    
    def on_channel_up(self):
        self.tv.channel_up()
        self.update_screen()
    
    def on_channel_down(self):
        self.tv.channel_down()
        self.update_screen()
    
    def on_slider(self, value):
        # logic (not done)
        self.update_screen()
    
    def update_screen(self):
        on = self.tv.get_power()

        # channel
        if on:
            self.channel_photo.setPixmap(QtGui.QPixmap(f"assets/channels/channel_{self.tv.get_channel()}.jpg"))
        else:
            self.channel_photo.setPixmap(QPixmap("assets/channels/black_image.jpg"))

        # volume
        self.volume_slider.setValue(self.tv.get_volume())

        # buttons on/off
        self.mute_button.setEnabled(on)
        self.volume_up_button.setEnabled(on)
        self.volume_down_button.setEnabled(on)
        self.channel_up_button.setEnabled(on)
        self.channel_down_button.setEnabled(on)
        self.volume_slider.setEnabled(on)