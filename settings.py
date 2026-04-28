from os import environ

SESSION_CONFIGS = [
    dict(
        name='tpg_aggregate_10',
        display_name='TPG — Aggregate info 10',
        app_sequence=['tpg_app'],
        num_demo_participants=10,
        treatment='AggregateInfo',
        players_per_group=10,
        num_rounds=15,
        threshold=5,
        endowment=4,
        cost=1,
        benefit=2,
        belief_bonus=1,
        token_to_currency=100,
        currency_name='рублей',
        participation_fee_currency=0,
    ),
    dict(
        name='tpg_aggregate_8',
        display_name='TPG — Aggregate info 8',
        app_sequence=['tpg_app'],
        num_demo_participants=8,
        treatment='AggregateInfo',
        players_per_group=8,
        num_rounds=15,
        threshold=4,
        endowment=4,
        cost=1,
        benefit=2,
        belief_bonus=1,
        token_to_currency=100,
        currency_name='рублей',
        participation_fee_currency=0,
    ),
    dict(
        name='tpg_aggregate_6',
        display_name='TPG — Aggregate info 6',
        app_sequence=['tpg_app'],
        num_demo_participants=6,
        treatment='AggregateInfo',
        players_per_group=6,
        num_rounds=15,
        threshold=3,
        endowment=4,
        cost=1,
        benefit=2,
        belief_bonus=1,
        token_to_currency=100,
        currency_name='рублей',
        participation_fee_currency=0,
    ),
    dict(
        name='tpg_aggregate_4',
        display_name='TPG — Aggregate info 4',
        app_sequence=['tpg_app'],
        num_demo_participants=4,
        treatment='AggregateInfo',
        players_per_group=4,
        num_rounds=15,
        threshold=2,
        endowment=4,
        cost=1,
        benefit=2,
        belief_bonus=1,
        token_to_currency=100,
        currency_name='рублей',
        participation_fee_currency=0,
    ),
    dict(
        name='tpg_aggregate_2',
        display_name='TPG — Aggregate info 2',
        app_sequence=['tpg_app'],
        num_demo_participants=2,
        treatment='AggregateInfo',
        players_per_group=2,
        num_rounds=3,
        threshold=1,
        endowment=4,
        cost=1,
        benefit=2,
        belief_bonus=1,
        token_to_currency=100,
        currency_name='рублей',
        participation_fee_currency=0,
    ),
]

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00,
    participation_fee=0.00,
    doc="",
)

ROOMS = [
    dict(
        name='aggregate_room',
        display_name='AggregateInfo room',
        participant_label_file='_rooms/participants.txt',
    ),
]

PARTICIPANT_FIELDS = []
SESSION_FIELDS = []

LANGUAGE_CODE = 'ru'
REAL_WORLD_CURRENCY_CODE = 'RUB'
USE_POINTS = True

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')


DEMO_PAGE_INTRO_HTML = """ """

SECRET_KEY = '5002017967128'
