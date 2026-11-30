from pathlib import Path

from PyQt6.QtWidgets import QWidget, QGridLayout, QLabel, QPushButton, QDialog, QFileDialog

from src.contyper.core.config import config as cf


class ErrorDisplay(QDialog):
    def __init__(self, app, e):
        self.app = app
        self.exception = e
        super().__init__()

        layout = QGridLayout(self)
        print(self.exception)
        exception_widget = QLabel(f"An exception occurred!<br>{self.exception}")
        exception_widget.setWordWrap(True)
        layout.addWidget(exception_widget, 0, 0, 1, 2)
        close = QPushButton("Quit Contyper")
        close.clicked.connect(self.reject)
        layout.addWidget(close, 1, 0)

        switch_rs = QPushButton("Switch Ruleset")
        switch_rs.clicked.connect(self.switch_rs)
        layout.addWidget(switch_rs, 1, 1)

        # self.setMaximumWidth(600)
        # self.setMinimumWidth(500)

    def switch_rs(self):
        file_path, _ = QFileDialog.getOpenFileName(
            None,
            "Select a Ruleset Directory",
            "",
            "YAML file (*.yaml *.yml)"
        )

        if file_path:
            cf.set("Files", "selectedfile", str(Path(file_path)))
            cf.write_()
            self.accept()
