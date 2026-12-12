from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QWidget
from tv_remote import Ui_Remote
from tv_screen import Ui_Screen
from television import Television


class TvWindow(QWidget, Ui_Screen):
    """Loads the TV visual design."""

    def __init__(self) -> None:
        """Sets up the television screen window."""
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(600, 400) #makes it so it can't be resized


class Logic(QWidget, Ui_Remote):
    """The controller class for the television and remote logic."""

    def __init__(self) -> None:
        """Sets up the remote UI, TV window, channels, and button connections."""
        super().__init__()
        #sets up the remote ui
        self.setupUi(self)
        self.setFixedSize(250, 400) #makes it so it can't be resized

        #starts tv logic and the second ui window
        self.tv = Television()
        self.tv_window = TvWindow()

        #matches each of the channel numbers to its image
        self.channels = [
            'images/ESPN.png',
            'images/FOX.png',
            'images/HBO.png',
            'images/M-TV.png',
            'images/NBC.png',
            'images/Nickelodeon.png',
        ]

        #matches up the progress bar's range to the tv volume limits
        self.tv_window.volumeBar.setMinimum(self.tv.MIN_VOLUME)
        self.tv_window.volumeBar.setMaximum(self.tv.MAX_VOLUME)
        self.tv_window.volumeBar.setValue(self.tv.get_volume())

        #timer to hide the feedback and the volume bar after 2 seconds
        self.feedback_timer = QTimer(self)
        self.feedback_timer.setSingleShot(True)
        self.feedback_timer.timeout.connect(lambda: self.hide_feedback())

        #hides the feedback label and volume bar on startup
        self.tv_window.feedbackLabel.hide()
        self.tv_window.volumeBar.hide()
        self.errorLabel.setText('')

        #connects buttons using object names from tv_remote.py
        self.powerButton.clicked.connect(lambda: self.toggle_power())
        self.muteButton.clicked.connect(lambda: self.toggle_mute())
        self.volumeUpButton.clicked.connect(lambda: self.vol_up())
        self.volumeDownButton.clicked.connect(lambda: self.vol_down())
        self.channelUpButton.clicked.connect(lambda: self.ch_up())
        self.channelDownButton.clicked.connect(lambda: self.ch_down())
        self.jumpButton.clicked.connect(lambda: self.jump_channel())

        self.update_screen()

    def toggle_power(self):
        """Turns on/off the television and updates the screen"""
        self.tv.power()
        self.errorLabel.setText('')
        self.update_screen()
        if self.tv.get_status():
            self.show_feedback(f'Ch {self.tv.get_channel()}')

    def toggle_mute(self):
        """Toggles the mute and shows the updated volume bar"""
        self.tv.mute()
        if self.tv.get_muted():
            self.show_feedback('Muted', show_bar=True)
        else:
            self.show_feedback(f'Vol {self.tv.get_volume()}', show_bar=True)

    def vol_up(self):
        """Increases the volume and shows the volume bar"""
        self.tv.volume_up()
        self.show_feedback(f'Vol {self.tv.get_volume()}', show_bar=True)

    def vol_down(self):
        """Decreases the volume and shows the volume bar"""
        self.tv.volume_down()
        self.show_feedback(f'Vol {self.tv.get_volume()}', show_bar=True)

    def ch_up(self):
        """Goes up one channel and updates the image on the screen"""
        self.tv.channel_up()
        self.update_screen()
        self.show_feedback(f'Ch {self.tv.get_channel()}')

    def ch_down(self):
        """Goes down one channel and updates the image on the screen"""
        self.tv.channel_down()
        self.update_screen()
        self.show_feedback(f'Ch {self.tv.get_channel()}')

    def jump_channel(self):
        """Makes sure the input is valid and jumps to that channel"""
        #doesn't do anything if the tv is off
        if not self.tv.get_status():
            self.errorLabel.setText('Turn TV on first')
            return

        try:
            #gets the channel number, the int will fail if it's empty or isn't a number
            channel = int(self.channelInput.text().strip())
            self.tv.jump_to_channel(channel)

            #updates what's on the screen and clears the input
            self.errorLabel.setText('')
            self.channelInput.clear()
            self.update_screen()
            self.show_feedback(f'Ch {self.tv.get_channel()}')

        except ValueError:
            #this shows the invalid or input that's out of range
            self.channelInput.clear()
            self.errorLabel.setText(f'Enter {self.tv.MIN_CHANNEL}-{self.tv.MAX_CHANNEL} only')

    def update_screen(self):
        """Shows the channel's image when it's on, or a blank screen when it's off"""
        if self.tv.get_status():
            #loads up the image for the current channel
            image_path = self.channels[self.tv.get_channel()]
            pixmap = QPixmap(image_path)

            if not pixmap.isNull():
                self.tv_window.screenLabel.setPixmap(pixmap)
                self.tv_window.screenLabel.setText('')
            else:
                self.tv_window.screenLabel.clear()
                self.tv_window.screenLabel.setText('NO SIGNAL')
                self.tv_window.screenLabel.setStyleSheet('color: white; font-size: 30px;')
        else:
            #completely clears the screen and hides all the overlays when it's off
            self.tv_window.screenLabel.clear()
            self.tv_window.screenLabel.setText('')
            self.hide_feedback()

    def show_feedback(self, text, show_bar=False):
        """Flashes the channel or volume feedback on the TV for 2 seconds"""
        if self.tv.get_status():
            self.tv_window.feedbackLabel.setText(text)
            self.tv_window.feedbackLabel.show()

            if show_bar:
                self.tv_window.volumeBar.setValue(self.tv.get_volume())
                self.tv_window.volumeBar.show()
            else:
                self.tv_window.volumeBar.hide()

            self.feedback_timer.start(2000)

    def hide_feedback(self):
        """Hides the feedback text and volume bar"""
        self.feedback_timer.stop()
        self.tv_window.feedbackLabel.hide()
        self.tv_window.volumeBar.hide()