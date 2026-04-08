from otree.api import *
from .models import C, Subsession, Group, Player, creating_session
from .pages import *

doc = """
Pure Luck Experiment - No Protection
"""

page_sequence = [
    InstructionsStage1,
    ComprehensionStage1,
    AmbiguityBox,
    Stage1Results,
]