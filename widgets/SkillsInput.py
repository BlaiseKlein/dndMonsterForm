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
                with Collapsible(title=stat):
                    for skill in self.skills_dict[stat]:
                        yield Checkbox(skill)


    @on(Collapsible.Collapsed, "#skills")
    def close_skills(self, event: Collapsible.Collapsed) -> None:
        self.rows = 1
        self.styles.row_span = self.rows

    @on(Collapsible.Expanded, "#skills")
    def open_skills(self, event: Collapsible.Expanded) -> None:
        skill_row_count = 7
        # self.query_one("#skills").styles.row_span = skill_row_count
        self.rows += skill_row_count
        self.styles.row_span = self.rows

    for stat in stat_list_nocon:
        @on(Collapsible.Collapsed, stat)
        def close_a_skill(self, event: Collapsible.Collapsed) -> None:
            # Count skills under ability score
            count = len(self.skills_dict[self.stat])
            # Increment count by the number of skills
            self.rows -= count
            self.styles.row_span = self.rows

        @on(Collapsible.Expanded, stat)
        def close_a_skill(self, event: Collapsible.Expanded) -> None:
            # Count skills under ability score
            count = len(self.skills_dict[self.stat])
            # Increment count by the number of skills
            self.rows += count
            self.styles.row_span = self.rows