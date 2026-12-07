import os

from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QWidget
from tv_remote import Ui_Remote
from tv_screen import Ui_Screen
from television import Television

class TvWindow(QWidget, Ui_Screen):
    """Loads the TV visual design."""

    def __init__(self):
        super().__init__()
        self.setupUi(self)


class Logic(QWidget, Ui_Remote):
    """the controller class for the television and remote logic"""

    def __init__(self):
        super().__init__()
        #sets up the remote ui
        self.setupUi(self)

        #starts tv logic and the second ui window
        self.tv = Television()
        self.tv_window = TvWindow()

        #hides the feedback label on startup
        self.tv_window.feedbackLabel.hide()
        self.errorLabel.setText('')

        # connect buttons using object names from tv_remote.py
        self.powerButton.clicked.connect(lambda: self.toggle_power())
        self.muteButton.clicked.connect(lambda: self.toggle_mute())
        self.volumeUpButton.clicked.connect(lambda: self.vol_up())
        self.volumeDownButton.clicked.connect(lambda: self.vol_down())
        self.channelUpButton.clicked.connect(lambda: self.ch_up())
        self.channelUpButton.clicked.connect(lambda: self.ch_down())
        self.jumpButton.clicked.connect(lambda: self.jump_channel())

        self.update_screen()

    def toggle_power(self):
        self.tv.power()
        self.update_screen()

    def toggle_mute(self):
        self.tv.mute()

    def vol_up(self):
        self.tv.volume_up()

    def vol_down(self):
        self.tv.volume_down()

    def ch_up(self):
        self.tv.channel_up()

    def ch_down(self):
        self.tv.channel_down()

    def jump_channel(self):
        #makes sure value is in the right range while handling exceptions
        pass

    def update_screen(self):
        #turns the image on/off
        pass

    def show_feedback(self):
        #flashes feedback on the TV window
        #(need to find a timer of some kind maybe there's something in PyQt6)
        pass

    def hide_feedback(self) -> None:
        #hides the flashing feedback text
        pass