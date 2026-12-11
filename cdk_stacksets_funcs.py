"""مولّد تلقائياً — مكتبة cdk_stacksets لـ APL.

مكتبة cdk_stacksets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cdk_stacksets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CDK_STACKSETS_FUNCS = {
    "كدك_ستاكسيتس_I_ستاك_ضبط": "cdk_stacksets.IStackSet",
    "كدك_ستاكسيتس_اكاونتس_تارجيت_خيارات": "cdk_stacksets.AccountsTargetOptions",
    "كدك_ستاكسيتس_تارجيت_خيارات": "cdk_stacksets.TargetOptions",
    "كدك_ستاكسيتس_ديبلويمينت_نوع": "cdk_stacksets.DeploymentType",
    "كدك_ستاكسيتس_ديبلويمينت_نوع_سيرفيك_ماناجيد": "cdk_stacksets.DeploymentType.service_managed",
    "كدك_ستاكسيتس_ديبلويمينت_نوع_سيلف_ماناجيد": "cdk_stacksets.DeploymentType.self_managed",
    "كدك_ستاكسيتس_ريجيون_كونكورينسي_نوع": "cdk_stacksets.RegionConcurrencyType",
    "كدك_ستاكسيتس_ستاك_ضبط": "cdk_stacksets.StackSet",
    "كدك_ستاكسيتس_ستاك_ضبط_أضف_تارجيت": "cdk_stacksets.StackSet.add_target",
    "كدك_ستاكسيتس_ستاك_ضبط_بروبس": "cdk_stacksets.StackSetProps",
    "كدك_ستاكسيتس_ستاك_ضبط_تارجيت": "cdk_stacksets.StackSetTarget",
    "كدك_ستاكسيتس_ستاك_ضبط_تارجيت_فروم_اكاونتس": "cdk_stacksets.StackSetTarget.from_accounts",
    "كدك_ستاكسيتس_ستاك_ضبط_تارجيت_فروم_ورجانيزاتيونال_ونيتس": "cdk_stacksets.StackSetTarget.from_organizational_units",
    "كدك_ستاكسيتس_ستاك_ضبط_تيمبلات": "cdk_stacksets.StackSetTemplate",
    "كدك_ستاكسيتس_ستاك_ضبط_تيمبلات_فروم_ستاك_ضبط_ستاك": "cdk_stacksets.StackSetTemplate.from_stack_set_stack",
    "كدك_ستاكسيتس_ستاك_ضبط_ستاك": "cdk_stacksets.StackSetStack",
    "كدك_ستاكسيتس_ستاك_ضبط_ستاك_بروبس": "cdk_stacksets.StackSetStackProps",
    "كدك_ستاكسيتس_ستاك_ضبط_ستاك_سينثيسيزير": "cdk_stacksets.StackSetStackSynthesizer",
    "كدك_ستاكسيتس_ستاك_ضبط_ستاك_سينثيسيزير_أضف_دوكير_يماج_اسيت": "cdk_stacksets.StackSetStackSynthesizer.add_docker_image_asset",
    "كدك_ستاكسيتس_ستاك_ضبط_ستاك_سينثيسيزير_أضف_ملف_اسيت": "cdk_stacksets.StackSetStackSynthesizer.add_file_asset",
    "كدك_ستاكسيتس_ستاك_ضبط_ستاك_سينثيسيزير_سينثيسيز": "cdk_stacksets.StackSetStackSynthesizer.synthesize",
    "كدك_ستاكسيتس_سيرفيك_ماناجيد_خيارات": "cdk_stacksets.ServiceManagedOptions",
    "كدك_ستاكسيتس_سيلف_ماناجيد_خيارات": "cdk_stacksets.SelfManagedOptions",
    "كدك_ستاكسيتس_كابابيليتي": "cdk_stacksets.Capability",
    "كدك_ستاكسيتس_وبيراتيون_بريفيرينسيس": "cdk_stacksets.OperationPreferences",
    "كدك_ستاكسيتس_ورجانيزاتيونس_تارجيت_خيارات": "cdk_stacksets.OrganizationsTargetOptions",
}

CDK_STACKSETS_CONSTS = {
}

IMPORT_MODULES = ['cdk_stacksets']
IMPORT_CHECK = r"(?<![\w.])(?:cdk_stacksets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CDK_STACKSETS_HELP = [
    "# cdk_stacksets - مكتبة cdk_stacksets للغة APL",
]

_CDK_STACKSETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cdk_stacksets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CDK_STACKSETS_CONSTS:
        return CDK_STACKSETS_CONSTS[word]
    if word in CDK_STACKSETS_FUNCS:
        return CDK_STACKSETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CDK_STACKSETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CDK_STACKSETS_TOKEN.sub(_cdk_stacksets_replace, text)
