from os import environ

SESSION_CONFIGS = [
    {
        'name': 'pure_luck',
        'display_name': "Pure Luck Experiment (No Protection)",
        'num_demo_participants': 2,
        'app_sequence': ['common', 'pure_luck','dictator'],
        'use_browser_bots': False,
    },
    {
        'name': 'market_protection',
        'display_name': "Market for Protection Experiment",
        'num_demo_participants': 2,
        'app_sequence': ['common', 'market_protection', 'dictator'],
        'use_browser_bots': False,
    },
]

ROOMS = [
    {
        'name': 'experiment_room',
        'display_name': 'Experimental Session',
        'participant_label_file': '_rooms/labels.txt',  # файл с метками
        'use_secure_urls': False,
    },
]

SESSION_CONFIG_DEFAULTS = {
    'real_world_currency_per_point': 0.5,
    'participation_fee': 0,
    'doc': "",
}

LANGUAGE_CODE = 'en'
REAL_WORLD_CURRENCY_CODE = 'EUR'
USE_POINTS = True
POINTS_CUSTOM_NAME = 'ECU'
REAL_WORLD_CURRENCY_DECIMAL_PLACES = 2

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')

DEMO_PAGE_INTRO_HTML = """
<h1>Ambiguity Experiments</h1>
<p>Choose an experiment:</p>
<ul>
    <li><strong>Pure Luck</strong> - No protection option</li>
    <li><strong>Market for Protection</strong> - With protection option</li>
</ul>
"""

SECRET_KEY = 'your-secret-key-here'

INSTALLED_APPS = ['otree']

DEBUG = False