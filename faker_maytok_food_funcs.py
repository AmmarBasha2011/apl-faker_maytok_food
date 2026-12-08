"""مولّد تلقائياً — مكتبة faker_maytok_food لـ APL.

مكتبة faker_maytok_food للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية faker_maytok_food، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAKER_MAYTOK_FOOD_FUNCS = {
    "فاكير_ميتوك_فود_ديش_ديسكريبتيونس_جينيرات_ديش_ديسكريبتيونس": "faker_maytok_food.dish_descriptions.generate_dish_descriptions",
    "فاكير_ميتوك_فود_ديشيس_جينيرات_ديش": "faker_maytok_food.dishes.generate_dish",
    "فاكير_ميتوك_فود_فود_بروفيدير": "faker_maytok_food.FoodProvider",
    "فاكير_ميتوك_فود_فود_بروفيدير_ديش": "faker_maytok_food.FoodProvider.dish",
    "فاكير_ميتوك_فود_فود_بروفيدير_ديش_ديسكريبتيون": "faker_maytok_food.FoodProvider.dish_description",
    "فاكير_ميتوك_فود_فود_بروفيدير_سبيك": "faker_maytok_food.FoodProvider.spice",
    "فاكير_ميتوك_فود_فود_بروفيدير_سوشي": "faker_maytok_food.FoodProvider.sushi",
    "فاكير_ميتوك_فود_فود_بروفيدير_فرويت": "faker_maytok_food.FoodProvider.fruit",
    "فاكير_ميتوك_فود_فود_بروفيدير_فيجيتابل": "faker_maytok_food.FoodProvider.vegetable",
    "فاكير_ميتوك_فود_فود_بروفيدير_متري_ميسوريمينت": "faker_maytok_food.FoodProvider.metric_measurement",
    "فاكير_ميتوك_فود_فود_بروفيدير_ميسوريمينت": "faker_maytok_food.FoodProvider.measurement",
    "فاكير_ميتوك_فود_فود_بروفيدير_ميسوريمينت_حجم": "faker_maytok_food.FoodProvider.measurement_size",
    "فاكير_ميتوك_فود_فود_بروفيدير_يثنيك_كاتيجوري": "faker_maytok_food.FoodProvider.ethnic_category",
    "فاكير_ميتوك_فود_فود_بروفيدير_ينجريدينت": "faker_maytok_food.FoodProvider.ingredient",
}

FAKER_MAYTOK_FOOD_CONSTS = {
}

IMPORT_MODULES = ['faker_maytok_food', 'faker_maytok_food.dish_descriptions', 'faker_maytok_food.dishes']
IMPORT_CHECK = r"(?<![\w.])(?:faker_maytok_food)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAKER_MAYTOK_FOOD_HELP = [
    "# faker_maytok_food - مكتبة faker_maytok_food للغة APL",
]

_FAKER_MAYTOK_FOOD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _faker_maytok_food_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAKER_MAYTOK_FOOD_CONSTS:
        return FAKER_MAYTOK_FOOD_CONSTS[word]
    if word in FAKER_MAYTOK_FOOD_FUNCS:
        return FAKER_MAYTOK_FOOD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAKER_MAYTOK_FOOD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAKER_MAYTOK_FOOD_TOKEN.sub(_faker_maytok_food_replace, text)
