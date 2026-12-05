"""مولّد تلقائياً — مكتبة bbpb لـ APL.

مكتبة blackboxprotobuf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blackboxprotobuf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BBPB_FUNCS = {
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_ثابت_32": "blackboxprotobuf.lib.types.fixed.decode_fixed32",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_ثابت_64": "blackboxprotobuf.lib.types.fixed.decode_fixed64",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_داوبل": "blackboxprotobuf.lib.types.fixed.decode_double",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_ستروكت": "blackboxprotobuf.lib.types.fixed.decode_struct",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_سفيكسيد_32": "blackboxprotobuf.lib.types.fixed.decode_sfixed32",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_سفيكسيد_64": "blackboxprotobuf.lib.types.fixed.decode_sfixed64",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_عشري": "blackboxprotobuf.lib.types.fixed.decode_float",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_ثابت_32": "blackboxprotobuf.lib.types.fixed.encode_fixed32",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_ثابت_64": "blackboxprotobuf.lib.types.fixed.encode_fixed64",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_داوبل": "blackboxprotobuf.lib.types.fixed.encode_double",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_ستروكت": "blackboxprotobuf.lib.types.fixed.encode_struct",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_سفيكسيد_32": "blackboxprotobuf.lib.types.fixed.encode_sfixed32",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_سفيكسيد_64": "blackboxprotobuf.lib.types.fixed.encode_sfixed64",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_عشري": "blackboxprotobuf.lib.types.fixed.encode_float",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_جينيرات_باكيد_ديكودير": "blackboxprotobuf.lib.types.length_delim.generate_packed_decoder",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_جينيرات_باكيد_ينكودير": "blackboxprotobuf.lib.types.length_delim.generate_packed_encoder",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_بايتات": "blackboxprotobuf.lib.types.length_delim.decode_bytes",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_بايتات_هيكس": "blackboxprotobuf.lib.types.length_delim.decode_bytes_hex",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_تاج": "blackboxprotobuf.lib.types.length_delim.decode_tag",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_لينديليم_ميساج": "blackboxprotobuf.lib.types.length_delim.decode_lendelim_message",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_ميساج": "blackboxprotobuf.lib.types.length_delim.decode_message",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_نص": "blackboxprotobuf.lib.types.length_delim.decode_string",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_بايتات": "blackboxprotobuf.lib.types.length_delim.encode_bytes",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_بايتات_هيكس": "blackboxprotobuf.lib.types.length_delim.encode_bytes_hex",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_تاج": "blackboxprotobuf.lib.types.length_delim.encode_tag",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_لينديليم_ميساج": "blackboxprotobuf.lib.types.length_delim.encode_lendelim_message",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_ميساج": "blackboxprotobuf.lib.types.length_delim.encode_message",
    "بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_نص": "blackboxprotobuf.lib.types.length_delim.encode_string",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_زيج_زاج": "blackboxprotobuf.lib.types.varint.decode_zig_zag",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_سفارينت": "blackboxprotobuf.lib.types.varint.decode_svarint",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_فارينت": "blackboxprotobuf.lib.types.varint.decode_varint",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_وفارينت": "blackboxprotobuf.lib.types.varint.decode_uvarint",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_زيج_زاج": "blackboxprotobuf.lib.types.varint.encode_zig_zag",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_سفارينت": "blackboxprotobuf.lib.types.varint.encode_svarint",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_فارينت": "blackboxprotobuf.lib.types.varint.encode_varint",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_وفارينت": "blackboxprotobuf.lib.types.varint.encode_uvarint",
    "بلاكبوكسبروتوبوف_ليب_إعداد_إعداد": "blackboxprotobuf.lib.config.Config",
    "بلاكبوكسبروتوبوف_ليب_إعداد_إعداد_جلب_افتراضي_نوع": "blackboxprotobuf.lib.config.Config.get_default_type",
    "بلاكبوكسبروتوبوف_ليب_ابي_بروتوبوف_إلى_جسون": "blackboxprotobuf.lib.api.protobuf_to_json",
    "بلاكبوكسبروتوبوف_ليب_ابي_بروتوبوف_فروم_جسون": "blackboxprotobuf.lib.api.protobuf_from_json",
    "بلاكبوكسبروتوبوف_ليب_ابي_ديكود_ميساج": "blackboxprotobuf.lib.api.decode_message",
    "بلاكبوكسبروتوبوف_ليب_ابي_رتّب_تيبيديف": "blackboxprotobuf.lib.api.sort_typedef",
    "بلاكبوكسبروتوبوف_ليب_ابي_فاليدات_تيبيديف": "blackboxprotobuf.lib.api.validate_typedef",
    "بلاكبوكسبروتوبوف_ليب_ابي_يكسبورت_بروتوفيل": "blackboxprotobuf.lib.api.export_protofile",
    "بلاكبوكسبروتوبوف_ليب_ابي_يمبورت_بروتوفيل": "blackboxprotobuf.lib.api.import_protofile",
    "بلاكبوكسبروتوبوف_ليب_ابي_ينكود_ميساج": "blackboxprotobuf.lib.api.encode_message",
    "بلاكبوكسبروتوبوف_ليب_بروتوفيل_يكسبورت_بروتو": "blackboxprotobuf.lib.protofile.export_proto",
    "بلاكبوكسبروتوبوف_ليب_بروتوفيل_يمبورت_بروتو": "blackboxprotobuf.lib.protofile.import_proto",
    "بلاكبوكسبروتوبوف_ليب_بيتيبيس_فيلد_ديف_قاموس": "blackboxprotobuf.lib.pytypes.FieldDefDict",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جد_ديكوديرس": "blackboxprotobuf.lib.payloads.find_decoders",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_ديكود_جربك": "blackboxprotobuf.lib.payloads.grpc.decode_grpc",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_هل_جربك": "blackboxprotobuf.lib.payloads.grpc.is_grpc",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_ينكود_جربك": "blackboxprotobuf.lib.payloads.grpc.encode_grpc",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جزيب_ديكود_جزيب": "blackboxprotobuf.lib.payloads.gzip.decode_gzip",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جزيب_هل_جزيب": "blackboxprotobuf.lib.payloads.gzip.is_gzip",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جزيب_ينكود_جزيب": "blackboxprotobuf.lib.payloads.gzip.encode_gzip",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_ديكود_بيلود": "blackboxprotobuf.lib.payloads.decode_payload",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_ينكود_بيلود": "blackboxprotobuf.lib.payloads.encode_payload",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف": "blackboxprotobuf.lib.typedef.FieldDef",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_إلى_قاموس": "blackboxprotobuf.lib.typedef.FieldDef.to_dict",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_التالي_الت_نوع_يد": "blackboxprotobuf.lib.typedef.FieldDef.next_alt_type_id",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_ريسولف_أنواع": "blackboxprotobuf.lib.typedef.FieldDef.resolve_types",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_ريسولف_ميساج_نوع_اسم": "blackboxprotobuf.lib.typedef.FieldDef.resolve_message_type_name",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_فروم_قاموس": "blackboxprotobuf.lib.typedef.FieldDef.from_dict",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_فيلد_مفتاح": "blackboxprotobuf.lib.typedef.FieldDef.field_key",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_لوكوب_فيلد_نوع": "blackboxprotobuf.lib.typedef.FieldDef.lookup_field_type",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_لوكوب_فيلد_نوع_رقم": "blackboxprotobuf.lib.typedef.FieldDef.lookup_field_type_number",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_ماك_موتابل": "blackboxprotobuf.lib.typedef.FieldDef.make_mutable",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف": "blackboxprotobuf.lib.typedef.MutableFieldDef",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_أضف_نوع": "blackboxprotobuf.lib.typedef.MutableFieldDef.add_type",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_ضبط_أنواع": "blackboxprotobuf.lib.typedef.MutableFieldDef.set_types",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_ضبط_فيلد_وردير": "blackboxprotobuf.lib.typedef.MutableFieldDef.set_field_order",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_ضبط_نوع": "blackboxprotobuf.lib.typedef.MutableFieldDef.set_type",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_مارك_ريبيتيد": "blackboxprotobuf.lib.typedef.MutableFieldDef.mark_repeated",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_نوع_ديف": "blackboxprotobuf.lib.typedef.MutableTypeDef",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_نوع_ديف_ضبط_فيلديف": "blackboxprotobuf.lib.typedef.MutableTypeDef.set_fielddef",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف": "blackboxprotobuf.lib.typedef.TypeDef",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_إلى_قاموس": "blackboxprotobuf.lib.typedef.TypeDef.to_dict",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_فروم_قاموس": "blackboxprotobuf.lib.typedef.TypeDef.from_dict",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_لوكوب_فيلديف": "blackboxprotobuf.lib.typedef.TypeDef.lookup_fielddef",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_لوكوب_فيلديف_رقم": "blackboxprotobuf.lib.typedef.TypeDef.lookup_fielddef_number",
    "بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_ماك_موتابل": "blackboxprotobuf.lib.typedef.TypeDef.make_mutable",
    "بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_بروتوفيل_استثناء": "blackboxprotobuf.lib.exceptions.ProtofileException",
    "بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_بلاكبوكس_بروتوبوف_استثناء": "blackboxprotobuf.lib.exceptions.BlackboxProtobufException",
    "بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_بلاكبوكس_بروتوبوف_استثناء_ضبط_مسار": "blackboxprotobuf.lib.exceptions.BlackboxProtobufException.set_path",
    "بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_تيبيديف_استثناء": "blackboxprotobuf.lib.exceptions.TypedefException",
    "بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_ديكودير_استثناء": "blackboxprotobuf.lib.exceptions.DecoderException",
    "بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_ينكودير_استثناء": "blackboxprotobuf.lib.exceptions.EncoderException",
}

BBPB_CONSTS = {
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MAX_سفارينت": "blackboxprotobuf.lib.types.varint.MAX_SVARINT",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MAX_وفارينت": "blackboxprotobuf.lib.types.varint.MAX_UVARINT",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MIN_سفارينت": "blackboxprotobuf.lib.types.varint.MIN_SVARINT",
    "بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MIN_وفارينت": "blackboxprotobuf.lib.types.varint.MIN_UVARINT",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_END_GROUP": "blackboxprotobuf.lib.types.wiretypes.END_GROUP",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_START_GROUP": "blackboxprotobuf.lib.types.wiretypes.START_GROUP",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_طول_ديليميتيد": "blackboxprotobuf.lib.types.wiretypes.LENGTH_DELIMITED",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_فارينت": "blackboxprotobuf.lib.types.wiretypes.VARINT",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_فيكسيد32": "blackboxprotobuf.lib.types.wiretypes.FIXED32",
    "بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_فيكسيد64": "blackboxprotobuf.lib.types.wiretypes.FIXED64",
    "بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_هيدير_LEN": "blackboxprotobuf.lib.payloads.grpc.HEADER_LEN",
}

IMPORT_MODULES = ['blackboxprotobuf', 'blackboxprotobuf.lib.api', 'blackboxprotobuf.lib.config', 'blackboxprotobuf.lib.exceptions', 'blackboxprotobuf.lib.payloads', 'blackboxprotobuf.lib.payloads.grpc', 'blackboxprotobuf.lib.payloads.gzip', 'blackboxprotobuf.lib.protofile', 'blackboxprotobuf.lib.pytypes', 'blackboxprotobuf.lib.typedef', 'blackboxprotobuf.lib.types.fixed', 'blackboxprotobuf.lib.types.length_delim', 'blackboxprotobuf.lib.types.varint', 'blackboxprotobuf.lib.types.wiretypes']
IMPORT_CHECK = r"(?<![\w.])(?:blackboxprotobuf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BBPB_HELP = [
    "# bbpb - مكتبة blackboxprotobuf للغة APL",
]

_BBPB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bbpb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BBPB_CONSTS:
        return BBPB_CONSTS[word]
    if word in BBPB_FUNCS:
        return BBPB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BBPB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BBPB_TOKEN.sub(_bbpb_replace, text)
