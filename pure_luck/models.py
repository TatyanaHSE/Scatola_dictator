from otree.api import *
import random

doc = """
Pure Luck Experiment - No Protection
"""


class C(BaseConstants):
    NAME_IN_URL = 'pure_luck'
    PLAYERS_PER_GROUP = 2
    NUM_ROUNDS = 1

    # Параметры лотереи
    INITIAL_RED = 80
    INITIAL_BLUE = 20
    WINNING_AMOUNT = 10
    INITIAL_BALANCE = 5
    AMBIGUITY_DURATION = 20


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    # Условие
    condition = models.StringField(initial='pure_luck')

    # Stage 1: Ambiguity Box
    red_balls_initial = models.IntegerField(initial=C.INITIAL_RED)
    blue_balls_initial = models.IntegerField(initial=C.INITIAL_BLUE)
    red_balls_final = models.IntegerField()
    blue_balls_final = models.IntegerField()
    drawn_ball = models.StringField()

    stage1_net = models.CurrencyField(initial=0)
    total_after_stage1 = models.CurrencyField(initial=C.INITIAL_BALANCE)

    # Comprehension questions for Stage 1
    comp_stage1_q1 = models.StringField(choices=['a', 'b', 'c'], blank=True, null=True)
    comp_stage1_q2 = models.StringField(choices=['a', 'b', 'c', 'd'], blank=True, null=True)
    comp_stage1_q3 = models.StringField(choices=['a', 'b', 'c', 'd'], blank=True, null=True)
    comp_stage1_q4 = models.StringField(choices=['a', 'b', 'c'], blank=True, null=True)
    comp_stage1_q5 = models.StringField(choices=['a', 'b', 'c'], blank=True, null=True)


def creating_session(subsession: Subsession):
    players = subsession.get_players()

    for player in players:
        player.condition = 'pure_luck'
        player.red_balls_final = player.red_balls_initial
        player.blue_balls_final = player.blue_balls_initial