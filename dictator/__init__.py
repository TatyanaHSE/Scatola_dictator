from otree.api import *
from .models import C, Subsession, Group, Player, creating_session
from .pages import *

doc = """
Dictator Game - Everyone is a dictator
"""

page_sequence = [
    WaitForStage2,               # Страница ожидания (только синхронизация)
    DictatorInstructionsGeneral, # Здесь восстанавливаем данные
    ComprehensionDictator,
    DictatorInstructionsByRole,
    DictatorDecision,
    DictatorResults,
    Questionnaire,
    Thanks,
]