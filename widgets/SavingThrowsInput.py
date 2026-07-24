from textual import on
from textual.app import ComposeResult
from textual.widgets import Input, Button, Collapsible, Checkbox
from textual.containers import Container, VerticalScroll


class SavingThrowsInput(Container):
    CSS_PATH = "../css/menu.tcss"

    def __init__(self):
        self.stat_list = ["Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma"]
        self.rows = 1
        super().__init__()

    def compose(self) -> ComposeResult:

        with Collapsible(title="Saving Throws", id="saving_throws"):
            for stat in self.stat_list:
                yield Checkbox(stat)

    # COLLAPSE ALL
    @on(Collapsible.Collapsed, "#saving_throws")
    def close_saving_throws(self, event: Collapsible.Collapsed) -> None:
        self.rows = 1
        self.styles.row_span = self.rows


    @on(Collapsible.Expanded, "#saving_throws")
    def open_saving_throws(self, event: Collapsible.Expanded) -> None:
        skill_row_count = 6
        self.rows += skill_row_count
        self.styles.row_span = self.rows