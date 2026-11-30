import json
from pathlib import Path

from yaml import safe_load

class RulesetException(Exception):
    def __init__(self, path, message):
        super().__init__(f"{path.name}: {message}")

def read_entry_key(key: str) -> tuple[int, str]:
    split_key = key.split()
    return int(split_key[0]), " ".join(split_key[1:])

def require(path, field, obj, objtype: type):

    if not isinstance(obj, objtype):
        if obj is None:
            raise RulesetException(path, f"expected {objtype.__name__} '{field}', got None") from None
        raise RulesetException(path, f"expected {objtype.__name__} '{field}', got type {type(obj).__name__} and value '{obj}'") from None
    return obj

def validate(data, path):
    require(path, "YAML file", data, dict)
    title = require(path, "title", data.get("title", None), str)
    layers = require(path, "layers", data.get("layers", None), int)
    sections = require(path, "sections", data.get("sections", None), dict)
    for section_title, loops in sections.items():
        require(path, "section key", section_title, str)
        require(path, "section loops", loops, list)
        for loop in loops:
            validate_loop_obj(path, loop)

def validate_loop_obj(path, loop):
    require(path, "loop object", loop, dict)
    (entry_key, entry_loop), = loop.items()
    require(path, "entry symbol", entry_key, str)
    require(path, "loop symbols", entry_loop, list)
    split_key = entry_key.split()
    try:
        int(split_key[0])
    except ValueError:
        raise RulesetException(path, f"expected the first part of the entry symbol key to separated by a space be convertable to int, instead got '{split_key[0]}'") from None
    for symbol in entry_loop:
        require(path, "loop symbol", symbol, str)



class Ruleset:
    def __init__(self, path: Path):
        with open(path, encoding="utf-8") as file:
            data = safe_load(file)
        validate(data, path)
        self.title = data["title"]
        self.num_layers = data["layers"]
        self.loops: list[dict[str, list[str]]] = [dict() for _ in range(self.num_layers)]
        self.sections: dict[str, list[dict[str, list[str]]]] = data["sections"]
        for section_entries in self.sections.values():
            for entry in section_entries:
                entry_key: str; entry_loop: list[str]
                (entry_key, entry_loop), = entry.items()
                level_num, entry_char = read_entry_key(entry_key)
                self.loops[level_num][entry_char] = entry_loop
        self.index_memory: int = 0
        self.loop_memory: str = ""

    def dump(self, path: Path):
        obj = []
        for layer_num, layer in enumerate(self.loops):
            for loop in layer.items():
                obj.append({
                    "layer": layer_num,
                    "entry": loop[0],
                    "loop": loop[1]
                })
        with open(path, "w", encoding="utf-8") as file:
            json.dump(obj, file, ensure_ascii=False, indent=2)