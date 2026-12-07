"""مولّد تلقائياً — مكتبة aliyun_python_sdk_sts لـ APL.

مكتبة aliyunsdksts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aliyunsdksts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIYUN_PYTHON_SDK_STS_FUNCS = {
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_جلب_بوليسي": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.get_Policy",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_جلب_دوراتيون_ثوانٍ": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.get_DurationSeconds",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_جلب_رول_ارن": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.get_RoleArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_جلب_رول_سيسيون_اسم": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.get_RoleSessionName",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_جلب_ساورك_يدينتيتي": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.get_SourceIdentity",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_جلب_يكستيرنال_يد": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.get_ExternalId",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_ضبط_بوليسي": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.set_Policy",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_ضبط_دوراتيون_ثوانٍ": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.set_DurationSeconds",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_ضبط_رول_ارن": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.set_RoleArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_ضبط_رول_سيسيون_اسم": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.set_RoleSessionName",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_ضبط_ساورك_يدينتيتي": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.set_SourceIdentity",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ريكويست_اسوم_رول_ريكويست_ضبط_يكستيرنال_يد": "aliyunsdksts.request.v20150401.AssumeRoleRequest.AssumeRoleRequest.set_ExternalId",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_جلب_OIDC_بروفيدير_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.get_OIDCProviderArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_جلب_OIDC_توكين": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.get_OIDCToken",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_جلب_بوليسي": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.get_Policy",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_جلب_دوراتيون_ثوانٍ": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.get_DurationSeconds",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_جلب_رول_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.get_RoleArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_جلب_رول_سيسيون_اسم": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.get_RoleSessionName",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_ضبط_OIDC_بروفيدير_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.set_OIDCProviderArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_ضبط_OIDC_توكين": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.set_OIDCToken",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_ضبط_بوليسي": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.set_Policy",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_ضبط_دوراتيون_ثوانٍ": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.set_DurationSeconds",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_ضبط_رول_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.set_RoleArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_OIDC_ريكويست_اسوم_رول_ويث_OIDC_ريكويست_ضبط_رول_سيسيون_اسم": "aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest.AssumeRoleWithOIDCRequest.set_RoleSessionName",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_جلب_SAML_اسيرتيون": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.get_SAMLAssertion",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_جلب_SAML_بروفيدير_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.get_SAMLProviderArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_جلب_بوليسي": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.get_Policy",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_جلب_دوراتيون_ثوانٍ": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.get_DurationSeconds",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_جلب_رول_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.get_RoleArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_ضبط_SAML_اسيرتيون": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.set_SAMLAssertion",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_ضبط_SAML_بروفيدير_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.set_SAMLProviderArn",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_ضبط_بوليسي": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.set_Policy",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_ضبط_دوراتيون_ثوانٍ": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.set_DurationSeconds",
    "اليونسدكستس_ريكويست_ف_20150401_اسوم_رول_ويث_SAML_ريكويست_اسوم_رول_ويث_SAML_ريكويست_ضبط_رول_ارن": "aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest.AssumeRoleWithSAMLRequest.set_RoleArn",
    "اليونسدكستس_ريكويست_ف_20150401_جلب_كالير_يدينتيتي_ريكويست_جلب_كالير_يدينتيتي_ريكويست": "aliyunsdksts.request.v20150401.GetCallerIdentityRequest.GetCallerIdentityRequest",
    "اليونسدكستس_يندبوينت_يندبوينت_بيانات": "aliyunsdksts.endpoint.EndpointData",
    "اليونسدكستس_يندبوينت_يندبوينت_بيانات_جلب_يندبوينت_ريجيونال": "aliyunsdksts.endpoint.EndpointData.getEndpointRegional",
    "اليونسدكستس_يندبوينت_يندبوينت_بيانات_جلب_يندبوينت_طبّق": "aliyunsdksts.endpoint.EndpointData.getEndpointMap",
}

ALIYUN_PYTHON_SDK_STS_CONSTS = {
}

IMPORT_MODULES = ['aliyunsdksts', 'aliyunsdksts.endpoint', 'aliyunsdksts.request.v20150401.AssumeRoleRequest', 'aliyunsdksts.request.v20150401.AssumeRoleWithOIDCRequest', 'aliyunsdksts.request.v20150401.AssumeRoleWithSAMLRequest', 'aliyunsdksts.request.v20150401.GetCallerIdentityRequest']
IMPORT_CHECK = r"(?<![\w.])(?:aliyunsdksts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIYUN_PYTHON_SDK_STS_HELP = [
    "# aliyun_python_sdk_sts - مكتبة aliyunsdksts للغة APL",
]

_ALIYUN_PYTHON_SDK_STS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aliyun_python_sdk_sts_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIYUN_PYTHON_SDK_STS_CONSTS:
        return ALIYUN_PYTHON_SDK_STS_CONSTS[word]
    if word in ALIYUN_PYTHON_SDK_STS_FUNCS:
        return ALIYUN_PYTHON_SDK_STS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIYUN_PYTHON_SDK_STS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIYUN_PYTHON_SDK_STS_TOKEN.sub(_aliyun_python_sdk_sts_replace, text)
