from otree.api import *

doc = """
Dictator Game - Everyone is a dictator
"""


class C(BaseConstants):
    NAME_IN_URL = 'dictator'
    PLAYERS_PER_GROUP = 2
    NUM_ROUNDS = 1

    DICTATOR_ENDOWMENT = 10
    EXCHANGE_RATE = 0.5

    INITIAL_BALANCE = 5


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    # Убираем dictator_id и receiver_id - больше не нужны
    pass


class Player(BasePlayer):
    # Эти поля будут заполнены из предыдущих приложений
    condition = models.StringField()
    stage1_net = models.CurrencyField(initial=0)
    total_after_stage1 = models.CurrencyField(initial=5)

    # Dictator Game - каждый игрок решает
    transfer_sent = models.CurrencyField(min=0, max=C.DICTATOR_ENDOWMENT, initial=0)
    # transfer_received больше не нужен, т.к. нет получателя

    # Comprehension for Dictator (оставляем те же вопросы)
    comp_dictator_q1 = models.StringField(choices=['0', '5', '10', '20', 'depends'], blank=True, null=True)
    comp_dictator_q2 = models.StringField(choices=['0', '5', '10', '20'], blank=True, null=True)
    comp_dictator_q3 = models.StringField(choices=['a', 'b', 'c', 'd'], blank=True, null=True)
    comp_dictator_q4 = models.StringField(choices=['3', '7', '10', '13'], blank=True, null=True)
    comp_dictator_q5 = models.StringField(choices=['0', '3', '7', '10'], blank=True, null=True)
    comp_dictator_q6 = models.StringField(choices=['a', 'b', 'c', 'd'], blank=True, null=True)
    # Q7 больше не нужен, так как нет роли получателя

    # Questionnaire
    f1 = models.IntegerField(min=1, max=7, blank=True, null=True)
    f2 = models.IntegerField(min=1, max=7, blank=True, null=True)
    f3 = models.IntegerField(min=1, max=7, blank=True, null=True)
    f4 = models.IntegerField(min=1, max=7, blank=True, null=True)
    a1 = models.IntegerField(min=1, max=7, blank=True, null=True)
    a2 = models.IntegerField(min=1, max=7, blank=True, null=True)
    a3 = models.IntegerField(min=1, max=7, blank=True, null=True)
    n1 = models.IntegerField(min=1, max=7, blank=True, null=True)
    n2 = models.IntegerField(min=1, max=7, blank=True, null=True)
    n3 = models.IntegerField(min=1, max=7, blank=True, null=True)
    r1 = models.IntegerField(min=1, max=7, blank=True, null=True)
    r2 = models.IntegerField(min=1, max=7, blank=True, null=True)
    r3 = models.IntegerField(min=1, max=7, blank=True, null=True)
    c1 = models.IntegerField(min=1, max=7, blank=True, null=True)
    c2 = models.IntegerField(min=1, max=7, blank=True, null=True)
    attention_check = models.IntegerField(min=1, max=7, blank=True, null=True)


def creating_session(subsession: Subsession):
    players = subsession.get_players()

    # Просто разбиваем на группы (для синхронизации страниц ожидания)
    import random
    random.shuffle(players)
    groups_matrix = []
    for i in range(0, len(players), 2):
        if i + 1 < len(players):
            groups_matrix.append([players[i], players[i + 1]])
    subsession.set_group_matrix(groups_matrix)