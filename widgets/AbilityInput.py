from textual import on
from textual.app import ComposeResult
from textual.reactive import reactive
from textual.widgets import Input, Button, Collapsible
from textual.containers import Container, Vertical


class AbilityInput(Container):
    CSS_PATH = "../css/menu.tcss"
    rows = reactive(0)

    def __init__(self):
        self.ability_count = 0
        super().__init__()

    def compose(self) -> ComposeResult:
        # with VerticalScroll(classes=""):
        with Vertical():
            with Collapsible(title="Abilities", id="abilities"):
                yield Button("Add Ability")


    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.ability_count += 1
        self.rows = self.ability_count + 3
        self.styles.row_span = self.rows
        self.query_one("#abilities").mount(Input(placeholder="Ability " + str(self.ability_count), classes="abilityLine"))

    # COLLAPSE ALL
    @on(Collapsible.Collapsed, "#abilities")
    def close_checklists(self, event: Collapsible.Collapsed) -> None:
        self.rows = 1
        self.styles.row_span = self.rows

    @on(Collapsible.Expanded, "#abilities")
    def open_checklists(self, event: Collapsible.Expanded) -> None:
        self.rows = self.ability_count + 3
        self.styles.row_span = self.rows