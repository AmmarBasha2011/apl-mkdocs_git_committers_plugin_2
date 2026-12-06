"""مولّد تلقائياً — مكتبة mkdocs_git_committers_plugin_2 لـ APL.

مكتبة mkdocs_git_committers_plugin_2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_git_committers_plugin_2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_GIT_COMMITTERS_PLUGIN_2_FUNCS = {
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_استثناء_استثناء": "mkdocs_git_committers_plugin_2.exclude.exclude",
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_بلوجين_جيت_كوميتيرس_بلوجين": "mkdocs_git_committers_plugin_2.plugin.GitCommittersPlugin",
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_بلوجين_جيت_كوميتيرس_بلوجين_جلب_كونتريبوتورس_إلى_ملف": "mkdocs_git_committers_plugin_2.plugin.GitCommittersPlugin.get_contributors_to_file",
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_بلوجين_جيت_كوميتيرس_بلوجين_عند_إعداد": "mkdocs_git_committers_plugin_2.plugin.GitCommittersPlugin.on_config",
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_بلوجين_جيت_كوميتيرس_بلوجين_عند_باج_كونتيكست": "mkdocs_git_committers_plugin_2.plugin.GitCommittersPlugin.on_page_context",
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_بلوجين_جيت_كوميتيرس_بلوجين_عند_بر_بويلد": "mkdocs_git_committers_plugin_2.plugin.GitCommittersPlugin.on_pre_build",
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_بلوجين_جيت_كوميتيرس_بلوجين_عند_بوست_بويلد": "mkdocs_git_committers_plugin_2.plugin.GitCommittersPlugin.on_post_build",
    "مكدوكس_جيت_كوميتيرس_بلوجين_2_بلوجين_جيت_كوميتيرس_بلوجين_قائمة_كونتريبوتورس": "mkdocs_git_committers_plugin_2.plugin.GitCommittersPlugin.list_contributors",
}

MKDOCS_GIT_COMMITTERS_PLUGIN_2_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_git_committers_plugin_2', 'mkdocs_git_committers_plugin_2.exclude', 'mkdocs_git_committers_plugin_2.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_git_committers_plugin_2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_GIT_COMMITTERS_PLUGIN_2_HELP = [
    "# mkdocs_git_committers_plugin_2 - مكتبة mkdocs_git_committers_plugin_2 للغة APL",
]

_MKDOCS_GIT_COMMITTERS_PLUGIN_2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_git_committers_plugin_2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_GIT_COMMITTERS_PLUGIN_2_CONSTS:
        return MKDOCS_GIT_COMMITTERS_PLUGIN_2_CONSTS[word]
    if word in MKDOCS_GIT_COMMITTERS_PLUGIN_2_FUNCS:
        return MKDOCS_GIT_COMMITTERS_PLUGIN_2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_GIT_COMMITTERS_PLUGIN_2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_GIT_COMMITTERS_PLUGIN_2_TOKEN.sub(_mkdocs_git_committers_plugin_2_replace, text)
