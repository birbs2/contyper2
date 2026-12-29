from PyQt6.QtCore import Qt, QUrl
from PyQt6.QtGui import QIcon, QPixmap, QDesktopServices
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QPushButton, QApplication
from importlib.metadata import version

from contyper.gui.util import CTWindow
from contyper.core.config import config as cf


class AboutCT(CTWindow):
    def __init__(self):
        super().__init__("About Ct2")

    def init_ui(self):
        self.setStyleSheet("QLabel { qproperty-alignment: AlignCenter; }")
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        image_label = QLabel()
        image_pixels = QPixmap(str(cf.joinpath("assets", "logo.png")))
        image_label.setPixmap(image_pixels.scaledToWidth(
            100, Qt.TransformationMode.SmoothTransformation
        ))
        layout.addWidget(image_label)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setObjectName("aboutLine")
        layout.addWidget(line)

        about_title = QLabel("Contyper 2")
        about_title.setObjectName("aboutTitle")
        layout.addWidget(about_title)

        layout.addWidget(QLabel("Thank you for using Contyper 2!<br>-- birbs"))

        links_label = QLabel("<a href=https://github.com/birbs2/contyper2>Github</a> | <a href=https://github.com/birbs2/contyper2/issues/new>Report an Issue</a> | <a href=action:aboutQt>About Qt</a>")
        links_label.setOpenExternalLinks(False)
        links_label.linkActivated.connect(self.on_link_click)
        layout.addWidget(links_label)

        info_label = QLabel(f"ct2 version {cf.version}")
        info_label.setObjectName("aboutInfoLabel")
        layout.addWidget(info_label)

        self.setCentralWidget(widget)
        self.setFixedSize(self.sizeHint())

    def on_link_click(self, href: str):
        if href == "action:aboutQt":
            QApplication.aboutQt()
        else:
            QDesktopServices.openUrl(QUrl(href))