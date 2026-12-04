"""مولّد تلقائياً — مكتبة purgatory لـ APL.

مكتبة purgatory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية purgatory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PURGATORY_FUNCS = {
    "بورجاتوري_دومين_موديل_حالة": "purgatory.domain.model.State",
    "بورجاتوري_دومين_موديل_حالة_هاندل_استثناء": "purgatory.domain.model.State.handle_exception",
    "بورجاتوري_دومين_موديل_حالة_هاندل_جديد_ريكويست": "purgatory.domain.model.State.handle_new_request",
    "بورجاتوري_دومين_موديل_حالة_هاندل_نهاية_ريكويست": "purgatory.domain.model.State.handle_end_request",
    "بورجاتوري_دومين_موديل_كلوسيد_حالة": "purgatory.domain.model.ClosedState",
    "بورجاتوري_دومين_موديل_كلوسيد_حالة_هاندل_استثناء": "purgatory.domain.model.ClosedState.handle_exception",
    "بورجاتوري_دومين_موديل_كلوسيد_حالة_هاندل_جديد_ريكويست": "purgatory.domain.model.ClosedState.handle_new_request",
    "بورجاتوري_دومين_موديل_كلوسيد_حالة_هاندل_نهاية_ريكويست": "purgatory.domain.model.ClosedState.handle_end_request",
    "بورجاتوري_دومين_موديل_كونتيكست": "purgatory.domain.model.Context",
    "بورجاتوري_دومين_موديل_كونتيكست_ريكوفير_فيلور": "purgatory.domain.model.Context.recover_failure",
    "بورجاتوري_دومين_موديل_كونتيكست_ضبط_حالة": "purgatory.domain.model.Context.set_state",
    "بورجاتوري_دومين_موديل_كونتيكست_مارك_فيلور": "purgatory.domain.model.Context.mark_failure",
    "بورجاتوري_دومين_موديل_كونتيكست_هاندل_استثناء": "purgatory.domain.model.Context.handle_exception",
    "بورجاتوري_دومين_موديل_كونتيكست_هاندل_جديد_ريكويست": "purgatory.domain.model.Context.handle_new_request",
    "بورجاتوري_دومين_موديل_كونتيكست_هاندل_نهاية_ريكويست": "purgatory.domain.model.Context.handle_end_request",
    "بورجاتوري_دومين_موديل_هالف_وبينيد_حالة": "purgatory.domain.model.HalfOpenedState",
    "بورجاتوري_دومين_موديل_هالف_وبينيد_حالة_هاندل_استثناء": "purgatory.domain.model.HalfOpenedState.handle_exception",
    "بورجاتوري_دومين_موديل_هالف_وبينيد_حالة_هاندل_جديد_ريكويست": "purgatory.domain.model.HalfOpenedState.handle_new_request",
    "بورجاتوري_دومين_موديل_هالف_وبينيد_حالة_هاندل_نهاية_ريكويست": "purgatory.domain.model.HalfOpenedState.handle_end_request",
    "بورجاتوري_دومين_موديل_وبينيد_حالة": "purgatory.domain.model.OpenedState",
    "بورجاتوري_دومين_موديل_وبينيد_حالة_هاندل_استثناء": "purgatory.domain.model.OpenedState.handle_exception",
    "بورجاتوري_دومين_موديل_وبينيد_حالة_هاندل_جديد_ريكويست": "purgatory.domain.model.OpenedState.handle_new_request",
    "بورجاتوري_دومين_موديل_وبينيد_حالة_هاندل_نهاية_ريكويست": "purgatory.domain.model.OpenedState.handle_end_request",
    "بورجاتوري_دومين_ميساجيس_أساس_كوماند": "purgatory.domain.messages.base.Command",
    "بورجاتوري_دومين_ميساجيس_أساس_ميساج": "purgatory.domain.messages.base.Message",
    "بورجاتوري_دومين_ميساجيس_أساس_يفينت": "purgatory.domain.messages.base.Event",
    "بورجاتوري_دومين_ميساجيس_كوماندس_إنشاء_سيركويت_بريكير": "purgatory.domain.messages.commands.CreateCircuitBreaker",
    "بورجاتوري_دومين_ميساجيس_يفينتس_سيركويت_بريكير_ريكوفيريد": "purgatory.domain.messages.events.CircuitBreakerRecovered",
    "بورجاتوري_دومين_ميساجيس_يفينتس_سيركويت_بريكير_فيليد": "purgatory.domain.messages.events.CircuitBreakerFailed",
    "بورجاتوري_دومين_ميساجيس_يفينتس_سيركويت_بريكير_كريتيد": "purgatory.domain.messages.events.CircuitBreakerCreated",
    "بورجاتوري_دومين_ميساجيس_يفينتس_كونتيكست_تشانجيد": "purgatory.domain.messages.events.ContextChanged",
}

PURGATORY_CONSTS = {
    "بورجاتوري_دومين_موديل_HALF_وبينيد": "purgatory.domain.model.HALF_OPENED",
    "بورجاتوري_دومين_موديل_كلوسيد": "purgatory.domain.model.CLOSED",
    "بورجاتوري_دومين_موديل_وبينيد": "purgatory.domain.model.OPENED",
}

IMPORT_MODULES = ['purgatory', 'purgatory.domain.messages.base', 'purgatory.domain.messages.commands', 'purgatory.domain.messages.events', 'purgatory.domain.model']
IMPORT_CHECK = r"(?<![\w.])(?:purgatory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PURGATORY_HELP = [
    "# purgatory - مكتبة purgatory للغة APL",
]

_PURGATORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _purgatory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PURGATORY_CONSTS:
        return PURGATORY_CONSTS[word]
    if word in PURGATORY_FUNCS:
        return PURGATORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PURGATORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PURGATORY_TOKEN.sub(_purgatory_replace, text)
