"""مولّد تلقائياً — مكتبة tailpyscss لـ APL.

مكتبة tailpyscss للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tailpyscss، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TAILPYSCSS_FUNCS = {
    "تيلبيسكس_بويلدير_كومبيل_سكس": "tailpyscss.builder.compile_scss",
    "تيلبيسكس_جينيراتور_جينيرات_وتيليتيس": "tailpyscss.generator.generate_utilities",
    "تيلبيسكس_جينيراتورس_أساس_وتيليتي_جينيراتور": "tailpyscss.generators.base.UtilityGenerator",
    "تيلبيسكس_جينيراتورس_أساس_وتيليتي_جينيراتور_جينيرات": "tailpyscss.generators.base.UtilityGenerator.generate",
    "تيلبيسكس_جينيراتورس_بورديرس_بورديرس_جينيراتور": "tailpyscss.generators.borders.BordersGenerator",
    "تيلبيسكس_جينيراتورس_بورديرس_بورديرس_جينيراتور_جينيرات": "tailpyscss.generators.borders.BordersGenerator.generate",
    "تيلبيسكس_جينيراتورس_تيبوجرافي_تيبوجرافي_جينيراتور": "tailpyscss.generators.typography.TypographyGenerator",
    "تيلبيسكس_جينيراتورس_تيبوجرافي_تيبوجرافي_جينيراتور_جينيرات": "tailpyscss.generators.typography.TypographyGenerator.generate",
    "تيلبيسكس_جينيراتورس_سباسينج_سباسينج_جينيراتور": "tailpyscss.generators.spacing.SpacingGenerator",
    "تيلبيسكس_جينيراتورس_سباسينج_سباسينج_جينيراتور_جينيرات": "tailpyscss.generators.spacing.SpacingGenerator.generate",
    "تيلبيسكس_جينيراتورس_كولورس_كولور_جينيراتور": "tailpyscss.generators.colors.ColorGenerator",
    "تيلبيسكس_جينيراتورس_كولورس_كولور_جينيراتور_جينيرات": "tailpyscss.generators.colors.ColorGenerator.generate",
    "تيلبيسكس_جينيراتورس_لياوت_لياوت_جينيراتور": "tailpyscss.generators.layout.LayoutGenerator",
    "تيلبيسكس_جينيراتورس_لياوت_لياوت_جينيراتور_جينيرات": "tailpyscss.generators.layout.LayoutGenerator.generate",
    "تيلبيسكس_جينيراتورس_يفيكتس_يفيكتس_جينيراتور": "tailpyscss.generators.effects.EffectsGenerator",
    "تيلبيسكس_جينيراتورس_يفيكتس_يفيكتس_جينيراتور_جينيرات": "tailpyscss.generators.effects.EffectsGenerator.generate",
    "تيلبيسكس_سكانير_كونتيكست_سكانير": "tailpyscss.scanner.ContextScanner",
    "تيلبيسكس_سكانير_كونتيكست_سكانير_سكان": "tailpyscss.scanner.ContextScanner.scan",
    "تيلبيسكس_سكانير_كونتيكست_سكانير_سكان_ملف": "tailpyscss.scanner.ContextScanner.scan_file",
    "تيلبيسكس_كلي_كور_إعداد_حمّل_إعداد": "tailpyscss.cli.core.config.load_config",
    "تيلبيسكس_كلي_كور_إعداد_سانيتيز_إعداد": "tailpyscss.cli.core.config.sanitize_config",
    "تيلبيسكس_كلي_كور_بريدج_جينيرات_ثيم_بريدج": "tailpyscss.cli.core.bridge.generate_theme_bridge",
    "تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_جلب_إعداد_هاش": "tailpyscss.cli.core.cache.get_config_hash",
    "تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_حمّل_ذاكرة_مؤقتة": "tailpyscss.cli.core.cache.load_cache",
    "تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_ساف_ذاكرة_مؤقتة": "tailpyscss.cli.core.cache.save_cache",
    "تيلبيسكس_كلي_كور_سيكوريتي_سانيتيز_كس_قيمة": "tailpyscss.cli.core.security.sanitize_css_value",
    "تيلبيسكس_كلي_كوماندس_بويلد_بويلد_بروجيكت": "tailpyscss.cli.commands.build.build_project",
    "تيلبيسكس_كلي_كوماندس_واتش_واتش_بروجيكت": "tailpyscss.cli.commands.watch.watch_project",
    "تيلبيسكس_كلي_كوماندس_ينيت_ينيت_بروجيكت": "tailpyscss.cli.commands.init.init_project",
    "تيلبيسكس_وي_شورتكوتس_افاتار": "tailpyscss.ui.shortcuts.Avatar",
    "تيلبيسكس_وي_شورتكوتس_اكورديون": "tailpyscss.ui.shortcuts.Accordion",
    "تيلبيسكس_وي_شورتكوتس_اليرت": "tailpyscss.ui.shortcuts.Alert",
    "تيلبيسكس_وي_شورتكوتس_باجيناتيون": "tailpyscss.ui.shortcuts.Pagination",
    "تيلبيسكس_وي_شورتكوتس_بادج": "tailpyscss.ui.shortcuts.Badge",
    "تيلبيسكس_وي_شورتكوتس_بروجريس": "tailpyscss.ui.shortcuts.Progress",
    "تيلبيسكس_وي_شورتكوتس_بريدكرومب": "tailpyscss.ui.shortcuts.Breadcrumb",
    "تيلبيسكس_وي_شورتكوتس_بوبوفير": "tailpyscss.ui.shortcuts.Popover",
    "تيلبيسكس_وي_شورتكوتس_بوتون": "tailpyscss.ui.shortcuts.Button",
    "تيلبيسكس_وي_شورتكوتس_تابس": "tailpyscss.ui.shortcuts.Tabs",
    "تيلبيسكس_وي_شورتكوتس_تابل": "tailpyscss.ui.shortcuts.Table",
    "تيلبيسكس_وي_شورتكوتس_تشيكبوكس": "tailpyscss.ui.shortcuts.Checkbox",
    "تيلبيسكس_وي_شورتكوتس_توست": "tailpyscss.ui.shortcuts.Toast",
    "تيلبيسكس_وي_شورتكوتس_تولتيب": "tailpyscss.ui.shortcuts.Tooltip",
    "تيلبيسكس_وي_شورتكوتس_تيكستاري": "tailpyscss.ui.shortcuts.Textarea",
    "تيلبيسكس_وي_شورتكوتس_دروبدون": "tailpyscss.ui.shortcuts.Dropdown",
    "تيلبيسكس_وي_شورتكوتس_راديو": "tailpyscss.ui.shortcuts.Radio",
    "تيلبيسكس_وي_شورتكوتس_سبينير": "tailpyscss.ui.shortcuts.Spinner",
    "تيلبيسكس_وي_شورتكوتس_سويتش": "tailpyscss.ui.shortcuts.Switch",
    "تيلبيسكس_وي_شورتكوتس_سيديبار": "tailpyscss.ui.shortcuts.Sidebar",
    "تيلبيسكس_وي_شورتكوتس_سيليكت": "tailpyscss.ui.shortcuts.Select",
    "تيلبيسكس_وي_شورتكوتس_فوتير": "tailpyscss.ui.shortcuts.Footer",
    "تيلبيسكس_وي_شورتكوتس_كارد": "tailpyscss.ui.shortcuts.Card",
    "تيلبيسكس_وي_شورتكوتس_لابيل": "tailpyscss.ui.shortcuts.Label",
    "تيلبيسكس_وي_شورتكوتس_مدى": "tailpyscss.ui.shortcuts.Range",
    "تيلبيسكس_وي_شورتكوتس_ملف": "tailpyscss.ui.shortcuts.File",
    "تيلبيسكس_وي_شورتكوتس_مودال": "tailpyscss.ui.shortcuts.Modal",
    "تيلبيسكس_وي_شورتكوتس_نافبار": "tailpyscss.ui.shortcuts.Navbar",
    "تيلبيسكس_وي_شورتكوتس_هيرو": "tailpyscss.ui.shortcuts.Hero",
    "تيلبيسكس_وي_شورتكوتس_ينبوت": "tailpyscss.ui.shortcuts.Input",
    "تيلبيسكس_وي_كور_UI_كومبونينت": "tailpyscss.ui.core.UIComponent",
    "تيلبيسكس_وي_كور_UI_كومبونينت_ريندير": "tailpyscss.ui.core.UIComponent.render",
}

TAILPYSCSS_CONSTS = {
    "تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_CACHE_FILE": "tailpyscss.cli.core.cache.CACHE_FILE",
}

IMPORT_MODULES = ['tailpyscss', 'tailpyscss.builder', 'tailpyscss.cli.commands.build', 'tailpyscss.cli.commands.init', 'tailpyscss.cli.commands.watch', 'tailpyscss.cli.core.bridge', 'tailpyscss.cli.core.cache', 'tailpyscss.cli.core.config', 'tailpyscss.cli.core.security', 'tailpyscss.cli.main', 'tailpyscss.generator', 'tailpyscss.generators.base', 'tailpyscss.generators.borders', 'tailpyscss.generators.colors', 'tailpyscss.generators.effects', 'tailpyscss.generators.layout', 'tailpyscss.generators.spacing', 'tailpyscss.generators.typography', 'tailpyscss.scanner', 'tailpyscss.ui.core', 'tailpyscss.ui.shortcuts']
IMPORT_CHECK = r"(?<![\w.])(?:tailpyscss)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TAILPYSCSS_HELP = [
    "# tailpyscss - مكتبة tailpyscss للغة APL",
]

_TAILPYSCSS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tailpyscss_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TAILPYSCSS_CONSTS:
        return TAILPYSCSS_CONSTS[word]
    if word in TAILPYSCSS_FUNCS:
        return TAILPYSCSS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TAILPYSCSS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TAILPYSCSS_TOKEN.sub(_tailpyscss_replace, text)
