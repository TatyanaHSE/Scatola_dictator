from otree.api import *
from .models import C, Player


class EnterCode(Page):
    form_model = 'player'
    form_fields = ['participant_code']

    @staticmethod
    def error_message(player: Player, values):
        code = values.get('participant_code', '').strip()

        import os
        current_dir = os.path.dirname(os.path.abspath(__file__))
        labels_file = os.path.join(current_dir, '..', '_rooms', 'labels.txt')
        labels_file = os.path.normpath(labels_file)

        try:
            with open(labels_file, 'r', encoding='utf-8') as f:
                valid_codes = [line.strip() for line in f.readlines()]
        except FileNotFoundError:
            return 'Errore di sistema. Contatta l\'assistente.'

        if code not in valid_codes:
            return 'Codice partecipante non valido. Inserisci il codice dal tuo foglio.'

        # Проверяем, не использован ли уже этот код в этой сессии
        for p in player.session.get_participants():
            if p.label == code:
                return 'Questo codice è già stato utilizzato. Verifica il tuo codice.'

        return None

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.participant.label = player.participant_code

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.participant.label = player.participant_code

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        player.participant.label = player.participant_code


class Welcome(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return {'Constants': C}


class Demographics(Page):
    form_model = 'player'
    form_fields = ['age', 'gender', 'education', 'experience', 'risk', 'financial', 'trust'] #

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1