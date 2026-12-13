import json
import os
import random
from typing import List, Tuple


script_dir = os.path.dirname(os.path.abspath(__file__))


class TolkienNamesGazetteer:
    def __init__(self) -> None:
        with open(f"{script_dir}/tolkien_names.json", encoding="utf-8") as f:
            self.names = json.load(f)
        self.first_names: List[str] = self.names["first_names"]
        self.last_names: List[str] = self.names["last_names"]
        self.prefixs: List[str] = self.names["prefixs"]
        self.suffixs: List[str] = self.names["suffixs"]

    def random_name_form(self) -> Tuple[bool, bool, bool, bool]:
        rnd = random.random()
        if rnd <= 0.25:
            return (False, True, False, False)
        if rnd <= 0.5:
            return (False, True, True, False)
        if rnd <= 0.75:
            return (False, False, True, False)
        if rnd <= 0.85:
            return (False, True, False, True)
        if rnd <= 0.95:
            return (False, True, True, True)
        if rnd <= 0.96:
            return (False, False, True, True)
        if rnd <= 0.97:
            return (True, True, True, True)
        if rnd <= 0.98:
            return (True, True, True, False)
        if rnd <= 0.99:
            return (True, True, False, True)
        return (True, True, False, False)

    def random_name(self) -> str:
        has_prefix, has_first, has_last, has_suffix = self.random_name_form()
        name = []
        if has_prefix:
            name.append(random.choice(self.prefixs))
        if has_first:
            name.append(random.choice(self.first_names))
        if has_last:
            name.append(random.choice(self.last_names))
        if has_suffix:
            name.append(random.choice(self.suffixs))
        return " ".join(name)