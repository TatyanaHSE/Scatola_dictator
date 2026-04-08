
import otree
from otree.api import *
from .models import C, Subsession, Group, Player, creating_session
from .pages import *

doc = """
Market for Protection Experiment
"""

page_sequence = [
    InstructionsStage1,
    ComprehensionStage1,
    ProtectionChoice,
    AmbiguityBox,
    Stage1Results,
]