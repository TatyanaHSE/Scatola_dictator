from otree.api import *
import random

doc = """
Market for Protection Experiment
"""


class C(BaseConstants):
    NAME_IN_URL = 'market_protection'
    PLAYERS_PER_GROUP = 2
    NUM_ROUNDS = 1

    # Параметры лотереи
    INITIAL_RED = 80
    INITIAL_BLUE = 20
    WINNING_AMOUNT = 10
    INITIAL_BALANCE = 5
    AMBIGUITY_DURATION = 20

    # Защита (новая)
    PROTECTION_OPTIONS = [
        (0, 'No protection', 0, 0),
        (1, 'Protection 1', 1, 15),
        (2, 'Protection 2', 2, 25),
        (3, 'Protection 3', 3, 35),
    ]


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    # Условие
    condition = models.StringField(initial='market_for_protection')

    # Stage 1: Ambiguity Box
    protection_choice = models.IntegerField(initial=0)
    protection_cost = models.CurrencyField(initial=0)
    red_replaced = models.IntegerField(initial=0)

    red_balls_initial = models.IntegerField(initial=C.INITIAL_RED)
    blue_balls_initial = models.IntegerField(initial=C.INITIAL_BLUE)
    red_balls_final = models.IntegerField()
    blue_balls_final = models.IntegerField()
    drawn_ball = models.StringField()

    stage1_net = models.CurrencyField(initial=0)
    total_after_stage1 = models.CurrencyField(initial=C.INITIAL_BALANCE)

    # Comprehension questions for Stage 1
    comp_stage1_q1 = models.StringField(choices=['a', 'b', 'c', 'd'])
    comp_stage1_q2 = models.StringField(choices=['a', 'b', 'c', 'd'])
    comp_stage1_q3 = models.StringField(choices=['a', 'b', 'c', 'd'])
    comp_stage1_q4 = models.StringField(choices=['a', 'b', 'c', 'd'])
    comp_stage1_q5 = models.StringField(choices=['a', 'b', 'c', 'd'])
    comp_stage1_q6 = models.StringField(choices=['a', 'b', 'c', 'd'])
    comp_stage1_q7 = models.StringField(choices=['a', 'b', 'c', 'd'])


def creating_session(subsession: Subsession):
    players = subsession.get_players()

    for player in players:
        player.condition = 'market_for_protection'
        player.red_balls_final = player.red_balls_initial
        player.blue_balls_final = player.blue_balls_initial