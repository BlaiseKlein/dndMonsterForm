from textual.app import ComposeResult
from textual.widgets import Input, Button, Collapsible
from textual.containers import Container, VerticalScroll

class AbilityInput(Container):
    CSS_PATH = "../css/menu.tcss"

    def __init__(self):
        self.ability_count = 0
        super().__init__()

    def compose(self) -> ComposeResult:
        # with VerticalScroll(classes=""):
        with Container(classes="collapse-menu"):
            Button("Add Ability")
            with Collapsible():
                for i in range(self.ability_count):
                    yield Input(placeholder="Ability " + str(i), classes="abilityLine")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.ability_count += 1
        self.query_one("#collapse-menu").styles.row_span = self.ability_count + 1