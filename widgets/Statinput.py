from textual import on
from textual.app import App, ComposeResult
from textual.widgets import Static, Input, Label
from textual.containers import Horizontal, Container
from textual.validation import Number

class Statinput(Container):
    CSS_PATH = "../css/menu.tcss"

    def __init__(self, statName: str):
        self.statName = statName
        self.modifier = "0"
        super().__init__()

    def compose(self) -> ComposeResult:
        with Horizontal(classes="statHorizontal"):
            yield Input(placeholder=self.statName, id=self.statName, validators=[Number(minimum=0, maximum=50)], classes="statLine")
            yield Label("+0", id=self.statName + "Mod", classes="modifier")
            # Label(text="+0"),
            # classes="statLine"

    @on(Input.Changed)
    def change_modifier(self, event: Input.Changed) -> None:
        self.query_one("#" + self.statName + "Mod", Label).update(event.value)