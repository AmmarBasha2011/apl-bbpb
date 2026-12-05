# مكتبة bbpb للغة APL

مكتبة blackboxprotobuf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `blackboxprotobuf`.

## التثبيت

```
عمار مكتبة تحميل bbpb
```

أو من داخل مشروعك:

```apl
استورد blackboxprotobuf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `blackboxprotobuf`، فلازم تكون متسطبة:

```
pip install bbpb
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 88، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_ثابت_32` | `blackboxprotobuf.lib.types.fixed.decode_fixed32` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_ثابت_64` | `blackboxprotobuf.lib.types.fixed.decode_fixed64` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_داوبل` | `blackboxprotobuf.lib.types.fixed.decode_double` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_ستروكت` | `blackboxprotobuf.lib.types.fixed.decode_struct` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_سفيكسيد_32` | `blackboxprotobuf.lib.types.fixed.decode_sfixed32` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_سفيكسيد_64` | `blackboxprotobuf.lib.types.fixed.decode_sfixed64` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ديكود_عشري` | `blackboxprotobuf.lib.types.fixed.decode_float` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_ثابت_32` | `blackboxprotobuf.lib.types.fixed.encode_fixed32` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_ثابت_64` | `blackboxprotobuf.lib.types.fixed.encode_fixed64` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_داوبل` | `blackboxprotobuf.lib.types.fixed.encode_double` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_ستروكت` | `blackboxprotobuf.lib.types.fixed.encode_struct` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_سفيكسيد_32` | `blackboxprotobuf.lib.types.fixed.encode_sfixed32` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_سفيكسيد_64` | `blackboxprotobuf.lib.types.fixed.encode_sfixed64` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ثابت_ينكود_عشري` | `blackboxprotobuf.lib.types.fixed.encode_float` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_جينيرات_باكيد_ديكودير` | `blackboxprotobuf.lib.types.length_delim.generate_packed_decoder` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_جينيرات_باكيد_ينكودير` | `blackboxprotobuf.lib.types.length_delim.generate_packed_encoder` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_بايتات` | `blackboxprotobuf.lib.types.length_delim.decode_bytes` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_بايتات_هيكس` | `blackboxprotobuf.lib.types.length_delim.decode_bytes_hex` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_تاج` | `blackboxprotobuf.lib.types.length_delim.decode_tag` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_لينديليم_ميساج` | `blackboxprotobuf.lib.types.length_delim.decode_lendelim_message` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_ميساج` | `blackboxprotobuf.lib.types.length_delim.decode_message` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ديكود_نص` | `blackboxprotobuf.lib.types.length_delim.decode_string` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_بايتات` | `blackboxprotobuf.lib.types.length_delim.encode_bytes` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_بايتات_هيكس` | `blackboxprotobuf.lib.types.length_delim.encode_bytes_hex` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_تاج` | `blackboxprotobuf.lib.types.length_delim.encode_tag` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_لينديليم_ميساج` | `blackboxprotobuf.lib.types.length_delim.encode_lendelim_message` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_ميساج` | `blackboxprotobuf.lib.types.length_delim.encode_message` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_طول_ديليم_ينكود_نص` | `blackboxprotobuf.lib.types.length_delim.encode_string` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_زيج_زاج` | `blackboxprotobuf.lib.types.varint.decode_zig_zag` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_سفارينت` | `blackboxprotobuf.lib.types.varint.decode_svarint` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_فارينت` | `blackboxprotobuf.lib.types.varint.decode_varint` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ديكود_وفارينت` | `blackboxprotobuf.lib.types.varint.decode_uvarint` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_زيج_زاج` | `blackboxprotobuf.lib.types.varint.encode_zig_zag` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_سفارينت` | `blackboxprotobuf.lib.types.varint.encode_svarint` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_فارينت` | `blackboxprotobuf.lib.types.varint.encode_varint` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_ينكود_وفارينت` | `blackboxprotobuf.lib.types.varint.encode_uvarint` | دالة |
| `بلاكبوكسبروتوبوف_ليب_إعداد_إعداد` | `blackboxprotobuf.lib.config.Config` | دالة |
| `بلاكبوكسبروتوبوف_ليب_إعداد_إعداد_جلب_افتراضي_نوع` | `blackboxprotobuf.lib.config.Config.get_default_type` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_بروتوبوف_إلى_جسون` | `blackboxprotobuf.lib.api.protobuf_to_json` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_بروتوبوف_فروم_جسون` | `blackboxprotobuf.lib.api.protobuf_from_json` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_ديكود_ميساج` | `blackboxprotobuf.lib.api.decode_message` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_رتّب_تيبيديف` | `blackboxprotobuf.lib.api.sort_typedef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_فاليدات_تيبيديف` | `blackboxprotobuf.lib.api.validate_typedef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_يكسبورت_بروتوفيل` | `blackboxprotobuf.lib.api.export_protofile` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_يمبورت_بروتوفيل` | `blackboxprotobuf.lib.api.import_protofile` | دالة |
| `بلاكبوكسبروتوبوف_ليب_ابي_ينكود_ميساج` | `blackboxprotobuf.lib.api.encode_message` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بروتوفيل_يكسبورت_بروتو` | `blackboxprotobuf.lib.protofile.export_proto` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بروتوفيل_يمبورت_بروتو` | `blackboxprotobuf.lib.protofile.import_proto` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيتيبيس_فيلد_ديف_قاموس` | `blackboxprotobuf.lib.pytypes.FieldDefDict` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جد_ديكوديرس` | `blackboxprotobuf.lib.payloads.find_decoders` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_ديكود_جربك` | `blackboxprotobuf.lib.payloads.grpc.decode_grpc` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_هل_جربك` | `blackboxprotobuf.lib.payloads.grpc.is_grpc` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_ينكود_جربك` | `blackboxprotobuf.lib.payloads.grpc.encode_grpc` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جزيب_ديكود_جزيب` | `blackboxprotobuf.lib.payloads.gzip.decode_gzip` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جزيب_هل_جزيب` | `blackboxprotobuf.lib.payloads.gzip.is_gzip` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جزيب_ينكود_جزيب` | `blackboxprotobuf.lib.payloads.gzip.encode_gzip` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_ديكود_بيلود` | `blackboxprotobuf.lib.payloads.decode_payload` | دالة |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_ينكود_بيلود` | `blackboxprotobuf.lib.payloads.encode_payload` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف` | `blackboxprotobuf.lib.typedef.FieldDef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_إلى_قاموس` | `blackboxprotobuf.lib.typedef.FieldDef.to_dict` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_التالي_الت_نوع_يد` | `blackboxprotobuf.lib.typedef.FieldDef.next_alt_type_id` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_ريسولف_أنواع` | `blackboxprotobuf.lib.typedef.FieldDef.resolve_types` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_ريسولف_ميساج_نوع_اسم` | `blackboxprotobuf.lib.typedef.FieldDef.resolve_message_type_name` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_فروم_قاموس` | `blackboxprotobuf.lib.typedef.FieldDef.from_dict` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_فيلد_مفتاح` | `blackboxprotobuf.lib.typedef.FieldDef.field_key` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_لوكوب_فيلد_نوع` | `blackboxprotobuf.lib.typedef.FieldDef.lookup_field_type` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_لوكوب_فيلد_نوع_رقم` | `blackboxprotobuf.lib.typedef.FieldDef.lookup_field_type_number` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_فيلد_ديف_ماك_موتابل` | `blackboxprotobuf.lib.typedef.FieldDef.make_mutable` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف` | `blackboxprotobuf.lib.typedef.MutableFieldDef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_أضف_نوع` | `blackboxprotobuf.lib.typedef.MutableFieldDef.add_type` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_ضبط_أنواع` | `blackboxprotobuf.lib.typedef.MutableFieldDef.set_types` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_ضبط_فيلد_وردير` | `blackboxprotobuf.lib.typedef.MutableFieldDef.set_field_order` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_ضبط_نوع` | `blackboxprotobuf.lib.typedef.MutableFieldDef.set_type` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_فيلد_ديف_مارك_ريبيتيد` | `blackboxprotobuf.lib.typedef.MutableFieldDef.mark_repeated` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_نوع_ديف` | `blackboxprotobuf.lib.typedef.MutableTypeDef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_موتابل_نوع_ديف_ضبط_فيلديف` | `blackboxprotobuf.lib.typedef.MutableTypeDef.set_fielddef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف` | `blackboxprotobuf.lib.typedef.TypeDef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_إلى_قاموس` | `blackboxprotobuf.lib.typedef.TypeDef.to_dict` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_فروم_قاموس` | `blackboxprotobuf.lib.typedef.TypeDef.from_dict` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_لوكوب_فيلديف` | `blackboxprotobuf.lib.typedef.TypeDef.lookup_fielddef` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_لوكوب_فيلديف_رقم` | `blackboxprotobuf.lib.typedef.TypeDef.lookup_fielddef_number` | دالة |
| `بلاكبوكسبروتوبوف_ليب_تيبيديف_نوع_ديف_ماك_موتابل` | `blackboxprotobuf.lib.typedef.TypeDef.make_mutable` | دالة |
| `بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_بروتوفيل_استثناء` | `blackboxprotobuf.lib.exceptions.ProtofileException` | دالة |
| `بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_بلاكبوكس_بروتوبوف_استثناء` | `blackboxprotobuf.lib.exceptions.BlackboxProtobufException` | دالة |
| `بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_بلاكبوكس_بروتوبوف_استثناء_ضبط_مسار` | `blackboxprotobuf.lib.exceptions.BlackboxProtobufException.set_path` | دالة |
| `بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_تيبيديف_استثناء` | `blackboxprotobuf.lib.exceptions.TypedefException` | دالة |
| `بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_ديكودير_استثناء` | `blackboxprotobuf.lib.exceptions.DecoderException` | دالة |
| `بلاكبوكسبروتوبوف_ليب_يكسيبتيونس_ينكودير_استثناء` | `blackboxprotobuf.lib.exceptions.EncoderException` | دالة |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MAX_سفارينت` | `blackboxprotobuf.lib.types.varint.MAX_SVARINT` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MAX_وفارينت` | `blackboxprotobuf.lib.types.varint.MAX_UVARINT` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MIN_سفارينت` | `blackboxprotobuf.lib.types.varint.MIN_SVARINT` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_فارينت_MIN_وفارينت` | `blackboxprotobuf.lib.types.varint.MIN_UVARINT` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_END_GROUP` | `blackboxprotobuf.lib.types.wiretypes.END_GROUP` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_START_GROUP` | `blackboxprotobuf.lib.types.wiretypes.START_GROUP` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_طول_ديليميتيد` | `blackboxprotobuf.lib.types.wiretypes.LENGTH_DELIMITED` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_فارينت` | `blackboxprotobuf.lib.types.wiretypes.VARINT` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_فيكسيد32` | `blackboxprotobuf.lib.types.wiretypes.FIXED32` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_أنواع_ويريتيبيس_فيكسيد64` | `blackboxprotobuf.lib.types.wiretypes.FIXED64` | ثابت |
| `بلاكبوكسبروتوبوف_ليب_بيلودس_جربك_هيدير_LEN` | `blackboxprotobuf.lib.payloads.grpc.HEADER_LEN` | ثابت |
