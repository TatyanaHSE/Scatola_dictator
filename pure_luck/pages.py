from otree.api import *
from .models import C, Player
import random


class InstructionsStage1(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'player': player,
            'Constants': C,
            'red_count': player.red_balls_final,
            'blue_count': player.blue_balls_final,
        }


class ComprehensionStage1(Page):
    form_model = 'player'
    form_fields = ['comp_stage1_q1', 'comp_stage1_q2', 'comp_stage1_q3', 'comp_stage1_q4', 'comp_stage1_q5']

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'player': player,
            'Constants': C,
        }


class AmbiguityBox(Page):
    form_model = 'player'
    form_fields = ['drawn_ball']

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'player': player,
            'Constants': C,
            'total_balls': player.red_balls_final + player.blue_balls_final,
            'duration': C.AMBIGUITY_DURATION,
        }

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        lottery_win = C.WINNING_AMOUNT if player.drawn_ball == 'blue' else 0
        player.stage1_net = lottery_win
        player.total_after_stage1 = C.INITIAL_BALANCE + player.stage1_net

        # Сохраняем в participant.vars для передачи в dictator
        player.participant.vars['condition'] = player.condition
        player.participant.vars['stage1_net'] = player.stage1_net
        player.participant.vars['total_after_stage1'] = player.total_after_stage1


class Stage1Results(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {'player': player, 'Constants': C}