from otree.api import *
from .models import C, Player, Group


class WaitForStage2(WaitPage):
    title_text = "In attesa di altri partecipanti"
    body_text = "Si prega di attendere che tutti i partecipanti finiscano la Fase 1. L'esperimento continuerà a breve."

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def after_all_players_arrive(group: Group):
        # Здесь только синхронизация, данные не восстанавливаем
        pass


class DictatorInstructionsGeneral(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        # Восстанавливаем данные из participant.vars (гарантированно сработает)
        player.condition = player.participant.vars.get('condition', 'pure_luck')
        player.stage1_net = player.participant.vars.get('stage1_net', 0)
        player.total_after_stage1 = player.participant.vars.get('total_after_stage1', 5)
        return {'player': player, 'Constants': C}


class DictatorInstructionsByRole(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {'player': player, 'Constants': C}


class ComprehensionDictator(Page):
    form_model = 'player'
    form_fields = ['comp_dictator_q1', 'comp_dictator_q2', 'comp_dictator_q3',
                   'comp_dictator_q4', 'comp_dictator_q5', 'comp_dictator_q6']

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {'player': player, 'Constants': C}


class DictatorDecision(Page):
    form_model = 'player'
    form_fields = ['transfer_sent']

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {'player': player, 'Constants': C, 'endowment': C.DICTATOR_ENDOWMENT}

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.payoff = player.total_after_stage1 + (C.DICTATOR_ENDOWMENT - player.transfer_sent)


class ResultsWaitPage(WaitPage):
    @staticmethod
    def after_all_players_arrive(group: Group):
        pass


class DictatorResults(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        stage2_earnings = C.DICTATOR_ENDOWMENT - player.transfer_sent
        return {'player': player, 'Constants': C, 'stage2_earnings': stage2_earnings}


class Questionnaire(Page):
    form_model = 'player'

    @staticmethod
    def get_form_fields(player: Player):
        fields = ['f1', 'f2', 'f3', 'f4', 'a1', 'a2', 'a3',
                  'n1', 'n2', 'n3', 'r1', 'r2', 'r3', 'c2', 'attention_check']

        if player.condition == 'market_for_protection':
            fields.append('c1')

        return fields

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1


class Thanks(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        stage1_earnings = player.total_after_stage1
        stage2_earnings = C.DICTATOR_ENDOWMENT - player.transfer_sent
        stage1_num = int(stage1_earnings)
        stage2_num = int(stage2_earnings)
        total_ecu = stage1_num + stage2_num
        total_eur = total_ecu * 0.5
        total_eur_str = "{:.1f}".format(total_eur)
        return {
            'player': player,
            'Constants': C,
            'stage1_earnings': stage1_earnings,
            'stage2_earnings': stage2_earnings,
            'total_ecu': total_ecu,
            'total_eur_str': total_eur_str,  # Передаем как есть
        }