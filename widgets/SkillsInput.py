from textual import on
from textual.app import ComposeResult
from textual.widgets import Input, Button, Collapsible, Checkbox
from textual.containers import Container, VerticalScroll

class SkillsInput(Container):
    CSS_PATH = "../css/menu.tcss"
    skills_dict = {"Strength": ["Athletics"], "Dexterity": ["Acrobatics", "Slight of Hand", "Stealth"],
                   "Intelligence": ["Arcana", "History", "Investigation", "Nature", "Religion"],
                   "Wisdom": ["Animal Handling", "Insight", "Medicine", "Perception", "Survival"],
                   "Charisma": ["Deception", "Intimidation", "Performance", "Persuasion"]}
    stat_list_nocon = ["Strength", "Dexterity", "Intelligence", "Wisdom", "Charisma"]

    def __init__(self):
        self.skills_dict = {"Strength": ["Athletics"], "Dexterity": ["Acrobatics", "Slight of Hand", "Stealth"],
                       "Intelligence": ["Arcana", "History", "Investigation", "Nature", "Religion"],
                       "Wisdom": ["Animal Handling", "Insight", "Medicine", "Perception", "Survival"],
                       "Charisma": ["Deception", "Intimidation", "Performance", "Persuasion"]}
        self.stat_list_nocon = ["Strength", "Dexterity", "Intelligence", "Wisdom", "Charisma"]
        self.rows = 1
        super().__init__()

    def compose(self) -> ComposeResult:

        with Collapsible(title="Skills", id="skills"):
            for stat in self.stat_list_nocon:
                with Collapsible(title=stat, id=stat):
                    for skill in self.skills_dict[stat]:
                        yield Checkbox(skill)

    # STRENGTH COLLAPSING
    @on(Collapsible.Expanded, "#Strength")
    def open_strength(self, event: Collapsible.Expanded) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Strength"])
        # Increment count by the number of skills
        self.rows += count
        self.styles.row_span = self.rows

    @on(Collapsible.Collapsed, "#Strength")
    def close_strength(self, event: Collapsible.Collapsed) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Strength"])
        # Increment count by the number of skills
        self.rows -= count
        self.styles.row_span = self.rows

    # DEX COLLAPSING
    @on(Collapsible.Expanded, "#Dexterity")
    def open_dexterity(self, event: Collapsible.Expanded) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Dexterity"])
        # Increment count by the number of skills
        self.rows += count
        self.styles.row_span = self.rows

    @on(Collapsible.Collapsed, "#Dexterity")
    def close_dexterity(self, event: Collapsible.Collapsed) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Dexterity"])
        # Increment count by the number of skills
        self.rows -= count
        self.styles.row_span = self.rows

    # INT COLLAPSING
    @on(Collapsible.Expanded, "#Intelligence")
    def open_intelligence(self, event: Collapsible.Expanded) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Intelligence"])
        # Increment count by the number of skills
        self.rows += count
        self.styles.row_span = self.rows

    @on(Collapsible.Collapsed, "#Intelligence")
    def close_intelligence(self, event: Collapsible.Collapsed) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Intelligence"])
        # Increment count by the number of skills
        self.rows -= count
        self.styles.row_span = self.rows

    # WIS COLLAPSING
    @on(Collapsible.Expanded, "#Wisdom")
    def open_wisdom(self, event: Collapsible.Expanded) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Wisdom"])
        # Increment count by the number of skills
        self.rows += count
        self.styles.row_span = self.rows

    @on(Collapsible.Collapsed, "#Wisdom")
    def close_wisdom(self, event: Collapsible.Collapsed) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Wisdom"])
        # Increment count by the number of skills
        self.rows -= count
        self.styles.row_span = self.rows

    # CHA COLLAPSING
    @on(Collapsible.Expanded, "#Charisma")
    def open_charisma(self, event: Collapsible.Expanded) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Charisma"])
        # Increment count by the number of skills
        self.rows += count
        self.styles.row_span = self.rows

    @on(Collapsible.Collapsed, "#Charisma")
    def close_charisma(self, event: Collapsible.Collapsed) -> None:
        # Count skills under ability score
        count = len(self.skills_dict["Charisma"])
        # Increment count by the number of skills
        self.rows -= count
        self.styles.row_span = self.rows

    # COLLAPSE ALL
    @on(Collapsible.Collapsed, "#skills")
    def close_skills(self, event: Collapsible.Collapsed) -> None:
        # for stat in self.stat_list_nocon:
        #     self.query_one("#" + stat).collapsed = True
        self.rows = 1
        self.styles.row_span = self.rows

    @on(Collapsible.Expanded, "#skills")
    def open_skills(self, event: Collapsible.Expanded) -> None:
        skill_row_count = 6
        for stat in self.stat_list_nocon:
            if self.query_one("#" + stat).collapsed == False:
                skill_row_count += len(self.skills_dict[stat])
        # self.query_one("#skills").styles.row_span = skill_row_count
        self.rows += skill_row_count
        self.styles.row_span = self.rows

