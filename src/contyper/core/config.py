import configparser
from pathlib import Path

import yaml

from src.contyper.core.ruleset import Ruleset
class IniException(Exception):
    pass

class CTConfig(configparser.ConfigParser):
    def __init__(self):
        super().__init__()
        self.path = Path(__file__).parent.parent.resolve()
        self.ruleset = None
        self.read(self.joinpath("core", "options.ini"))

    def joinpath(self, *args):
        return self.path.joinpath(*args)

    def get_title(self, path: Path):
        with open(path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)["title"]

    def write_(self, reload = True):
        with open(self.joinpath("core", "options.ini"), "w") as configfile:
            self.write(configfile)
        if reload:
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

    def reload_rs(self):
        self.ruleset = Ruleset(Path(self.get("Files", "selectedfile")))
        self.set("Shortcuts", "layers", str(self.ruleset.num_layers))


config = CTConfig()