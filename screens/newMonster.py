from numbers import Number

from textual.app import ComposeResult
from textual.containers import Horizontal, VerticalScroll, Center, Vertical, HorizontalScroll, Container
from textual.widgets import Button, Static, Header, Footer, Input, Select, Label, Collapsible, Checkbox
from textual.screen import Screen
from textual.validation import Number
from textual import on

from widgets.AbilityInput import AbilityInput
from widgets.SkillsInput import SkillsInput
from widgets.Statinput import Statinput

SIZES = [("Tiny", 1), ("Small", 2), ("Medium", 3), ("Large", 4), ("Huge", 5), ("Gargantuan", 6)]


class NewMonsterScreen(Screen):
    CSS_PATH = "../css/menu.tcss"
    TITLE = "Main Menu"

    def compose(self) -> ComposeResult:
        # skills_list = ["Acrobatics", "Animal Handling", "Arcana", "Athletics", "Deception",
        #                "History", "Insight", "Intimidation", "Investigation", "Medicine",
        #                "Nature", "Perception", "Performance", "Persuasion", "Religion", "Sleight of Hand", "Stealth", "Survival"]
        skills_dict = { "Strength": ["Athletics"], "Dexterity": ["Acrobatics", "Slight of Hand", "Stealth"], "Intelligence": ["Arcana", "History", "Investigation", "Nature", "Religion"],
                        "Wisdom": ["Animal Handling", "Insight", "Medicine", "Perception", "Survival"], "Charisma": ["Deception", "Intimidation", "Performance", "Persuasion"]}
        damage_types_list = [ "acid",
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

        languages = [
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

        yield Header()
        with Center():
            yield Static("DND Monster Creator", classes="app-title")
        # with Horizontal():
        with VerticalScroll(classes="form-container"):
            # Static("SELECT A TOOL", classes="section-header"),
            yield Input(placeholder="Name", id="name")
            yield Select(prompt="Size", id="size", options=SIZES)
            yield Select(prompt="Race", id="race", options=SIZES)
            yield Select(prompt="Alignment", id="alignment", options=SIZES)
            yield Input(placeholder="Armour Class", id="armourClass", validators=[Number(minimum=1, maximum=100)])
            # Legendary
            yield Input(placeholder="Hit Points", id="hitPoints")
            yield Input(placeholder="Speed", id="speed")
            # with Horizontal(classes="statHorizontal"):
            #     yield Input(placeholder="tester", id="tester", validators=[Number(minimum=0, maximum=50)], classes="statLine")
            #     yield Label("+0", id="tester" + "Mod")
            # with Container():
            yield Statinput("Strength")
            yield Statinput("Dexterity")
            yield Statinput("Constitution")
            yield Statinput("Intelligence")
            yield Statinput("Wisdom")
            yield Statinput("Charisma")
            yield Input(placeholder="Challenge Level", id="challenge", validators=[Number(minimum=0, maximum=100)])
            # Saving throws
            with Collapsible(title="Saving Throws"):
                yield Checkbox("Strength")
                yield Checkbox("Dexterity")
                yield Checkbox("Constitution")
                yield Checkbox("Intelligence")
                yield Checkbox("Wisdom")
                yield Checkbox("Charisma")
            # Skills
            # stat_list_nocon = ["Strength", "Dexterity", "Intelligence", "Wisdom", "Charisma"]
            # with Collapsible(title="Skills", id="skills"):
            #     for stat in stat_list_nocon:
            #         with Collapsible(title=stat):
            #             for skill in skills_dict[stat]:
            #                 yield Checkbox(skill)
            yield SkillsInput()
            # Resistances
            with Collapsible(title="Resistances", id="resistances"):
                for damage_type in damage_types_list:
                    yield Checkbox(damage_type)
            # Immunities
            with Collapsible(title="Immunities", id="immunities"):
                for damage_type in damage_types_list:
                    yield Checkbox(damage_type)
            # Vulnerabilities
            with Collapsible(title="Vulnerabilities", id="vulnerabilities"):
                for damage_type in damage_types_list:
                    yield Checkbox(damage_type)
            # Senses
            with Horizontal():
                yield Input(placeholder="Blindsight Distance", id="blindsight", validators=[Number(minimum=0, maximum=100)])
                yield Static("Ft.", id="blindsightDistance")
            # Languages
            with Collapsible(title="Languages", id="languages"):
                for language in languages:
                    yield Checkbox(language)
            # Abilities
            yield AbilityInput()
            # Actions
            # Reactions
            # Bonus Actions
        yield Footer()

    @on(Button.Pressed, "#newFormBtn")
    def go_to_new(self, event: Button.Pressed) -> None:
        self.app.push_screen("newMonsterScreen")

    # @on(Collapsible.Collapsed, "#skills")
    # def close_skills(self, event: Collapsible.Collapsed) -> None:
    #     self.query_one("#skills").styles.row_span = 1
    #
    # @on(Collapsible.Expanded, "#skills")
    # def open_skills(self, event: Collapsible.Expanded) -> None:
    #     skill_row_count = 7
    #     self.query_one("#skills").styles.row_span = skill_row_count