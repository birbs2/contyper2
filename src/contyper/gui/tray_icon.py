import subprocess
import sys
from typing import override

from PyQt6.QtCore import QPoint
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtWidgets import QSystemTrayIcon, QMainWindow, QDialog, QApplication

from contyper.gui.about_ct import AboutCT
from src.contyper.core.config import config as cf
from src.contyper.gui.error_window import ErrorDisplay
from src.contyper.gui.reference import Reference
from src.contyper.gui.settings import Settings
from src.contyper.gui.util import CTMenu, CTWindow


class RunAction(QAction):
    def __init__(self, parent):
        super().__init__(parent)
        self.setText("Run AHK")
        self.setCheckable(True)
        self.toggled.connect(self.clicked)
        self.proc = None
        self.trigger()

    def clicked(self, state):
        if state:
            print(cf.path.joinpath("options.ini"))
            self.proc = subprocess.Popen(
                [cf.joinpath("ct2.exe"), str(cf.path.joinpath("options.ini")), str(cf.joinpath("rs.json"))],
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
            self.setText("AHK is Running")
            self.parent().setIcon(QIcon(str(cf.joinpath("assets", "logo.png"))))
            self.parent().setToolTip("Contyper 2")
        elif self.proc is not None:
            self.proc.terminate()
            self.proc = None
            self.setText("Run AHK")
            self.parent().setIcon(QIcon(str(cf.joinpath("assets", "logo_disabled.png"))))
            self.parent().setToolTip("Contyper 2 (stopped)")

        self.parent().app.aboutToQuit.connect(self.proc.terminate)

class TrayIcon(QSystemTrayIcon):
    def __init__(self, app: QApplication):
        super().__init__()
        self.menu = CTMenu()
        self.app = app

        while True:
            try:
                cf.reload_rs()
                break
            except Exception as e:
                error_window = ErrorDisplay(app, e)
                if error_window.exec() != QDialog.DialogCode.Accepted:
                    app.quit()
                    sys.exit()

        self.reference = Reference()
        self.settings = Settings(self.reference)
        self.about = AboutCT()

        self.activated.connect(self.on_activated)
        self.init_menu()
        self.show()

    def add_action(self, name, callback):
        a = QAction(name, self)
        a.triggered.connect(callback)

        self.menu.addAction(a)

    def init_menu(self):
        self.menu.addAction(RunAction(self))
        self.menu.addSeparator()
        self.add_action("Open Reference", self.reference.show)
        self.add_action("Open Settings", self.settings.show)
        self.menu.addSeparator()
        self.add_action("About Ct2", self.about.show)
        self.add_action("Quit", self.app.quit)
        self.setContextMenu(self.menu)

    def on_activated(self, reason):
        match reason:
            case QSystemTrayIcon.ActivationReason.Trigger | QSystemTrayIcon.ActivationReason.Context:
                icon_rect = self.geometry()
                menu_rect = self.menu.sizeHint()
                self.menu.popup(QPoint(
                    icon_rect.left(),
                    icon_rect.top() - menu_rect.height()
                ))
            case QSystemTrayIcon.ActivationReason.DoubleClick | QSystemTrayIcon.ActivationReason.MiddleClick:
                self.reference.show()