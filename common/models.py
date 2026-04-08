from otree.api import *

doc = """
Common models
"""


class C(BaseConstants):
    NAME_IN_URL = 'common'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    EXCHANGE_RATE = 0.5


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    participant_code = models.StringField(
        verbose_name="Il tuo codice partecipante:",
    )
    condition = models.StringField()
    stage1_net = models.CurrencyField(initial=0)
    total_after_stage1 = models.CurrencyField(initial=10)


    # Socio-demographics - ВСЕ поля должны иметь blank=True, null=True
    age = models.IntegerField(min=1900, max=2020, blank=True, null=True, verbose_name="Your year of birth:")

    gender = models.StringField(
        choices=['Female', 'Male'],
        blank=True, null=True,  # ← ДОБАВЬ
        verbose_name="Your gender:"
    )

    education = models.StringField(
        choices=[
            'Economics and Management', 'Mathematical and natural sciences',
            'Engineering, Technology and Technical Sciences', 'Health Care and Medical Sciences',
            'Education and Pedagogical Sciences', 'Art and culture',
            'Sociology, psychology and philosophy', 'Jurisprudence',
            'Political sciences and regional studies', 'Linguistics and literary criticism',
            'History and archaeology', 'Other areas', 'I am not a student'
        ],
        blank=True, null=True,  # ← ДОБАВЬ
        verbose_name="If you are a student, please select area of your studies:"
    )

    experience = models.StringField(
        choices=['Yes', 'No'],
        blank=True, null=True,  # ← ДОБАВЬ
        verbose_name="Do you have prior experience with laboratory experiments?"
    )

    risk = models.IntegerField(min=1, max=7, blank=True, null=True, verbose_name="How do you feel about risk?")
    financial = models.IntegerField(min=1, max=7, blank=True, null=True, verbose_name="Financial situation")
    trust = models.IntegerField(min=1, max=7, blank=True, null=True, verbose_name="Trust in people")