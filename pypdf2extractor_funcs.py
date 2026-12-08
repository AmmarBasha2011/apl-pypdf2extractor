"""مولّد تلقائياً — مكتبة pypdf2extractor لـ APL.

مكتبة pypdf2extractor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypdf2extractor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPDF2EXTRACTOR_FUNCS = {
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_PDF_يكستراكتيون_خطأ": "pypdf2extractor.pypdf2extractor.PDFExtractionError",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور": "pypdf2extractor.pypdf2extractor.TableExtractor",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_بروسيس_بدف": "pypdf2extractor.pypdf2extractor.TableExtractor.process_pdf",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_ديتيكت_تابليس_اند_نص_ريجيونس": "pypdf2extractor.pypdf2extractor.TableExtractor.detect_tables_and_text_regions",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_ساف_ريسولتس": "pypdf2extractor.pypdf2extractor.TableExtractor.save_results",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_كومبين_تابليس_اند_نص": "pypdf2extractor.pypdf2extractor.TableExtractor.combine_tables_and_text",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_كونفيرت_بدف_إلى_يماجيس": "pypdf2extractor.pypdf2extractor.TableExtractor.convert_pdf_to_images",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_يكستراكت_تابليس": "pypdf2extractor.pypdf2extractor.TableExtractor.extract_tables",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_يكستراكت_نص": "pypdf2extractor.pypdf2extractor.TableExtractor.extract_text",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تسجيل_سيتوب": "pypdf2extractor.pypdf2extractor.logging_setup",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_مين": "pypdf2extractor.pypdf2extractor.main",
}

PYPDF2EXTRACTOR_CONSTS = {
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_MIN_TABLE_WIDTH_RATIO": "pypdf2extractor.pypdf2extractor.TableExtractor.MIN_TABLE_WIDTH_RATIO",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_MIN_TABLE_هيغت_RATIO": "pypdf2extractor.pypdf2extractor.TableExtractor.MIN_TABLE_HEIGHT_RATIO",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_TABLE_LINE_ثريشولد": "pypdf2extractor.pypdf2extractor.TableExtractor.TABLE_LINE_THRESHOLD",
    "بيبدف_2_يكستراكتور_بيبدف_2_يكستراكتور_تابل_يكستراكتور_افتراضي_DPI": "pypdf2extractor.pypdf2extractor.TableExtractor.DEFAULT_DPI",
}

IMPORT_MODULES = ['pypdf2extractor', 'pypdf2extractor.pypdf2extractor']
IMPORT_CHECK = r"(?<![\w.])(?:pypdf2extractor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPDF2EXTRACTOR_HELP = [
    "# pypdf2extractor - مكتبة pypdf2extractor للغة APL",
]

_PYPDF2EXTRACTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypdf2extractor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPDF2EXTRACTOR_CONSTS:
        return PYPDF2EXTRACTOR_CONSTS[word]
    if word in PYPDF2EXTRACTOR_FUNCS:
        return PYPDF2EXTRACTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPDF2EXTRACTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPDF2EXTRACTOR_TOKEN.sub(_pypdf2extractor_replace, text)
