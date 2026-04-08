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
    form_fields = ['comp_stage1_q1', 'comp_stage1_q2', 'comp_stage1_q3',
                   'comp_stage1_q4', 'comp_stage1_q5', 'comp_stage1_q6', 'comp_stage1_q7']

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {
            'player': player,
            'Constants': C,
        }


class ProtectionChoice(Page):
    form_model = 'player'
    form_fields = ['protection_choice']

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {'player': player, 'Constants': C}

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        if player.protection_choice > 0:
            for opt_id, name, cost, replaced in C.PROTECTION_OPTIONS:
                if opt_id == player.protection_choice:
                    player.protection_cost = cost
                    player.red_replaced = replaced
                    break
            player.red_balls_final = max(0, player.red_balls_initial - player.red_replaced)
            player.blue_balls_final = player.blue_balls_initial + player.red_replaced
        else:
            player.red_balls_final = player.red_balls_initial
            player.blue_balls_final = player.blue_balls_initial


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
            'protection_cost_num': float(player.protection_cost or 0),
            'duration': C.AMBIGUITY_DURATION,
        }

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        lottery_win = C.WINNING_AMOUNT if player.drawn_ball == 'blue' else 0
        player.stage1_net = lottery_win - (player.protection_cost or 0)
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
        balance_before_lottery = C.INITIAL_BALANCE - (player.protection_cost or 0)
        lottery_win = C.WINNING_AMOUNT if player.drawn_ball == 'blue' else 0
        return {
            'player': player,
            'Constants': C,
            'balance_before_lottery': balance_before_lottery,
            'lottery_win': lottery_win,
            'total_after_stage1': player.total_after_stage1,
        }