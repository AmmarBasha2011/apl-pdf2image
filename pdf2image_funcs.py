"""مولّد تلقائياً — مكتبة pdf2image لـ APL.

مكتبة pdf2image للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdf2image، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDF2IMAGE_FUNCS = {
    "بدف_2_يماج_بارسيرس_بارس_بوفير_إلى_بجم": "pdf2image.parsers.parse_buffer_to_pgm",
    "بدف_2_يماج_بارسيرس_بارس_بوفير_إلى_بم": "pdf2image.parsers.parse_buffer_to_ppm",
    "بدف_2_يماج_بارسيرس_بارس_بوفير_إلى_بنج": "pdf2image.parsers.parse_buffer_to_png",
    "بدف_2_يماج_بارسيرس_بارس_بوفير_إلى_جبيج": "pdf2image.parsers.parse_buffer_to_jpeg",
    "بدف_2_يماج_بدف_2_يماج_بدفينفو_فروم_بايتات": "pdf2image.pdf2image.pdfinfo_from_bytes",
    "بدف_2_يماج_بدف_2_يماج_بدفينفو_فروم_مسار": "pdf2image.pdf2image.pdfinfo_from_path",
    "بدف_2_يماج_بدف_2_يماج_كونفيرت_فروم_بايتات": "pdf2image.pdf2image.convert_from_bytes",
    "بدف_2_يماج_بدف_2_يماج_كونفيرت_فروم_مسار": "pdf2image.pdf2image.convert_from_path",
    "بدف_2_يماج_جينيراتورس_ثريد_ساف_جينيراتور": "pdf2image.generators.ThreadSafeGenerator",
    "بدف_2_يماج_جينيراتورس_ثريدساف": "pdf2image.generators.threadsafe",
    "بدف_2_يماج_يكسيبتيونس_PDF_باج_عدد_خطأ": "pdf2image.exceptions.PDFPageCountError",
    "بدف_2_يماج_يكسيبتيونس_PDF_بوبلير_مهلة_خطأ": "pdf2image.exceptions.PDFPopplerTimeoutError",
    "بدف_2_يماج_يكسيبتيونس_PDF_سينتاكس_خطأ": "pdf2image.exceptions.PDFSyntaxError",
    "بدف_2_يماج_يكسيبتيونس_PDF_معلومات_نوت_ينستاليد_خطأ": "pdf2image.exceptions.PDFInfoNotInstalledError",
    "بدف_2_يماج_يكسيبتيونس_بوبلير_نوت_ينستاليد_خطأ": "pdf2image.exceptions.PopplerNotInstalledError",
}

PDF2IMAGE_CONSTS = {
    "بدف_2_يماج_بدف_2_يماج_PIPE": "pdf2image.pdf2image.PIPE",
}

IMPORT_MODULES = ['pdf2image', 'pdf2image.exceptions', 'pdf2image.generators', 'pdf2image.parsers', 'pdf2image.pdf2image']
IMPORT_CHECK = r"(?<![\w.])(?:pdf2image)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDF2IMAGE_HELP = [
    "# pdf2image - مكتبة pdf2image للغة APL",
]

_PDF2IMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdf2image_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDF2IMAGE_CONSTS:
        return PDF2IMAGE_CONSTS[word]
    if word in PDF2IMAGE_FUNCS:
        return PDF2IMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDF2IMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDF2IMAGE_TOKEN.sub(_pdf2image_replace, text)
