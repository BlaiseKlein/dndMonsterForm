from textual import on
from textual.app import ComposeResult
from textual.widgets import Input, Button, Collapsible, Checkbox
from textual.containers import Container, VerticalScroll


class DamageChecklistInput(Container):
    CSS_PATH = "../css/menu.tcss"

    def __init__(self, title):
        self.title = title
        self.damage_types_list = [ "acid",
            "bludgeoning",
            "cold",
            "fire",
            "force",
            "lightning",
            "necrotic",
            "piercing",
            "poison",
            "psychic",
            "radiant",
            "slashing",
            "thunder" ]
        self.rows = 1
        super().__init__()

    def compose(self) -> ComposeResult:

        with Collapsible(title=self.title, id=str(self.title).lower()):
            for stat in self.damage_types_list:
                yield Checkbox(stat)

    # COLLAPSE ALL
    @on(Collapsible.Collapsed)
    def close_checklists(self, event: Collapsible.Collapsed) -> None:
        if event.control.id == str(self.title).lower():
            self.rows = 1
            self.styles.row_span = self.rows


    @on(Collapsible.Expanded)
    def open_checklists(self, event: Collapsible.Expanded) -> None:
        if event.control.id == str(self.title).lower():
            skill_row_count = len(self.damage_types_list)
            self.rows += skill_row_count
            self.styles.row_span = self.rows