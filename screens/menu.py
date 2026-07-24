from textual.app import ComposeResult
from textual.containers import Horizontal, VerticalScroll, Center
from textual.widgets import Button, Static, Header, Footer
from textual.screen import Screen
from textual import on


class MainMenuScreen(Screen):
    CSS_PATH = "../css/menu.tcss"
    TITLE = "Main Menu"

    def compose(self) -> ComposeResult:
        yield Header()
        with Center():
            yield Static("DND Monster Creator", classes="app-title")
        yield Horizontal(
            VerticalScroll(
                Static("SELECT A TOOL", classes="section-header"),
                Button("New Monster", id="newFormBtn"),
                Button("Load Monster", id="loadFormBtn"),
            ),
            classes="menu-container"
        )
        yield Footer()

    @on(Button.Pressed, "#newFormBtn")
    def go_to_new(self, event: Button.Pressed) -> None:
        self.app.push_screen("newMonster")