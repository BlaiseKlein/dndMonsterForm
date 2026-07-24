from textual.app import App

from screens.menu import MainMenuScreen
from screens.newMonster import NewMonsterScreen


class Menu(App[str]):
    CSS_PATH = "css/button.tcss"

    SCREENS = {
        "main": MainMenuScreen,
        "newMonster": NewMonsterScreen,
    }

    def on_mount(self) -> None:
        self.push_screen("main")


if __name__ == "__main__":
    app = Menu()
    print(app.run())