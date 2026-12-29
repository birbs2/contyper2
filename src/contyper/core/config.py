import configparser
import sys
import tomllib
from pathlib import Path

import yaml

from src.contyper.core.ruleset import Ruleset
class IniException(Exception):
    pass

DEFAULT_INI = {

}

class CTConfig(configparser.ConfigParser):
    def __init__(self):
        super().__init__()
        if getattr(sys, "frozen", False):
            self.path = Path(sys.executable).parent
            self.srcpath = Path(sys._MEIPASS) / "src" / "contyper"
        else:
            self.path = Path(__file__).resolve().parents[3]
            self.srcpath = self.path / "src" / "contyper"
        for file in self.srcpath.rglob("*"):
            if file.is_file() and file.suffix not in {".pyc"}:
                print(file)
        self.ruleset = None
        if self.path.joinpath("options.ini").exists():
            self.read(self.path.joinpath("options.ini"))
        else:
            self.read(self.srcpath.joinpath("assets", "default.ini"))
            self.write_()

        with open(self.joinpath("pyproject.toml"), "rb") as f:
            self.toml_data = tomllib.load(f)

        self.version = self.toml_data["project"]["version"]

    def joinpath(self, *args):
        return self.srcpath.joinpath(*args)

    def get_title(self, path: Path):
        with open(path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)["title"]

    def write_(self):
        with open(self.path.joinpath("options.ini"), "w") as configfile:
            self.write(configfile)
        self.reload_rs()
        self.ruleset.dump(self.joinpath("rs.json"))

    def rel_from_presets(self, path: Path):
        return path.relative_to(self.joinpath("presets"))

    def rel_from_custom(self, path: Path):
        return path.relative_to(self.joinpath(self.get("Files", "rulesetdir")))

    def rel_from_closest(self, path: Path):
        if path.resolve().is_relative_to(self.joinpath("presets")):
            return self.rel_from_presets(path)
        elif path.resolve().is_relative_to(self.joinpath(self.get("Files", "rulesetdir"))):
            return self.rel_from_custom(path)
        else:
            return path

    def set_selectedfile(self, path: Path):
        if path.is_relative_to(self.joinpath("presets")):
            self.set("Files", "selectedfile", str(path.relative_to(self.joinpath("presets"))))
        else:
            self.set("Files", "selectedfile", str(path))

    def get_selectedfile(self):
        filepath = Path(self.get("Files", "selectedfile"))
        if filepath.is_absolute():
            return filepath
        else:
            return self.joinpath("presets", filepath)

    def reload_rs(self):
        self.ruleset = Ruleset(self.get_selectedfile())
        self.set("Shortcuts", "layers", str(self.ruleset.num_layers))


config = CTConfig()