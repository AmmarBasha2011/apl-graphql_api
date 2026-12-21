"""مولّد تلقائياً — مكتبة graphql_api لـ APL.

مكتبة graphql_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphql_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHQL_API_FUNCS = {
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_بايتات_قيمة": "graphql_api.types.parse_bytes_value",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_بايتات_ليتيرال": "graphql_api.types.parse_bytes_literal",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_قيمة": "graphql_api.types.parse_date_value",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_ليتيرال": "graphql_api.types.parse_date_literal",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_ووقت_قيمة": "graphql_api.types.parse_datetime_value",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_ووقت_ليتيرال": "graphql_api.types.parse_datetime_literal",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_جسون_قيمة": "graphql_api.types.parse_json_value",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_جسون_ليتيرال": "graphql_api.types.parse_json_literal",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_ويد_قيمة": "graphql_api.types.parse_uuid_value",
    "جراف_كيو_إل_أي_بي_آي_أنواع_بارس_ويد_ليتيرال": "graphql_api.types.parse_uuid_literal",
    "جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع": "graphql_api.types.GraphQLMappedEnumType",
    "جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع_كويرك_اوتبوت_قيمة": "graphql_api.types.GraphQLMappedEnumType.coerce_output_value",
    "جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع_كويرك_ينبوت_قيمة": "graphql_api.types.GraphQLMappedEnumType.coerce_input_value",
    "جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع_كويرك_ينبوت_ليتيرال": "graphql_api.types.GraphQLMappedEnumType.coerce_input_literal",
    "جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_بايتات": "graphql_api.types.serialize_bytes",
    "جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_تاريخ": "graphql_api.types.serialize_date",
    "جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_تاريخ_ووقت": "graphql_api.types.serialize_datetime",
    "جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_جسون": "graphql_api.types.serialize_json",
    "جراف_كيو_إل_أي_بي_آي_ابي_بويلد_مزخرف": "graphql_api.api.build_decorator",
    "جراف_كيو_إل_أي_بي_آي_ابي_تاج_قيمة": "graphql_api.api.tag_value",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI": "graphql_api.api.GraphQLAPI",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_بويلد": "graphql_api.api.GraphQLAPI.build",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_ستشيما": "graphql_api.api.GraphQLAPI.schema",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_سوبسكريبتيون": "graphql_api.api.GraphQLAPI.subscription",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_ضبط_روت_نوع": "graphql_api.api.GraphQLAPI.set_root_type",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_فيلد": "graphql_api.api.GraphQLAPI.field",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_كويري": "graphql_api.api.GraphQLAPI.query",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_موتاتيون": "graphql_api.api.GraphQLAPI.mutation",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_نوع": "graphql_api.api.GraphQLAPI.type",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_يكسيكوت": "graphql_api.api.GraphQLAPI.execute",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_يكسيكوتور": "graphql_api.api.GraphQLAPI.executor",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QL_روت_نوع_ديليجات": "graphql_api.api.GraphQLRootTypeDelegate",
    "جراف_كيو_إل_أي_بي_آي_ابي_جراف_QL_روت_نوع_ديليجات_فاليدات_جرافقل_ستشيما": "graphql_api.api.GraphQLRootTypeDelegate.validate_graphql_schema",
    "جراف_كيو_إل_أي_بي_آي_استثناء_جراف_QL_أساس_استثناء": "graphql_api.exception.GraphQLBaseException",
    "جراف_كيو_إل_أي_بي_آي_بيدانتيك_نوع_فروم_بيدانتيك_موديل": "graphql_api.pydantic.type_from_pydantic_model",
    "جراف_كيو_إل_أي_بي_آي_بيدانتيك_نوع_هل_بيدانتيك_موديل": "graphql_api.pydantic.type_is_pydantic_model",
    "جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_كونفيرت_بيدانتيك_ارجومينتس": "graphql_api.pydantic_utils.convert_pydantic_arguments",
    "جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_كونفيرت_قاموس_إلى_بيدانتيك_موديل": "graphql_api.pydantic_utils.convert_dict_to_pydantic_model",
    "جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_نوع_هل_بيدانتيك_موديل": "graphql_api.pydantic_utils.type_is_pydantic_model",
    "جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_يكستراكت_قائمة_نوع": "graphql_api.pydantic_utils.extract_list_type",
    "جراف_كيو_إل_أي_بي_آي_خطأ_جراف_QL_خطأ": "graphql_api.error.GraphQLError",
    "جراف_كيو_إل_أي_بي_آي_داتاكلاس_مابينج_نوع_فروم_داتاكلاس": "graphql_api.dataclass_mapping.type_from_dataclass",
    "جراف_كيو_إل_أي_بي_آي_داتاكلاس_مابينج_نوع_هل_داتاكلاس": "graphql_api.dataclass_mapping.type_is_dataclass",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ابليد_ديريكتيفيس": "graphql_api.directives.print_applied_directives",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_اتحاد": "graphql_api.directives.print_union",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ارجس": "graphql_api.directives.print_args",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_بلوك": "graphql_api.directives.print_block",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ديبريكاتيد": "graphql_api.directives.print_deprecated",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ديريكتيف": "graphql_api.directives.print_directive",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ديسكريبتيون": "graphql_api.directives.print_description",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_سبيسيفيد_حسب_ورل": "graphql_api.directives.print_specified_by_url",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ستشيما": "graphql_api.directives.print_schema",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ستشيما_ديفينيتيون": "graphql_api.directives.print_schema_definition",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_سكالار": "graphql_api.directives.print_scalar",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_فيلتيريد_ستشيما": "graphql_api.directives.print_filtered_schema",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_فيلدس": "graphql_api.directives.print_fields",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_قيمة": "graphql_api.directives.print_value",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_نوع": "graphql_api.directives.print_type",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_وبجيكت": "graphql_api.directives.print_object",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_يمبليمينتيد_ينتيرفاسيس": "graphql_api.directives.print_implemented_interfaces",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينبوت_قيمة": "graphql_api.directives.print_input_value",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينبوت_وبجيكت": "graphql_api.directives.print_input_object",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينتروسبيكتيون_ستشيما": "graphql_api.directives.print_introspection_schema",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينتيرفاك": "graphql_api.directives.print_interface",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينوم": "graphql_api.directives.print_enum",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_ستشيما_ديريكتيف": "graphql_api.directives.SchemaDirective",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_هل_ديفينيد_نوع": "graphql_api.directives.is_defined_type",
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_هل_ستشيما_من_كومون_ناميس": "graphql_api.directives.is_schema_of_common_names",
    "جراف_كيو_إل_أي_بي_آي_ديكوراتورس_فيلد": "graphql_api.decorators.field",
    "جراف_كيو_إل_أي_بي_آي_ديكوراتورس_نوع": "graphql_api.decorators.type",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_تاج_صفّي": "graphql_api.reduce.TagFilter",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_تاج_صفّي_صفّي_فيلد": "graphql_api.reduce.TagFilter.filter_field",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير": "graphql_api.reduce.GraphQLSchemaReducer",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير_ريدوك_كويري": "graphql_api.reduce.GraphQLSchemaReducer.reduce_query",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير_ريدوك_موتاتيون": "graphql_api.reduce.GraphQLSchemaReducer.reduce_mutation",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير_ينفاليد": "graphql_api.reduce.GraphQLSchemaReducer.invalid",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_صفّي": "graphql_api.reduce.GraphQLFilter",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_صفّي_صفّي_فيلد": "graphql_api.reduce.GraphQLFilter.filter_field",
    "جراف_كيو_إل_أي_بي_آي_ريدوك_صفّي_ريسبونس": "graphql_api.reduce.FilterResponse",
    "جراف_كيو_إل_أي_بي_آي_ريلي_باج_معلومات": "graphql_api.relay.PageInfo",
    "جراف_كيو_إل_أي_بي_آي_ريلي_كونيكتيون": "graphql_api.relay.Connection",
    "جراف_كيو_إل_أي_بي_آي_ريلي_كونيكتيون_باج_معلومات": "graphql_api.relay.Connection.page_info",
    "جراف_كيو_إل_أي_بي_آي_ريلي_كونيكتيون_يدجيس": "graphql_api.relay.Connection.edges",
    "جراف_كيو_إل_أي_بي_آي_ريلي_نود": "graphql_api.relay.Node",
    "جراف_كيو_إل_أي_بي_آي_ريلي_يدج": "graphql_api.relay.Edge",
    "جراف_كيو_إل_أي_بي_آي_ريموت_إلى_است_قيمة": "graphql_api.remote.to_ast_value",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_اسينك_ستوب": "graphql_api.remote.GraphQLAsyncStub",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_اسينك_ستوب_استدعاء_اسينك": "graphql_api.remote.GraphQLAsyncStub.call_async",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_خطأ": "graphql_api.remote.GraphQLRemoteError",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_فيلد": "graphql_api.remote.GraphQLRemoteField",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_فيلد_استدعاء_اسينك": "graphql_api.remote.GraphQLRemoteField.call_async",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_فيلد_جرافقل_نوع": "graphql_api.remote.GraphQLRemoteField.graphql_type",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_كويري_بويلدير": "graphql_api.remote.GraphQLRemoteQueryBuilder",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_كويري_بويلدير_بويلد": "graphql_api.remote.GraphQLRemoteQueryBuilder.build",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_كويري_بويلدير_طبّق_إلى_ينبوت_قيمة": "graphql_api.remote.GraphQLRemoteQueryBuilder.map_to_input_value",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت": "graphql_api.remote.GraphQLRemoteObject",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_استدعاء_اسينك": "graphql_api.remote.GraphQLRemoteObject.call_async",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_امسح_ذاكرة_مؤقتة": "graphql_api.remote.GraphQLRemoteObject.clear_cache",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_جلب_فيلد": "graphql_api.remote.GraphQLRemoteObject.get_field",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_جلب_قيمة": "graphql_api.remote.GraphQLRemoteObject.get_value",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_جلب_قيمة_اسينك": "graphql_api.remote.GraphQLRemoteObject.get_value_async",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_فروم_ورل": "graphql_api.remote.GraphQLRemoteObject.from_url",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_فيتش": "graphql_api.remote.GraphQLRemoteObject.fetch",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_فيتش_اسينك": "graphql_api.remote.GraphQLRemoteObject.fetch_async",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_هاش": "graphql_api.remote.GraphQLRemoteObject.hash",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور": "graphql_api.remote.GraphQLRemoteExecutor",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور_بويلد_فيلدس": "graphql_api.remote.GraphQLRemoteExecutor.build_fields",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور_يكسيكوت": "graphql_api.remote.GraphQLRemoteExecutor.execute",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور_يكسيكوت_اسينك": "graphql_api.remote.GraphQLRemoteExecutor.execute_async",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_مابيرس": "graphql_api.remote.GraphQLMappers",
    "جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_مابيرس_طبّق": "graphql_api.remote.GraphQLMappers.map",
    "جراف_كيو_إل_أي_بي_آي_ريموت_ريموت_يكسيكوت": "graphql_api.remote.remote_execute",
    "جراف_كيو_إل_أي_بي_آي_ريموت_نول_ريسبونس": "graphql_api.remote.NullResponse",
    "جراف_كيو_إل_أي_بي_آي_ريموت_هل_ستاتيك_ميثود": "graphql_api.remote.is_static_method",
    "جراف_كيو_إل_أي_بي_آي_ريموت_هل_سكالار": "graphql_api.remote.is_scalar",
    "جراف_كيو_إل_أي_بي_آي_ريموت_هل_قائمة": "graphql_api.remote.is_list",
    "جراف_كيو_إل_أي_بي_آي_ريموت_هل_نولابل": "graphql_api.remote.is_nullable",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_أضف_ابليد_ديريكتيفيس": "graphql_api.schema.add_applied_directives",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_ابليد_ديريكتيف": "graphql_api.schema.AppliedDirective",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_ابليد_ديريكتيف_برينت": "graphql_api.schema.AppliedDirective.print",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_جلب_ابليد_ديريكتيفيس": "graphql_api.schema.get_applied_directives",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_جلب_ديريكتيفيس": "graphql_api.schema.get_directives",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_صفّي_ستشيما_صفّي_ينجين": "graphql_api.schema_filter.SchemaFilterEngine",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_صفّي_ستشيما_صفّي_ينجين_ابلي_فيلتيرس": "graphql_api.schema_filter.SchemaFilterEngine.apply_filters",
    "جراف_كيو_إل_أي_بي_آي_ستشيما_ينوم_قيمة": "graphql_api.schema.EnumValue",
    "جراف_كيو_إل_أي_بي_آي_فيديراتيون_فيديراتيون_أضف_فيديراتيون_أنواع": "graphql_api.federation.federation.add_federation_types",
    "جراف_كيو_إل_أي_بي_آي_فيديراتيون_فيديراتيون_أضف_ينتيتي_نوع": "graphql_api.federation.federation.add_entity_type",
    "جراف_كيو_إل_أي_بي_آي_فيديراتيون_فيديراتيون_لينك_ديريكتيفيس": "graphql_api.federation.federation.link_directives",
    "جراف_كيو_إل_أي_بي_آي_كونتيكست_جراف_QL_ريكويست_كونتيكست": "graphql_api.context.GraphQLRequestContext",
    "جراف_كيو_إل_أي_بي_آي_كونتيكست_جراف_QL_فيلد_كونتيكست": "graphql_api.context.GraphQLFieldContext",
    "جراف_كيو_إل_أي_بي_آي_كونتيكست_جراف_QL_كونتيكست": "graphql_api.context.GraphQLContext",
    "جراف_كيو_إل_أي_بي_آي_مابير_اتحاد_علم_نوع": "graphql_api.mapper.UnionFlagType",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_جينيريك_ينوم": "graphql_api.mapper.GraphQLGenericEnum",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_موتابل_فيلد": "graphql_api.mapper.GraphQLMutableField",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_ميتا_مفتاح": "graphql_api.mapper.GraphQLMetaKey",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_طبّق_خطأ": "graphql_api.mapper.GraphQLTypeMapError",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_طبّق_ينفاليد": "graphql_api.mapper.GraphQLTypeMapInvalid",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_غلاف": "graphql_api.mapper.GraphQLTypeWrapper",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_غلاف_جرافقل_نوع": "graphql_api.mapper.GraphQLTypeWrapper.graphql_type",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير": "graphql_api.mapper.GraphQLTypeMapper",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_أضف_ابليد_ديريكتيفيس": "graphql_api.mapper.GraphQLTypeMapper.add_applied_directives",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_أنواع": "graphql_api.mapper.GraphQLTypeMapper.types",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_رماب": "graphql_api.mapper.GraphQLTypeMapper.rmap",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_ريجيستير": "graphql_api.mapper.GraphQLTypeMapper.register",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_سكالار_كلاسيس": "graphql_api.mapper.GraphQLTypeMapper.scalar_classes",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق": "graphql_api.mapper.GraphQLTypeMapper.map",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_اتحاد": "graphql_api.mapper.GraphQLTypeMapper.map_to_union",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_سكالار": "graphql_api.mapper.GraphQLTypeMapper.map_to_scalar",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_فيلد": "graphql_api.mapper.GraphQLTypeMapper.map_to_field",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_قائمة": "graphql_api.mapper.GraphQLTypeMapper.map_to_list",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ليتيرال": "graphql_api.mapper.GraphQLTypeMapper.map_to_literal",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_وبجيكت": "graphql_api.mapper.GraphQLTypeMapper.map_to_object",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ينبوت": "graphql_api.mapper.GraphQLTypeMapper.map_to_input",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ينتيرفاك": "graphql_api.mapper.GraphQLTypeMapper.map_to_interface",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ينوم": "graphql_api.mapper.GraphQLTypeMapper.map_to_enum",
    "جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_فاليدات": "graphql_api.mapper.GraphQLTypeMapper.validate",
    "جراف_كيو_إل_أي_بي_آي_مابير_جلب_قيمة": "graphql_api.mapper.get_value",
    "جراف_كيو_إل_أي_بي_آي_مابير_جلب_كلاس_فونكس": "graphql_api.mapper.get_class_funcs",
    "جراف_كيو_إل_أي_بي_آي_مابير_هل_جرافقل": "graphql_api.mapper.is_graphql",
    "جراف_كيو_إل_أي_بي_آي_مابير_هل_سكالار": "graphql_api.mapper.is_scalar",
    "جراف_كيو_إل_أي_بي_آي_مابير_هل_مجرد": "graphql_api.mapper.is_abstract",
    "جراف_كيو_إل_أي_بي_آي_مابير_هل_ينتيرفاك": "graphql_api.mapper.is_interface",
    "جراف_كيو_إل_أي_بي_آي_مابير_يكستراكت_انوتاتيد_ديريكتيفيس": "graphql_api.mapper.extract_annotated_directives",
    "جراف_كيو_إل_أي_بي_آي_موتاتيون_ستشيما_موتاتيون_ستشيما_بويلدير": "graphql_api.mutation_schema.MutationSchemaBuilder",
    "جراف_كيو_إل_أي_بي_آي_موتاتيون_ستشيما_موتاتيون_ستشيما_بويلدير_بويلد": "graphql_api.mutation_schema.MutationSchemaBuilder.build",
    "جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_ادابت_ينوم": "graphql_api.middleware.middleware_adapt_enum",
    "جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_استدعاء_كوراوتين": "graphql_api.middleware.middleware_call_coroutine",
    "جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_ريكويست_كونتيكست": "graphql_api.middleware.middleware_request_context",
    "جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_فيلد_كونتيكست": "graphql_api.middleware.middleware_field_context",
    "جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_كاتش_استثناء": "graphql_api.middleware.middleware_catch_exception",
    "جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_كومبينيد": "graphql_api.middleware.middleware_combined",
    "جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_لوكال_بروكسي": "graphql_api.middleware.middleware_local_proxy",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_فيلد_كلينير": "graphql_api.type_utils.FieldCleaner",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_فيلد_كلينير_احذف_فيلد_قائمة": "graphql_api.type_utils.FieldCleaner.remove_field_list",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_فيلد_كلينير_احذف_فيلدس": "graphql_api.type_utils.FieldCleaner.remove_fields",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري": "graphql_api.type_utils.TypeRegistry",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري_جلب_أساس_نوع_اسم": "graphql_api.type_utils.TypeRegistry.get_base_type_name",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري_صفّي_حسب_سوفيكس": "graphql_api.type_utils.TypeRegistry.filter_by_suffix",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري_يملك_سوفيكس": "graphql_api.type_utils.TypeRegistry.has_suffix",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف": "graphql_api.type_utils.TypeWrapper",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف_ريوراب": "graphql_api.type_utils.TypeWrapper.rewrap",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف_ونوراب": "graphql_api.type_utils.TypeWrapper.unwrap",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف_ونوراب_ويث_ورابيرس": "graphql_api.type_utils.TypeWrapper.unwrap_with_wrappers",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_كوليكتور": "graphql_api.type_utils.TypeCollector",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_كوليكتور_كرر_كل_فيلدس": "graphql_api.type_utils.TypeCollector.iterate_all_fields",
    "جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_كوليكتور_كوليكت_ينتيرفاك_فيلدس": "graphql_api.type_utils.TypeCollector.collect_interface_fields",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_إلى_كاميل_كاس_نص": "graphql_api.utils.to_camel_case_text",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_إلى_ينبوت_قيمة": "graphql_api.utils.to_input_value",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_جلب_فونكتيون_ديف_نود": "graphql_api.utils.get_function_def_node",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_كرر_فيلدس": "graphql_api.utils.iterate_fields",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_هتب_كويري": "graphql_api.utils.http_query",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_هل_اتحاد_من_سينجل_نوع": "graphql_api.utils.is_union_of_single_type",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_ورل_إلى_است": "graphql_api.utils.url_to_ast",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_يكسيكوتور_إلى_است": "graphql_api.utils.executor_to_ast",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_يملك_سينجل_نوع_اتحاد_ريتورن": "graphql_api.utils.has_single_type_union_return",
    "جراف_كيو_إل_أي_بي_آي_وتيلس_يملك_موتابل": "graphql_api.utils.has_mutable",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور": "graphql_api.executor.GraphQLBaseExecutor",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور_فاليدات": "graphql_api.executor.GraphQLBaseExecutor.validate",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور_يكسيكوت": "graphql_api.executor.GraphQLBaseExecutor.execute",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور_يكسيكوت_اسينك": "graphql_api.executor.GraphQLBaseExecutor.execute_async",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور": "graphql_api.executor.GraphQLExecutor",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور_سوبسكريب": "graphql_api.executor.GraphQLExecutor.subscribe",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور_يكسيكوت": "graphql_api.executor.GraphQLExecutor.execute",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور_يكسيكوت_اسينك": "graphql_api.executor.GraphQLExecutor.execute_async",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_خطأ_بروتيكتيون_يكسيكوتيون_كونتيكست": "graphql_api.executor.ErrorProtectionExecutionContext",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_خطأ_بروتيكتيون_يكسيكوتيون_كونتيكست_هاندل_فيلد_خطأ": "graphql_api.executor.ErrorProtectionExecutionContext.handle_field_error",
    "جراف_كيو_إل_أي_بي_آي_يكسيكوتور_نو_خطأ_بروتيكتيون_يكسيكوتيون_كونتيكست": "graphql_api.executor.NoErrorProtectionExecutionContext",
}

GRAPHQL_API_CONSTS = {
    "جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_افتراضي_ديبريكاتيون_ريسون": "graphql_api.directives.DEFAULT_DEPRECATION_REASON",
}

IMPORT_MODULES = ['graphql_api', 'graphql_api.api', 'graphql_api.context', 'graphql_api.dataclass_mapping', 'graphql_api.decorators', 'graphql_api.directives', 'graphql_api.error', 'graphql_api.exception', 'graphql_api.executor', 'graphql_api.federation.federation', 'graphql_api.mapper', 'graphql_api.middleware', 'graphql_api.mutation_schema', 'graphql_api.pydantic', 'graphql_api.pydantic_utils', 'graphql_api.reduce', 'graphql_api.relay', 'graphql_api.remote', 'graphql_api.schema', 'graphql_api.schema_filter', 'graphql_api.type_utils', 'graphql_api.types', 'graphql_api.utils']
IMPORT_CHECK = r"(?<![\w.])(?:graphql_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHQL_API_HELP = [
    "# graphql_api - مكتبة graphql_api للغة APL",
]

_GRAPHQL_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphql_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHQL_API_CONSTS:
        return GRAPHQL_API_CONSTS[word]
    if word in GRAPHQL_API_FUNCS:
        return GRAPHQL_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHQL_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHQL_API_TOKEN.sub(_graphql_api_replace, text)
