"""مولّد تلقائياً — مكتبة netdes لـ APL.

مكتبة NetDes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية NetDes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NETDES_FUNCS = {
    "نيت_ديس_نيت_ديس_CV_تونينج": "NetDes.NetDes.CV_tuning",
    "نيت_ديس_نيت_ديس_CV_فيت": "NetDes.NetDes.CV_fit",
    "نيت_ديس_نيت_ديس_MSE_احذف_فيتينج": "NetDes.NetDes.MSE_delete_fitting",
    "نيت_ديس_نيت_ديس_MSE_بين": "NetDes.NetDes.MSE_bin",
    "نيت_ديس_نيت_ديس_MSE_توب": "NetDes.NetDes.MSE_top",
    "نيت_ديس_نيت_ديس_MSE_ست_بوينت": "NetDes.NetDes.MSE_stPoint",
    "نيت_ديس_نيت_ديس_احذف_جراوبس": "NetDes.NetDes.remove_groups",
    "نيت_ديس_نيت_ديس_احذف_صحيح": "NetDes.NetDes.delete_int",
    "نيت_ديس_نيت_ديس_احذف_صحيح_2": "NetDes.NetDes.delete_int2",
    "نيت_ديس_نيت_ديس_باراميتير_فيتينج": "NetDes.NetDes.parameter_fitting",
    "نيت_ديس_نيت_ديس_باونداري": "NetDes.NetDes.boundary",
    "نيت_ديس_نيت_ديس_بروسيس_تف": "NetDes.NetDes.process_tf",
    "نيت_ديس_نيت_ديس_بروسيس_جين_يكسبريسيون": "NetDes.NetDes.process_gene_expression",
    "نيت_ديس_نيت_ديس_بلوت_تسلسل_فس_يدجيس": "NetDes.NetDes.plot_sequence_vs_edges",
    "نيت_ديس_نيت_ديس_بلوت_نيتورك_ريسولتس": "NetDes.NetDes.plot_network_results",
    "نيت_ديس_نيت_ديس_بوير_من_تو": "NetDes.NetDes.power_of_two",
    "نيت_ديس_نيت_ديس_ترانستولوج_2": "NetDes.NetDes.transtolog2",
    "نيت_ديس_نيت_ديس_تشيكست_بوينتس": "NetDes.NetDes.checkstPoints",
    "نيت_ديس_نيت_ديس_تو_جين_دريفينج": "NetDes.NetDes.two_gene_driving",
    "نيت_ديس_نيت_ديس_تونينج": "NetDes.NetDes.tuning",
    "نيت_ديس_نيت_ديس_جلب_ارجس": "NetDes.NetDes.get_args",
    "نيت_ديس_نيت_ديس_جلب_ارجس_2": "NetDes.NetDes.get_args2",
    "نيت_ديس_نيت_ديس_جلب_ارجس_ويثاوتينبوت": "NetDes.NetDes.get_args_withoutinput",
    "نيت_ديس_نيت_ديس_جلب_توافيق": "NetDes.NetDes.get_combinations",
    "نيت_ديس_نيت_ديس_جيتاري": "NetDes.NetDes.getarray",
    "نيت_ديس_نيت_ديس_جيتاري_2": "NetDes.NetDes.getarray2",
    "نيت_ديس_نيت_ديس_جيتاري_3": "NetDes.NetDes.getarray3",
    "نيت_ديس_نيت_ديس_جينيرات_سام_مدى": "NetDes.NetDes.generate_same_range",
    "نيت_ديس_نيت_ديس_دريفينج_ريسولتس": "NetDes.NetDes.driving_results",
    "نيت_ديس_نيت_ديس_ديناميك_1": "NetDes.NetDes.dynamic1",
    "نيت_ديس_نيت_ديس_ديناميك_1_1_جين": "NetDes.NetDes.dynamic1_1gene",
    "نيت_ديس_نيت_ديس_ديناميك_2": "NetDes.NetDes.dynamic2",
    "نيت_ديس_نيت_ديس_ديناميك_2_1_جين": "NetDes.NetDes.dynamic2_1gene",
    "نيت_ديس_نيت_ديس_ديناميك_توت": "NetDes.NetDes.dynamic_tot",
    "نيت_ديس_نيت_ديس_ديناميك_سينجليجين": "NetDes.NetDes.dynamic_singlegene",
    "نيت_ديس_نيت_ديس_ريجولات_تيرم": "NetDes.NetDes.regulate_term",
    "نيت_ديس_نيت_ديس_ساف_كومبينيد_نيتورك": "NetDes.NetDes.save_combined_network",
    "نيت_ديس_نيت_ديس_سبريسولتس_جد": "NetDes.NetDes.spresults_find",
    "نيت_ديس_نيت_ديس_ست_بوينتس": "NetDes.NetDes.stPoints",
    "نيت_ديس_نيت_ديس_ست_بوينتس_2": "NetDes.NetDes.stPoints2",
    "نيت_ديس_نيت_ديس_ستبوينتس_نومس": "NetDes.NetDes.stpoints_nums",
    "نيت_ديس_نيت_ديس_سكال_اري": "NetDes.NetDes.scale_array",
    "نيت_ديس_نيت_ديس_سكال_اري_2": "NetDes.NetDes.scale_array2",
    "نيت_ديس_نيت_ديس_سيرتش_قائمة": "NetDes.NetDes.search_list",
    "نيت_ديس_نيت_ديس_سيليكتسيل": "NetDes.NetDes.selectcell",
    "نيت_ديس_نيت_ديس_فموديل_واحد_هيلتيست": "NetDes.NetDes.fmodelOneHilltest",
    "نيت_ديس_نيت_ديس_فموديل_واحد_هيلتيستو": "NetDes.NetDes.fmodelOneHilltestw",
    "نيت_ديس_نيت_ديس_فموديلويثاوتينبوت": "NetDes.NetDes.fmodelwithoutinput",
    "نيت_ديس_نيت_ديس_فيت_ريسولتس": "NetDes.NetDes.fit_results",
    "نيت_ديس_نيت_ديس_فيت_ويثاوتينبوت": "NetDes.NetDes.Fit_withoutinput",
    "نيت_ديس_نيت_ديس_كوتناري": "NetDes.NetDes.cutnarray",
    "نيت_ديس_نيت_ديس_كونسيس_تيست": "NetDes.NetDes.consis_test",
    "نيت_ديس_نيت_ديس_لامليست": "NetDes.NetDes.lamlist",
    "نيت_ديس_نيت_ديس_مجموع_ليستس": "NetDes.NetDes.sum_lists",
    "نيت_ديس_نيت_ديس_موديل_ديناميك": "NetDes.NetDes.model_dynamic",
    "نيت_ديس_نيت_ديس_موديل_هيل": "NetDes.NetDes.modelHill",
    "نيت_ديس_نيت_ديس_مولتيبلي_قائمة": "NetDes.NetDes.multiply_list",
    "نيت_ديس_نيت_ديس_واحد_جين_دريفينج": "NetDes.NetDes.one_gene_driving",
    "نيت_ديس_نيت_ديس_وفيند": "NetDes.NetDes.wfind",
    "نيت_ديس_نيت_ديس_ينبوتس_فونك": "NetDes.NetDes.inputs_func",
    "نيت_ديس_نيت_ديس_ينتيراكتيونس_تيست": "NetDes.NetDes.interactions_test",
    "نيت_ديس_نيت_ديس_ينفلوينك": "NetDes.NetDes.influence",
    "نيت_ديس_نيت_ديس_ينفلوينك_2": "NetDes.NetDes.influence2",
}

NETDES_CONSTS = {
}

IMPORT_MODULES = ['NetDes', 'NetDes.NetDes']
IMPORT_CHECK = r"(?<![\w.])(?:NetDes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NETDES_HELP = [
    "# netdes - مكتبة NetDes للغة APL",
]

_NETDES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _netdes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NETDES_CONSTS:
        return NETDES_CONSTS[word]
    if word in NETDES_FUNCS:
        return NETDES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NETDES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NETDES_TOKEN.sub(_netdes_replace, text)
