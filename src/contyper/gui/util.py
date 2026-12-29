from PyQt6.QtGui import QIcon, QShortcut, QKeySequence, QAction
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMainWindow, QWidget, QMenu, QTextEdit, QLabel, QPushButton, QTabBar

from src.contyper.core.config import config as cf

text_widgets = (QLabel, QTextEdit, QAction, QPushButton, QTabBar)

class CTWindow(QMainWindow):
    def __init__(self, name="Contyper Window"):
        super().__init__()
        self.zoom_in = QShortcut(QKeySequence("Ctrl+="), self)
        self.zoom_in.activated.connect(self.on_zoom_in)
        self.zoom_out = QShortcut(QKeySequence.StandardKey.ZoomOut, self)
        self.zoom_out.activated.connect(self.on_zoom_out)
        self.setWindowIcon(QIcon(str(cf.joinpath("assets", "logo.png"))))
        self.setWindowTitle(name)

        self.setWindowFlags(
            Qt.WindowType.Window
            | Qt.WindowType.WindowTitleHint
            | Qt.WindowType.WindowCloseButtonHint
        )

    def closeEvent(self, a0):
        a0.ignore()
        self.hide()

    def show(self):
        self.init_ui()
        self.raise_()
        self.activateWindow()
        super().show()

    def init_ui(self):
        """
        regenerates the ui of a window
        """
        pass

    def on_zoom_in(self):
        for widget in self.findChildren(text_widgets):
            try:
                size = widget.font().pointSize()
                print(size)
                widget.setStyleSheet(f"font-size: {size + 1}pt;")
            except AttributeError:
                pass

    def on_zoom_out(self):
        for widget in self.findChildren(text_widgets):
            try:
                size = widget.font().pointSize()
                widget.setStyleSheet(f"font-size: {size - 1}pt;")
                print(widget.text(), size)
            except AttributeError:
                pass
        print("done!")

class CTWidget(QWidget):
    def __init__(self):
        """
        a CTWidget object should be the only thing reading from the .ini file,
        which should only occur in the __init__ method.
        """
        super().__init__()

    def init_ui(self):
        """
        regenerates the ui of a widget
        """
        pass

class CTMenu(QMenu):
    def mouseReleaseEvent(self, a0):
        action = self.activeAction()
        if action and action.isCheckable() and action.isEnabled():
            action.trigger()
            a0.accept()
        else:
            super().mouseReleaseEvent(a0)