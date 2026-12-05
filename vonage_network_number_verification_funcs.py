"""مولّد تلقائياً — مكتبة vonage_network_number_verification لـ APL.

مكتبة vonage_network_number_verification للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_network_number_verification، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_NETWORK_NUMBER_VERIFICATION_FUNCS = {
    "فوناج_نيتورك_رقم_فيريفيكاتيون_رقم_فيريفيكاتيون_نيتورك_رقم_فيريفيكاتيون": "vonage_network_number_verification.number_verification.NetworkNumberVerification",
    "فوناج_نيتورك_رقم_فيريفيكاتيون_رقم_فيريفيكاتيون_نيتورك_رقم_فيريفيكاتيون_جلب_ويدك_ورل": "vonage_network_number_verification.number_verification.NetworkNumberVerification.get_oidc_url",
    "فوناج_نيتورك_رقم_فيريفيكاتيون_رقم_فيريفيكاتيون_نيتورك_رقم_فيريفيكاتيون_فيريفي": "vonage_network_number_verification.number_verification.NetworkNumberVerification.verify",
    "فوناج_نيتورك_رقم_فيريفيكاتيون_ريسبونسيس_رقم_فيريفيكاتيون_ريسبونس": "vonage_network_number_verification.responses.NumberVerificationResponse",
    "فوناج_نيتورك_رقم_فيريفيكاتيون_ريكويستس_رقم_فيريفيكاتيون_ريكويست": "vonage_network_number_verification.requests.NumberVerificationRequest",
    "فوناج_نيتورك_رقم_فيريفيكاتيون_ريكويستس_رقم_فيريفيكاتيون_ريكويست_تشيك_فقط_واحد_فون_رقم": "vonage_network_number_verification.requests.NumberVerificationRequest.check_only_one_phone_number",
    "فوناج_نيتورك_رقم_فيريفيكاتيون_يرورس_نيتورك_رقم_فيريفيكاتيون_خطأ": "vonage_network_number_verification.errors.NetworkNumberVerificationError",
}

VONAGE_NETWORK_NUMBER_VERIFICATION_CONSTS = {
}

IMPORT_MODULES = ['vonage_network_number_verification', 'vonage_network_number_verification.errors', 'vonage_network_number_verification.number_verification', 'vonage_network_number_verification.requests', 'vonage_network_number_verification.responses']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_network_number_verification)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_NETWORK_NUMBER_VERIFICATION_HELP = [
    "# vonage_network_number_verification - مكتبة vonage_network_number_verification للغة APL",
]

_VONAGE_NETWORK_NUMBER_VERIFICATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_network_number_verification_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_NETWORK_NUMBER_VERIFICATION_CONSTS:
        return VONAGE_NETWORK_NUMBER_VERIFICATION_CONSTS[word]
    if word in VONAGE_NETWORK_NUMBER_VERIFICATION_FUNCS:
        return VONAGE_NETWORK_NUMBER_VERIFICATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_NETWORK_NUMBER_VERIFICATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_NETWORK_NUMBER_VERIFICATION_TOKEN.sub(_vonage_network_number_verification_replace, text)
