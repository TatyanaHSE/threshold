from otree.api import *
import random
import json 

doc = ""


class C(BaseConstants):
    NAME_IN_URL = 'tpg_app'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 15

    DEFAULT_ENDOWMENT = 4
    DEFAULT_COST = 1
    DEFAULT_BENEFIT = 2
    DEFAULT_THRESHOLD = 1
    DEFAULT_BELIEF_BONUS = 1


def players_per_group(subsession: BaseSubsession) -> int:
    return int(subsession.session.config['players_per_group'])

def threshold(subsession: BaseSubsession) -> int:
    return int(subsession.session.config['threshold'])

class Subsession(BaseSubsession):
    def creating_session(subsession):
        if subsession.round_number == 1:
            subsession.group_randomly()
        else:
            subsession.group_like_round(1)

class Group(BaseGroup):

    total_contrib = models.IntegerField(initial=0)
    public_good = models.BooleanField(initial=False)

    def set_payoffs(group):

        cfg = group.session.config

        threshold = int(cfg.get('threshold', C.DEFAULT_THRESHOLD))
        endowment = int(cfg.get('endowment', C.DEFAULT_ENDOWMENT))
        cost = int(cfg.get('cost', C.DEFAULT_COST))
        benefit = int(cfg.get('benefit', C.DEFAULT_BENEFIT))
        belief_bonus = int(cfg.get('belief_bonus', C.DEFAULT_BELIEF_BONUS))

        total = sum(p.contribution for p in group.get_players())
        group.total_contrib = total
        group.public_good = total >= threshold

        for p in group.get_players():
            p.payoff = endowment - cost * p.contribution + benefit * int(group.public_good)

            if group.round_number == 1:
                correct = int(p.belief) == int(group.total_contrib)
                earned = belief_bonus if correct else 0

                p.participant.vars['belief_correct'] = correct
                p.participant.vars['belief_bonus_earned'] = earned
                p.participant.vars['belief_total_contrib_round1'] = int(group.total_contrib)

class Player(BasePlayer):
    
    contribution = models.IntegerField(
        choices=[[0, 'Не вношу'], [1, 'Вношу']],
        widget=widgets.RadioSelectHorizontal,
        label = ''
    )

    belief = models.IntegerField(min=0, blank = False,
                                 label = '')



    # -------- SURVEY_CHATGPT--------
    use_AI = models.StringField(
        label='Как часто Вы в среднем прибегаете к помощи искусственного интеллекта (ИИ)?',
        choices=[
            'Ежедневно, по 5 или более раз в день',
            '1-2 раза в день'
            'Несколько раз в неделю',
            'Не чаще 1-2 раза в неделю',
            'Изредка, от случая к случаю',
            'Не пользуюсь вообще',
            'Другое'
        ],
        widget=widgets.RadioSelect
    )

    longuse_AI = models.StringField(
        label='Как давно Вы начали регулярно пользоваться ИИ?',
        choices=[
            'Как только он появился',
            'Примерно год назад'
            'Несколько месяцев назад',
            'Не могу сказать, что пользуюсь им регулярно',
            'Другое'
        ],
        widget=widgets.RadioSelect
    )

    # purpose_AI = models.StringField(
    #     label='С какими целями Вы обычно пользуетесь ИИ (выберите все подходящие варианты)',
    #     choices=[
    #         'Поиск информации',
    #         'Поиск ответа для решения задачи по работе/учебе'
    #         'Для подготовки документов, отчетов, письменных работ',
    #         'Для проверки грамматики или орфографии',
    #         'Для креативной деятельности - создания текстов, арт - объектов и пр.',
    #         'Спрашиваю совета в решении жизненной или личной ситуации'
    #         'Из любопытства понять что он умеет',
    #         'Не могу сказать что пользуюсь им регулярно',
    #         'Затрудняюсь ответить',
    #         'Другое',
    #         ],
    #     widget=widgets.CheckboxSelectMultiple
    # )
    #
    # know_AI = models.BooleanField(blank=True)
    #     label='Какие приложения искусственного интеллекта Вам знакомы (выберите все, которыми Вы пользовались)',
    #     choices=[
    #         'ChatGPT',
    #         'OpenAI'
    #         'Gemini',
    #         'OpenAI',
    #         'Perplexity',
    #         'Grok',
    #         'NotebookLM',
    #         'Midjourney',
    #         'Perplexity',
    #         'Qwen',
    #         'Claude',
    #         'Microsoft Copilot',
    #         'Алиса',
    #         'Другое (укажите ниже что именно)'
    #     ],
    #     widget=widgets.CheckboxSelectMultiple
    # )

    category_other = models.StringField(
        label="Уточните что именно:",
        blank=True
    )

    follow_AI = models.StringField(
        label="Когда Вы используете ИИ, до какой степени Вы доверяете его рекомендациям? Выберите наиболее подходящий вариант ответа",
        choices=[
            'Из интереса просматриваю что он написал, но решения всегда принимаю сам'
            'Сверяю его аргументы с моим решением, иногда могу изменить мое решение из-за его подсказки',
            'Как правило, следую его мнению: он обобщает опыт, которого у меня нет'
            'Обычно следую его совету',
            'Затрудняюсь ответить',
            'Другое (укажите ниже что именно)'
        ],
    )

    attitude_AI = models.StringField(
        label="Когда Вы используете ИИ, до какой степени Вы доверяете его рекомендациям? Выберите наиболее подходящий вариант ответа",
        choices=[
            'Из интереса просматриваю что он написал, но решения всегда принимаю сам'
            'Сверяю его аргументы с моим решением, иногда могу изменить мое решение из-за его подсказки',
            'Как правило, следую его мнению: он обобщает опыт, которого у меня нет'
            'Обычно следую его совету',
            'Затрудняюсь ответить',
            'Другое (укажите ниже что именно)'
        ],
    )

    # -------- POST-EXPERIMENT SURVEY --------
    understand = models.IntegerField(
        label='Насколько хорошо по 10-балльной шкале вы понимали, как ваш вклад и вклады других участников влияют на выплаты? '
              '(0 — совсем не понимал(а), 10 — полностью понимал(а))',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    moral_wrong = models.IntegerField(
        label='В какой степени по 10-балльной шкале вы согласны с утверждением: '
              '«Не вносить вклад — морально неправильно». '
              '(0 — полностью не согласен(на), 10 — полностью согласен(на))',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    guilt = models.IntegerField(
        label='Если бы вы не внесли вклад, насколько сильное чувство вины вы бы испытали? '
              'Оцените по шкале, где 0 — совсем не чувствовал(а) бы вины, 10 — очень сильное чувство вины.',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    disapproval = models.IntegerField(
        label='Как Вы думаете, если Вы не внесли вклад, насколько сильное неодобрение это Ваше решение вызвало (бы) у других участников, '
              'если бы они об этом узнали? Оцените по шкале, где '
              '0 — Вовсе не вызвало бы неодобрения, 10 — Вызвало бы очень сильное неодобрение.',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    strategy_open = models.LongStringField(
        label='В нескольких словах опишите вашу стратегию в игре.'
    )

    ecolog_valid_me = models.StringField(
        label='Если бы Вы участвовали в аналогичной игре, но стоимость одного очка составляла бы 20 тыс.рублей, '
              'как бы, скорее всего, вели себя Вы? (выберите наиболее подходящий вариант)',
        choices=[
            [1, 'Вносил бы с меньшей вероятностью, чем в настоящей игре'],
            [2, 'Вносил бы примерно с той же вероятностью, что и в настоящей игре'],
            [3, 'Вносил бы с большей вероятностью, чем в настоящей игре'],
            [4, 'Затрудняюсь ответить'],
        ],
    )

    ecolog_valid_others = models.StringField(
        label='Если бы Вы участвовали в аналогичной игре, но стоимость одного очка составляла бы 20 тыс.рублей, '
              'как бы, скорее всего, вели себя другие участники из вашей группы? (выберите наиболее подходящий вариант)',
        choices=[
            [1, 'Вносили бы с меньшей вероятностью, чем в настоящей игре'],
            [2, 'Вносили бы примерно с той же вероятностью, что и в настоящей игре'],
            [3, 'Вносили бы с большей вероятностью, чем в настоящей игре'],
            [4, 'Затрудняюсь ответить'],
        ],
    )

    # belief = models.IntegerField(min=0, blank=True,
    #                              label = '')

    lab_experience = models.StringField(
        label='Есть ли у вас опыт участия в лабораторных экспериментах?',
        choices=['Да', 'Нет'],
        widget=widgets.RadioSelect
    )

    know_many = models.PositiveIntegerField(
        label="""Сколько из участников сегодняшней сессии Вам лично хорошо знакомы? (выберите наиболее подходящий вариант)""",
        choices=[
            [1, 'Никого не знаю'],
            [2, '1-2 участника'],
            [3, 'Менее половины'],
            [4, 'Примерно половина'],
            [5, 'Более половины'],
            [6, 'Почти все или все'],
        ],
        widget=widgets.RadioSelect()
    )

    # ----- SURVEY SocialPrefs ---------

    similar_trust = models.PositiveIntegerField(
        label="""Людям, с которыми у Вас много общего, Вы доверяете больше, чем всем остальным, меньше чем остальным или же одинаково?""",
        choices=[
            [1, 'Безусловно больше'],
            [2, 'Скорее больше'],
            [3, 'Одинаково'],
            [4, 'Скорее меньше'],
            [5, 'Безусловно меньше'],
            [6, 'Затрудняюсь ответить'],
        ],
        widget=widgets.RadioSelect()
    )

    trustful = models.IntegerField(
        label="""Как вы считаете, можно ли доверять большинству людей?""",
        choices=[
            [0, 'С людьми нужно быть осторожным'],
            [1, 'Большинству людей можно доверять']
        ],
        widget=widgets.RadioSelect
    )

    ready_help = models.PositiveIntegerField(
        label="""Готовы ли Вы тратить свои ресурсы на благое дело, даже если не рассчитываете ничего получить взамен?""",
        choices=[
            [1, 'Да'],
            [2, 'Скорее да чем нет'],
            [3, 'Скорее нет чем да'],
            [4, 'Нет'],
            [5, 'Затрудняюсь ответить'],
        ],
        widget=widgets.RadioSelect()
    )

    freedom = models.IntegerField(
        label='Некоторые люди чувствуют, что они обладают полной свободой выбора и контролируют свою жизнь, в '
         'то время как другие люди чувствуют, что то, что они делают, не имеет реального влияния на происходящее с ними.' 
         ' До какой степени эти характеристики применимы к Вам и Вашей жизни?  Выберите наиболее подходящий вариант на шкале, где'
        ' 0 означает "У меня нет свободы выбора", а 10 означает "У меня полная свобода выбора"',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    competition = models.IntegerField(
        label='Как Вы думаете, конкуренция - это зло или благо? Выберите значение на шкале от 0 до 10, где 0 означает, что «конкуренция вредна,' 
                ' поскольку она побуждает у людей худшие качества», а 10 означает, что «конкуренция - это благо, поскольку она побуждает людей лучше трудиться»',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    fairness_general = models.IntegerField(
        label='Как Вы думаете, могут ли люди в современном обществе разбогатеть только за счет других людей, или уровень благосостояния может вырасти у всех?'
        ' Выберите значение на шкале от 0 до 10, где 0 означает, что «люди могут разбогатеть только за счет других», а 10 означает, что «благосостояние может вырасти у всех»',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    positive_reciprocity = models.IntegerField(
        label='\"Когда кто-либо мне помогает я стараюсь ответить тем же.\"  Справедливо ли это суждение в отношении Вас?'
        ' Выберите значение на шкале от 0 до 10, где 0 означает, что Вы «совершенно не готовы так поступать», а 10 означает, что Вы «готовы поступать именно так»',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    negative_reciprocity = models.IntegerField(
        label='\"Если со мной поступили несправедливо, я отомщу при первом же удобном случае,'
               ' даже если это дорого мне обойдется.\"  Справедливо ли это суждение в отношении Вас?'
                'Выберите значение на шкале от 0 до 10, где 0 означает, что Вы «совершенно не готовы'
                ' так поступать», а 10 означает, что Вы «готовы поступать именно так»',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    abuse_you = models.IntegerField(
        label='Как Вы думаете, если представится возможность, большинство людей попытались бы использовать вас в своих интересах, или вели бы себя порядочно?'
            ' Для ответа выберите значение на шкале от 0 до 10, где 0 означает, что «люди обязательно попытаются вас использовать», а 10 означает, что «люди поведут себя порядочно»)',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    more_agreement = models.PositiveIntegerField(
        label='Как Вы думаете, сегодня в нашей стране среди людей больше согласия, сплоченности или несогласия, разобщенности?',
        choices=[
            [1, 'Безусловно согласия, сплоченности'],
            [2, 'Скорее согласия, сплоченности'],
            [3, 'Скорее несогласия, разобщенности'],
            [4, 'Безусловно несогласия, разобщенности'],
            [5, 'Затрудняюсь ответить']
        ],
        widget=widgets.RadioSelect()
    )
    
    strategy_change = models.LongStringField(
        label='Меняли ли Вы стратегию от раунда к раунду? Если да, то чем Вы руководствовались?'
    )    

# ---------- Personal ---------

    satis = models.PositiveIntegerField(
        label='Учитывая все обстоятельства, насколько Вы удовлетворены вашей жизнью в целом в эти дни?'
            'Для ответа выберите значение на шкале от 0 до 10, где 0 означает «совершенно не удовлетворен», а 10 - «полностью удовлетворен»)',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal()
    )

    happy = models.BooleanField(
        label='В целом я могу сказать, что я',
        choices= [
            [0, 'Несчастливый человек'],
            [1, 'Счастливый человек'],
        ],
    )

    happy_relative = models.PositiveIntegerField(
        label=("""По сравнению с большинством окружающих вас людей, вы"""),
        choices= [
            [1, '1 - Менее счастливы чем они'],
            [2, '2'],
            [3, '3'],
            [4, '4 - В среднем так же счастлив, как и они'],
            [5, '5'],
            [6, '6'],
            [7, '7 - Более счастлив чем они']
        ],
        widget=widgets.RadioSelect
    )

    risk_attitude = models.IntegerField(
        label='Как вы в целом относитесь к риску? Выберите ответ на шкале от 0 до 10, где 0 — «Всегда избегаю риска», '
               '10 — «Всегда готов(а) рискнуть»)',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal
    )

    city_size = models.StringField(
        label='Сколько человек (приблизительно) проживало в том населенном пункте, где Вы жили в возрасте 16 лет?',
        blank=False
    )


    religion = models.StringField(
        label='Какую религию Вы исповедуете?',
        choices= [
            [0, 'Никакую, я атеист(ка)'],
            [1, 'Ислам'],
            [2, 'Православие'],
            [3, 'Католицизм'],
            [4, 'Протестантизм'],
            [5, 'Тенгрианство'],
            [6, 'Другая (какая именно?)' ]
        ],
#        widget=OtherRadioSelect(other=(6, 'religion_other'), blank=True)
    )

    religion_other = models.CharField(blank=True,
                                      label=("""Уточните какую именно""")
                                      )

    religion_service = models.PositiveIntegerField(
        label='Как часто Вы посещаете храм?',
        choices= [
        [0, 'Вообще не бываю'],
        [1, '1 раз в месяц или реже'],
        [2, '2-3 раза в месяц'],
        [3, '4 раза в месяц или чаще'],
        [4, 'Без ответа, я атеист']
        ],
        widget=widgets.RadioSelect(),
        blank=True
    )


    help_others = models.IntegerField(
        label='Как Вы относитесь к утверждению "Люди, обладающие большими ресурсами, должны больше жертвовать на благо общества"? <br> ' 
               'Выберите ответ на шкале от 0 до 10, где 0 — «Совершенно не согласен(на)», '
               '10 — «Полностью согласен(на)»)',
        choices=range(0, 11),
        widget=widgets.RadioSelectHorizontal
    )

    general_trust = models.BooleanField(
        label='Как вы думаете, можно ли доверять большинству людей, или в отношениях с людьми осторожность никогда не повредит? <br>  '
               '0 — «Нужно быть максимально осторожным», 1 — «Большинству людей можно полностью доверять»',
        widget=widgets.RadioSelect
    )
    # -------- SURVEY_final --------

    income_pic = models.PositiveIntegerField(
        label='Следующий рисунок показывает уровень благосостояния людей в России,'
              'где 10 - это 10% самых богатых людей, а 1 - 10% самых бедных. Как Вы думаете, где Вы находитесь на этой шкале?',
        choices=range(1, 11),
        widget=widgets.RadioSelect()
    )

    year_of_birth = models.IntegerField(
        label='Укажите ваш год рождения',
        min=1900,
        max=2100
    )

    gender = models.StringField(
        label='Укажите ваш пол',
        choices=['Женский', 'Мужской'],
        widget=widgets.RadioSelect
    )

    field_of_study = models.StringField(
        label='Если вы студент, выберите область обучения',
        choices=[
            'Экономика, финансы, менеджмент, маркетинг',
            'Математика, компьютерное дело, инженерные науки'
            'Естественные науки',
            'Гуманитарные науки и право',
            'Здравоохранение и медицинские науки',
            'Другая область',
            'Я не студент'
        ],
        widget=widgets.RadioSelect
    )

    educ_level = models.StringField(
        label='Укажите Ваш текущий уровень образования',
        choices=[
            [1, 'Среднее или среднее специальное образование, не учусь'],
            [2, 'Законченное среднее образование, студент(ка) бакалавриата'],
            [3, 'Студент(ка) магистратуры'],
            [4, 'Законченное высшее образование'],
            [5, 'Два или более законченных высших образования и/или ученая степень'],
            [6, 'Другое'],
        ],
        widget=widgets.RadioSelect
    )

    elder_sibling = models.PositiveIntegerField(
        label='Сколько у вас старших братьев или сестер?',
        choices=[
            [1, '0'],
            [2, '1'],
            [3, '2'],
            [4, '3'],
            [5, '4 или более'],
        ],
    )

    younger_sibling = models.PositiveIntegerField(
        label='Сколько у вас младших братьев или сестер?',
        choices=[
            [1, '0'],
            [2, '1'],
            [3, '2'],
            [4, '3'],
            [5, '4 или более'],
        ],
    )

    income = models.PositiveIntegerField(
        label='Какое высказывание наиболее точно описывает финансовое положение вашей семьи?',
        choices=[
            [1, 'Не хватает денег даже на еду'],
            [2, 'Хватает на еду, но не хватает на покупку одежды и обуви'],
            [3, 'Хватает на одежду и обувь, но не хватает на покупку мелкой бытовой техники'],
            [4,
             'Хватает денег на небольшие покупки, но покупка дорогих вещей (компьютера, стиральной машины, холодильника) требует накоплений или кредита'],
            [5,
             'Хватает денег на покупки для дома, но на покупку машины, дачи, квартиры необходимо копить или брать кредит'],
            [6, 'Можем позволить себе любые покупки без ограничений и кредитов']
        ],
        widget=widgets.RadioSelect()
    )

    #--------- Q questions --------

    cq_attempt1 = models.LongStringField(blank=True)
    cq_attempt2 = models.LongStringField(blank=True)
    cq_attempt3 = models.LongStringField(blank=True)      
    
    
    cq1 = models.IntegerField(label='')
    
    cq2 = models.IntegerField(label='')
    
    cq3 = models.IntegerField(
        label='',
        choices=[
            [1, 'Все игроки'],
            [2, 'Только те, кто внес вклад'],
            [3, 'Только те, кто не внес вклад'],
            [4, 'Никто']
        ],
        widget=widgets.RadioSelect
    )
    
    cq4 = models.IntegerField(label='')
    
    cq5 = models.IntegerField(label='')
    
    cq6 = models.IntegerField(label='')
    
    cq7 = models.IntegerField(
        label='',
        choices=[
            [1, 'Оплачиваются все раунды'],
            [2, 'Оплачивается случайно выбранный раунд'],
            [3, 'Оплачивается первый раунд'],
            [4, 'Оплачивается последний раунд']
        ],
        widget=widgets.RadioSelect
    )
    
    cq8 = models.IntegerField(
        label='',
        choices=[
            [1, 'Никакую'],
            [2, 'Информацию о том, достигла ли группа порога'],
            [3, 'Информацию о числе вкладчиков'],
            [4, 'Информацию о числе вкладчиков и о том, достигла ли группа порога']
        ],
        widget=widgets.RadioSelect
    )    
    
    cq_attempts = models.IntegerField(initial=0)
    
    cq_show_solutions = models.BooleanField(initial=False)    
    
    cq_correct_fields = models.LongStringField(initial="[]", blank=True)
    
    cq_wrong_fields = models.LongStringField(initial="[]", blank=True)
    

class Welcome(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        return dict(
            token_to_currency=player.session.config.get('token_to_currency', 600),
            currency_name=player.session.config.get('currency_name', 'рублей'),
            participation_fee_currency = player.session.config.get('participation_fee_currency', 500),
        )


class Instructions(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def vars_for_template(player: Player):
        threshold = int(player.session.config.get('threshold', C.DEFAULT_THRESHOLD))
        endowment = int(player.session.config.get('endowment', C.DEFAULT_ENDOWMENT))
        cost = int(player.session.config.get('cost', C.DEFAULT_COST))
        benefit = int(player.session.config.get('benefit', C.DEFAULT_BENEFIT))
        treatment = player.session.config.get('treatment', 'NoInfo')

        return dict(
            n_players=players_per_group(player.subsession),
            threshold=int(player.session.config.get('threshold', C.DEFAULT_THRESHOLD)),
            endowment=int(player.session.config.get('endowment', C.DEFAULT_ENDOWMENT)),
            cost = int(player.session.config.get('cost', C.DEFAULT_COST)),
            benefit = int(player.session.config.get('benefit', C.DEFAULT_BENEFIT)),
            treatment=player.session.config.get('treatment'),
            
            contrib_fail = endowment - cost,
            contrib_success = endowment - cost + benefit,
            no_contrib_fail = endowment,
            no_contrib_success = endowment + benefit            
        )
    
    

class Q(Page):
    form_model = 'player'
    form_fields = ['cq1', 'cq2', 'cq3', 'cq4', 'cq5', 'cq6', 'cq7', 'cq8']
    
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1    

    @staticmethod
    def vars_for_template(player: Player):
        n_players = players_per_group(player.subsession)

        threshold = int(player.session.config.get('threshold', C.DEFAULT_THRESHOLD))
        endowment = int(player.session.config.get('endowment', C.DEFAULT_ENDOWMENT))
        cost = int(player.session.config.get('cost', C.DEFAULT_COST))
        benefit = int(player.session.config.get('benefit', C.DEFAULT_BENEFIT))
        treatment = player.session.config.get('treatment', 'NoInfo')

        raw = player.field_maybe_none('cq_correct_fields')

        correct_fields = []
        
        try:
            correct_fields = json.loads(player.cq_correct_fields or "[]")
        except:
            correct_fields = []
        
        try:
            wrong_fields = json.loads(player.cq_wrong_fields or "[]")
        except:
            wrong_fields = []        
        
        if raw:
            try:
                correct_fields = json.loads(raw)
            except Exception:
                correct_fields = []
                

        return dict(
            n_players=n_players,
            threshold=threshold,
            threshold_plus_1=threshold + 1,
            threshold_minus_1=threshold - 1,
            endowment=endowment,
            cost=cost,
            benefit=benefit,
            treatment=treatment,
            attempts=player.cq_attempts,
            show_solutions=player.cq_show_solutions,
            correct_fields=correct_fields,
            wrong_fields=wrong_fields,
            
            contrib_fail = endowment - cost,
            contrib_success = endowment - cost + benefit,
            no_contrib_fail = endowment,
            no_contrib_success = endowment + benefit              
        )

    @staticmethod
    def error_message(player: Player, values):
        n_players = players_per_group(player.subsession)

        threshold = int(player.session.config.get('threshold', C.DEFAULT_THRESHOLD))
        endowment = int(player.session.config.get('endowment', C.DEFAULT_ENDOWMENT))
        cost = int(player.session.config.get('cost', C.DEFAULT_COST))
        benefit = int(player.session.config.get('benefit', C.DEFAULT_BENEFIT))
        treatment = player.session.config.get('treatment', 'NoInfo')

        cq8_correct = 4 if treatment == 'AggregateInfo' else 2

        correct = dict(
            cq1=n_players,
            cq2=threshold,
            cq3=1,
            cq4=endowment - cost + benefit,
            cq5=endowment + benefit,
            cq6=endowment - cost,
            cq7=2,
            cq8=cq8_correct,
        )

        correct_fields = [k for k, v in correct.items() if values.get(k) == v]
        wrong_fields = [k for k, v in correct.items() if values.get(k) != v]
        
        player.cq_correct_fields = json.dumps(correct_fields)
        player.cq_wrong_fields = json.dumps(wrong_fields)

        wrong = wrong_fields
        
        attempt_answers = json.dumps(values)
        
        if player.cq_attempts == 0:
            player.cq_attempt1 = attempt_answers
        elif player.cq_attempts == 1:
            player.cq_attempt2 = attempt_answers
        elif player.cq_attempts == 2:
            player.cq_attempt3 = attempt_answers        

        if wrong:
            player.cq_attempts += 1
            if player.cq_attempts >= 3:
                player.cq_show_solutions = True
                return "Есть неверные ответы. Правильные ответы и объяснения показаны ниже."
            return "Есть неверные ответы. Пожалуйста, попробуйте ещё раз."

class Correct(Page):
    def is_displayed(self):
        return self.round_number == 1

class Decision(Page):
    form_model = 'player'
    form_fields = ['contribution']

    @staticmethod
    def vars_for_template(player: Player):
        return dict(
            endowment=player.session.config['endowment'],
            cost=player.session.config['cost'],
            benefit=player.session.config['benefit'],
            threshold=player.session.config['threshold'],
        )

class StartWaitPage(WaitPage):
    wait_for_all_groups = True

class StageWaitPage(WaitPage):
    after_all_players_arrive = Group.set_payoffs

class ResultsWaitPage(WaitPage):
    def is_displayed(self):
        return self.round_number == C.NUM_ROUNDS
    after_all_players_arrive = Group.set_payoffs


class Results(Page):
    @staticmethod
    def vars_for_template(player: Player):

        treatment = player.session.config.get('treatment', 'NoInfo')
        threshold = int(player.session.config.get('threshold', C.DEFAULT_THRESHOLD))
        n_players = players_per_group(player.subsession)

        belief_correct = None
        belief_bonus_earned = None

        if treatment == 'AggregateInfo' and player.round_number == 1:
            belief_correct = bool(player.participant.vars.get('belief_correct', False))
            belief_bonus_earned = int(player.participant.vars.get('belief_bonus_earned', 0))

        return dict(
            treatment=treatment,
            threshold=threshold,
            public_good=player.group.public_good,
            total_contrib=player.group.total_contrib,
            payoff=player.payoff,
            belief_correct=belief_correct,
            belief_bonus_earned=belief_bonus_earned,
            n_players=n_players,
        )


class Beliefs(Page):
    form_model = 'player'
    form_fields = ['belief']
    
    
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == 1

    @staticmethod
    def error_message(player: Player, values):
        n = players_per_group(player.subsession)
        b = values.get('belief')
        if b is None:
            return "Пожалуйста, ответьте на вопрос."
        if b < 0 or b > n:
            return f"Ожидание должно быть от 0 до {n} (включая вас)."
        
    def vars_for_template(player: Player):
        return dict(
            belief_bonus=player.session.config['belief_bonus'],
        )    
        
        
class FinalResults(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == C.NUM_ROUNDS

    @staticmethod
    def vars_for_template(player: Player):
        if 'paying_round' not in player.participant.vars:
            player.participant.vars['paying_round'] = random.randint(1, C.NUM_ROUNDS)
    
        paying_round = int(player.participant.vars['paying_round'])
        paying_payoff_points = int(player.in_round(paying_round).payoff)
    
        bonus_earned_points = int(player.participant.vars.get('belief_bonus_earned', 0))
        correct = bool(player.participant.vars.get('belief_correct', False))
        total_r1 = int(player.participant.vars.get('belief_total_contrib_round1', -1))
    
        final_payoff_points = paying_payoff_points + bonus_earned_points
    
        token_to_currency = int(player.session.config.get('token_to_currency', 100))
        final_payoff_rubles = final_payoff_points * token_to_currency
        paying_payoff_rubles = paying_payoff_points * token_to_currency
        belief_bonus_rubles = bonus_earned_points * token_to_currency        
    
        player.participant.payoff = final_payoff_points
    
        return dict(
            treatment=player.session.config.get('treatment', 'NoInfo'),
            paying_round=paying_round,
            paying_payoff_points=paying_payoff_points,
            belief_bonus_earned_points=bonus_earned_points,
            belief_correct=correct,
            paying_payoff_rubles=paying_payoff_rubles,
            belief_bonus_rubles=belief_bonus_rubles,            
            belief_total_contrib_round1=total_r1,
            final_payoff_points=final_payoff_points,
            final_payoff_rubles=final_payoff_rubles,
            token_to_currency=token_to_currency,
            currency_name=player.session.config.get('currency_name', 'рублей'),
        )
    
class PostSurvey(Page):
    form_model = 'player'
    form_fields = [
        'understand',
        'moral_wrong',
        'guilt',
        'disapproval',
        'strategy_open',
        'strategy_change',
        'ecolog_valid_me',
        'ecolog_valid_others',
        'lab_experience',
        'know_many'
    ]
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == C.NUM_ROUNDS


class Survey_socpref(Page):
    form_model = 'player'
    form_fields = [
        'similar_trust',
        'trustful',
        'ready_help',
        'freedom',
        'competition',
        'fairness_general',
        'positive_reciprocity',
        'negative_reciprocity',
        'abuse_you',
        'more_agreement',
    ]
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == C.NUM_ROUNDS


class Survey_personal(Page):
    form_model = 'player'
    form_fields = [
        'satis',
        'happy',
        'happy_relative',
        'risk_attitude',
        'city_size',
        'religion',
        'religion_other',
        'religion_service',
        'help_others',
        'general_trust',
    ]
    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == C.NUM_ROUNDS


class Survey_final(Page):
    form_model = 'player'
    form_fields = [
        'income_pic',
        'year_of_birth',
        'gender',
        'field_of_study',
        'educ_level',
        'elder_sibling',
        'younger_sibling',
        'income',
    ]

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == C.NUM_ROUNDS


class Final(Page):

    @staticmethod
    def is_displayed(player: Player):
        return player.round_number == C.NUM_ROUNDS


page_sequence = [
        Welcome,
        Instructions,
        Q,
        Correct,
        StartWaitPage,
        Decision,
        Beliefs,
        StageWaitPage,
        ResultsWaitPage,
        Results,
        PostSurvey,
        Survey_socpref,
        Survey_personal,
        Survey_final,
        FinalResults,
        Final,
    ]
