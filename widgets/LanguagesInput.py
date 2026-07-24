from textual import on
from textual.app import ComposeResult
from textual.widgets import Input, Button, Collapsible, Checkbox
from textual.containers import Container, VerticalScroll


class LanguagesInput(Container):
    CSS_PATH = "../css/menu.tcss"

    def __init__(self):
        self.languages = [
            # Standard Languages
            "Common",
            "Dwarvish",
            "Elvish",
            "Giant",
            "Gnomish",
            "Goblin",
            "Halfling",
            "Orc",

            # Exotic Languages
            "Abyssal",
            "Celestial",
            "Draconic",
            "Deep Speech",
            "Infernal",
            "Primordial",
            "Sylvan",
            "Undercommon",

            # Secret / Special Languages
            "Druidic",
            "Thieves' Cant"
        ]
        self.rows = 1
        super().__init__()

    def compose(self) -> ComposeResult:

        with Collapsible(title="Languages", id="languages"):
            for stat in self.languages:
                yield Checkbox(stat)

    # COLLAPSE ALL
    @on(Collapsible.Collapsed, "#languages")
    def close_languages(self, event: Collapsible.Collapsed) -> None:
        self.rows = 1
        self.styles.row_span = self.rows

    @on(Collapsible.Expanded, "#languages")
    def open_languages(self, event: Collapsible.Expanded) -> None:
        row_count = len(self.languages)
        self.rows += row_count
        self.styles.row_span = self.rows
