from otree.api import *
from .models import C, Subsession, Group, Player
from .pages import *

doc = """
Common pages for both experiments
"""

page_sequence = [
    Welcome,
    Demographics,
]