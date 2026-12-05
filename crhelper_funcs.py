"""مولّد تلقائياً — مكتبة crhelper لـ APL.

مكتبة crhelper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crhelper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRHELPER_FUNCS = {
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك": "crhelper.resource_helper.CfnResource",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_إنشاء": "crhelper.resource_helper.CfnResource.create",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_احذف": "crhelper.resource_helper.CfnResource.delete",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_بول_إنشاء": "crhelper.resource_helper.CfnResource.poll_create",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_بول_احذف": "crhelper.resource_helper.CfnResource.poll_delete",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_بول_حدّث": "crhelper.resource_helper.CfnResource.poll_update",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_جينيرات_فيسيكال_يد": "crhelper.resource_helper.CfnResource.generate_physical_id",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_حدّث": "crhelper.resource_helper.CfnResource.update",
    "كرهيلبير_ريساورك_هيلبير_كفن_ريساورك_ينيت_فيلور": "crhelper.resource_helper.CfnResource.init_failure",
    "كرهيلبير_سجل_هيلبير_جسون_فورماتير": "crhelper.log_helper.JsonFormatter",
    "كرهيلبير_سجل_هيلبير_جسون_فورماتير_فورمات": "crhelper.log_helper.JsonFormatter.format",
    "كرهيلبير_سجل_هيلبير_سيتوب": "crhelper.log_helper.setup",
}

CRHELPER_CONSTS = {
    "كرهيلبير_ريساورك_هيلبير_سوكسيس": "crhelper.resource_helper.SUCCESS",
    "كرهيلبير_ريساورك_هيلبير_فيليد": "crhelper.resource_helper.FAILED",
    "كرهيلبير_سوكسيس": "crhelper.SUCCESS",
    "كرهيلبير_فيليد": "crhelper.FAILED",
    "كرهيلبير_وتيلس_MAX_ريتريس": "crhelper.utils.MAX_RETRIES",
}

IMPORT_MODULES = ['crhelper', 'crhelper.log_helper', 'crhelper.resource_helper', 'crhelper.utils']
IMPORT_CHECK = r"(?<![\w.])(?:crhelper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRHELPER_HELP = [
    "# crhelper - مكتبة crhelper للغة APL",
]

_CRHELPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crhelper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRHELPER_CONSTS:
        return CRHELPER_CONSTS[word]
    if word in CRHELPER_FUNCS:
        return CRHELPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRHELPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRHELPER_TOKEN.sub(_crhelper_replace, text)
