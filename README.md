# مكتبة graphql_api للغة APL

مكتبة graphql_api للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `graphql_api`.

## التثبيت

```
عمار مكتبة تحميل graphql_api
```

أو من داخل مشروعك:

```apl
استورد graphql_api
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `graphql_api`، فلازم تكون متسطبة:

```
pip install graphql-api
```

## الكلمات اللي بتضيفها

**208 عنصراً عربياً** (الدوال: 207، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_بايتات_قيمة` | `graphql_api.types.parse_bytes_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_بايتات_ليتيرال` | `graphql_api.types.parse_bytes_literal` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_قيمة` | `graphql_api.types.parse_date_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_ليتيرال` | `graphql_api.types.parse_date_literal` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_ووقت_قيمة` | `graphql_api.types.parse_datetime_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_تاريخ_ووقت_ليتيرال` | `graphql_api.types.parse_datetime_literal` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_جسون_قيمة` | `graphql_api.types.parse_json_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_جسون_ليتيرال` | `graphql_api.types.parse_json_literal` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_ويد_قيمة` | `graphql_api.types.parse_uuid_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_بارس_ويد_ليتيرال` | `graphql_api.types.parse_uuid_literal` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع` | `graphql_api.types.GraphQLMappedEnumType` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع_كويرك_اوتبوت_قيمة` | `graphql_api.types.GraphQLMappedEnumType.coerce_output_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع_كويرك_ينبوت_قيمة` | `graphql_api.types.GraphQLMappedEnumType.coerce_input_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_جراف_QL_مابيد_ينوم_نوع_كويرك_ينبوت_ليتيرال` | `graphql_api.types.GraphQLMappedEnumType.coerce_input_literal` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_بايتات` | `graphql_api.types.serialize_bytes` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_تاريخ` | `graphql_api.types.serialize_date` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_تاريخ_ووقت` | `graphql_api.types.serialize_datetime` | دالة |
| `جراف_كيو_إل_أي_بي_آي_أنواع_سيرياليز_جسون` | `graphql_api.types.serialize_json` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_بويلد_مزخرف` | `graphql_api.api.build_decorator` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_تاج_قيمة` | `graphql_api.api.tag_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI` | `graphql_api.api.GraphQLAPI` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_بويلد` | `graphql_api.api.GraphQLAPI.build` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_ستشيما` | `graphql_api.api.GraphQLAPI.schema` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_سوبسكريبتيون` | `graphql_api.api.GraphQLAPI.subscription` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_ضبط_روت_نوع` | `graphql_api.api.GraphQLAPI.set_root_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_فيلد` | `graphql_api.api.GraphQLAPI.field` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_كويري` | `graphql_api.api.GraphQLAPI.query` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_موتاتيون` | `graphql_api.api.GraphQLAPI.mutation` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_نوع` | `graphql_api.api.GraphQLAPI.type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_يكسيكوت` | `graphql_api.api.GraphQLAPI.execute` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QLAPI_يكسيكوتور` | `graphql_api.api.GraphQLAPI.executor` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QL_روت_نوع_ديليجات` | `graphql_api.api.GraphQLRootTypeDelegate` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ابي_جراف_QL_روت_نوع_ديليجات_فاليدات_جرافقل_ستشيما` | `graphql_api.api.GraphQLRootTypeDelegate.validate_graphql_schema` | دالة |
| `جراف_كيو_إل_أي_بي_آي_استثناء_جراف_QL_أساس_استثناء` | `graphql_api.exception.GraphQLBaseException` | دالة |
| `جراف_كيو_إل_أي_بي_آي_بيدانتيك_نوع_فروم_بيدانتيك_موديل` | `graphql_api.pydantic.type_from_pydantic_model` | دالة |
| `جراف_كيو_إل_أي_بي_آي_بيدانتيك_نوع_هل_بيدانتيك_موديل` | `graphql_api.pydantic.type_is_pydantic_model` | دالة |
| `جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_كونفيرت_بيدانتيك_ارجومينتس` | `graphql_api.pydantic_utils.convert_pydantic_arguments` | دالة |
| `جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_كونفيرت_قاموس_إلى_بيدانتيك_موديل` | `graphql_api.pydantic_utils.convert_dict_to_pydantic_model` | دالة |
| `جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_نوع_هل_بيدانتيك_موديل` | `graphql_api.pydantic_utils.type_is_pydantic_model` | دالة |
| `جراف_كيو_إل_أي_بي_آي_بيدانتيك_وتيلس_يكستراكت_قائمة_نوع` | `graphql_api.pydantic_utils.extract_list_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_خطأ_جراف_QL_خطأ` | `graphql_api.error.GraphQLError` | دالة |
| `جراف_كيو_إل_أي_بي_آي_داتاكلاس_مابينج_نوع_فروم_داتاكلاس` | `graphql_api.dataclass_mapping.type_from_dataclass` | دالة |
| `جراف_كيو_إل_أي_بي_آي_داتاكلاس_مابينج_نوع_هل_داتاكلاس` | `graphql_api.dataclass_mapping.type_is_dataclass` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ابليد_ديريكتيفيس` | `graphql_api.directives.print_applied_directives` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_اتحاد` | `graphql_api.directives.print_union` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ارجس` | `graphql_api.directives.print_args` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_بلوك` | `graphql_api.directives.print_block` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ديبريكاتيد` | `graphql_api.directives.print_deprecated` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ديريكتيف` | `graphql_api.directives.print_directive` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ديسكريبتيون` | `graphql_api.directives.print_description` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_سبيسيفيد_حسب_ورل` | `graphql_api.directives.print_specified_by_url` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ستشيما` | `graphql_api.directives.print_schema` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ستشيما_ديفينيتيون` | `graphql_api.directives.print_schema_definition` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_سكالار` | `graphql_api.directives.print_scalar` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_فيلتيريد_ستشيما` | `graphql_api.directives.print_filtered_schema` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_فيلدس` | `graphql_api.directives.print_fields` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_قيمة` | `graphql_api.directives.print_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_نوع` | `graphql_api.directives.print_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_وبجيكت` | `graphql_api.directives.print_object` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_يمبليمينتيد_ينتيرفاسيس` | `graphql_api.directives.print_implemented_interfaces` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينبوت_قيمة` | `graphql_api.directives.print_input_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينبوت_وبجيكت` | `graphql_api.directives.print_input_object` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينتروسبيكتيون_ستشيما` | `graphql_api.directives.print_introspection_schema` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينتيرفاك` | `graphql_api.directives.print_interface` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_برينت_ينوم` | `graphql_api.directives.print_enum` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_ستشيما_ديريكتيف` | `graphql_api.directives.SchemaDirective` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_هل_ديفينيد_نوع` | `graphql_api.directives.is_defined_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_هل_ستشيما_من_كومون_ناميس` | `graphql_api.directives.is_schema_of_common_names` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديكوراتورس_فيلد` | `graphql_api.decorators.field` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديكوراتورس_نوع` | `graphql_api.decorators.type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_تاج_صفّي` | `graphql_api.reduce.TagFilter` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_تاج_صفّي_صفّي_فيلد` | `graphql_api.reduce.TagFilter.filter_field` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير` | `graphql_api.reduce.GraphQLSchemaReducer` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير_ريدوك_كويري` | `graphql_api.reduce.GraphQLSchemaReducer.reduce_query` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير_ريدوك_موتاتيون` | `graphql_api.reduce.GraphQLSchemaReducer.reduce_mutation` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_ستشيما_ريدوسير_ينفاليد` | `graphql_api.reduce.GraphQLSchemaReducer.invalid` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_صفّي` | `graphql_api.reduce.GraphQLFilter` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_جراف_QL_صفّي_صفّي_فيلد` | `graphql_api.reduce.GraphQLFilter.filter_field` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريدوك_صفّي_ريسبونس` | `graphql_api.reduce.FilterResponse` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريلي_باج_معلومات` | `graphql_api.relay.PageInfo` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريلي_كونيكتيون` | `graphql_api.relay.Connection` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريلي_كونيكتيون_باج_معلومات` | `graphql_api.relay.Connection.page_info` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريلي_كونيكتيون_يدجيس` | `graphql_api.relay.Connection.edges` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريلي_نود` | `graphql_api.relay.Node` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريلي_يدج` | `graphql_api.relay.Edge` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_إلى_است_قيمة` | `graphql_api.remote.to_ast_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_اسينك_ستوب` | `graphql_api.remote.GraphQLAsyncStub` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_اسينك_ستوب_استدعاء_اسينك` | `graphql_api.remote.GraphQLAsyncStub.call_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_خطأ` | `graphql_api.remote.GraphQLRemoteError` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_فيلد` | `graphql_api.remote.GraphQLRemoteField` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_فيلد_استدعاء_اسينك` | `graphql_api.remote.GraphQLRemoteField.call_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_فيلد_جرافقل_نوع` | `graphql_api.remote.GraphQLRemoteField.graphql_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_كويري_بويلدير` | `graphql_api.remote.GraphQLRemoteQueryBuilder` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_كويري_بويلدير_بويلد` | `graphql_api.remote.GraphQLRemoteQueryBuilder.build` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_كويري_بويلدير_طبّق_إلى_ينبوت_قيمة` | `graphql_api.remote.GraphQLRemoteQueryBuilder.map_to_input_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت` | `graphql_api.remote.GraphQLRemoteObject` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_استدعاء_اسينك` | `graphql_api.remote.GraphQLRemoteObject.call_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_امسح_ذاكرة_مؤقتة` | `graphql_api.remote.GraphQLRemoteObject.clear_cache` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_جلب_فيلد` | `graphql_api.remote.GraphQLRemoteObject.get_field` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_جلب_قيمة` | `graphql_api.remote.GraphQLRemoteObject.get_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_جلب_قيمة_اسينك` | `graphql_api.remote.GraphQLRemoteObject.get_value_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_فروم_ورل` | `graphql_api.remote.GraphQLRemoteObject.from_url` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_فيتش` | `graphql_api.remote.GraphQLRemoteObject.fetch` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_فيتش_اسينك` | `graphql_api.remote.GraphQLRemoteObject.fetch_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_وبجيكت_هاش` | `graphql_api.remote.GraphQLRemoteObject.hash` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور` | `graphql_api.remote.GraphQLRemoteExecutor` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور_بويلد_فيلدس` | `graphql_api.remote.GraphQLRemoteExecutor.build_fields` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور_يكسيكوت` | `graphql_api.remote.GraphQLRemoteExecutor.execute` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_ريموت_يكسيكوتور_يكسيكوت_اسينك` | `graphql_api.remote.GraphQLRemoteExecutor.execute_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_مابيرس` | `graphql_api.remote.GraphQLMappers` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_جراف_QL_مابيرس_طبّق` | `graphql_api.remote.GraphQLMappers.map` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_ريموت_يكسيكوت` | `graphql_api.remote.remote_execute` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_نول_ريسبونس` | `graphql_api.remote.NullResponse` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_هل_ستاتيك_ميثود` | `graphql_api.remote.is_static_method` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_هل_سكالار` | `graphql_api.remote.is_scalar` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_هل_قائمة` | `graphql_api.remote.is_list` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ريموت_هل_نولابل` | `graphql_api.remote.is_nullable` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_أضف_ابليد_ديريكتيفيس` | `graphql_api.schema.add_applied_directives` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_ابليد_ديريكتيف` | `graphql_api.schema.AppliedDirective` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_ابليد_ديريكتيف_برينت` | `graphql_api.schema.AppliedDirective.print` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_جلب_ابليد_ديريكتيفيس` | `graphql_api.schema.get_applied_directives` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_جلب_ديريكتيفيس` | `graphql_api.schema.get_directives` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_صفّي_ستشيما_صفّي_ينجين` | `graphql_api.schema_filter.SchemaFilterEngine` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_صفّي_ستشيما_صفّي_ينجين_ابلي_فيلتيرس` | `graphql_api.schema_filter.SchemaFilterEngine.apply_filters` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ستشيما_ينوم_قيمة` | `graphql_api.schema.EnumValue` | دالة |
| `جراف_كيو_إل_أي_بي_آي_فيديراتيون_فيديراتيون_أضف_فيديراتيون_أنواع` | `graphql_api.federation.federation.add_federation_types` | دالة |
| `جراف_كيو_إل_أي_بي_آي_فيديراتيون_فيديراتيون_أضف_ينتيتي_نوع` | `graphql_api.federation.federation.add_entity_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_فيديراتيون_فيديراتيون_لينك_ديريكتيفيس` | `graphql_api.federation.federation.link_directives` | دالة |
| `جراف_كيو_إل_أي_بي_آي_كونتيكست_جراف_QL_ريكويست_كونتيكست` | `graphql_api.context.GraphQLRequestContext` | دالة |
| `جراف_كيو_إل_أي_بي_آي_كونتيكست_جراف_QL_فيلد_كونتيكست` | `graphql_api.context.GraphQLFieldContext` | دالة |
| `جراف_كيو_إل_أي_بي_آي_كونتيكست_جراف_QL_كونتيكست` | `graphql_api.context.GraphQLContext` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_اتحاد_علم_نوع` | `graphql_api.mapper.UnionFlagType` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_جينيريك_ينوم` | `graphql_api.mapper.GraphQLGenericEnum` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_موتابل_فيلد` | `graphql_api.mapper.GraphQLMutableField` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_ميتا_مفتاح` | `graphql_api.mapper.GraphQLMetaKey` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_طبّق_خطأ` | `graphql_api.mapper.GraphQLTypeMapError` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_طبّق_ينفاليد` | `graphql_api.mapper.GraphQLTypeMapInvalid` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_غلاف` | `graphql_api.mapper.GraphQLTypeWrapper` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_غلاف_جرافقل_نوع` | `graphql_api.mapper.GraphQLTypeWrapper.graphql_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير` | `graphql_api.mapper.GraphQLTypeMapper` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_أضف_ابليد_ديريكتيفيس` | `graphql_api.mapper.GraphQLTypeMapper.add_applied_directives` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_أنواع` | `graphql_api.mapper.GraphQLTypeMapper.types` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_رماب` | `graphql_api.mapper.GraphQLTypeMapper.rmap` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_ريجيستير` | `graphql_api.mapper.GraphQLTypeMapper.register` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_سكالار_كلاسيس` | `graphql_api.mapper.GraphQLTypeMapper.scalar_classes` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق` | `graphql_api.mapper.GraphQLTypeMapper.map` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_اتحاد` | `graphql_api.mapper.GraphQLTypeMapper.map_to_union` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_سكالار` | `graphql_api.mapper.GraphQLTypeMapper.map_to_scalar` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_فيلد` | `graphql_api.mapper.GraphQLTypeMapper.map_to_field` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_قائمة` | `graphql_api.mapper.GraphQLTypeMapper.map_to_list` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ليتيرال` | `graphql_api.mapper.GraphQLTypeMapper.map_to_literal` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_وبجيكت` | `graphql_api.mapper.GraphQLTypeMapper.map_to_object` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ينبوت` | `graphql_api.mapper.GraphQLTypeMapper.map_to_input` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ينتيرفاك` | `graphql_api.mapper.GraphQLTypeMapper.map_to_interface` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_طبّق_إلى_ينوم` | `graphql_api.mapper.GraphQLTypeMapper.map_to_enum` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جراف_QL_نوع_مابير_فاليدات` | `graphql_api.mapper.GraphQLTypeMapper.validate` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جلب_قيمة` | `graphql_api.mapper.get_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_جلب_كلاس_فونكس` | `graphql_api.mapper.get_class_funcs` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_هل_جرافقل` | `graphql_api.mapper.is_graphql` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_هل_سكالار` | `graphql_api.mapper.is_scalar` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_هل_مجرد` | `graphql_api.mapper.is_abstract` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_هل_ينتيرفاك` | `graphql_api.mapper.is_interface` | دالة |
| `جراف_كيو_إل_أي_بي_آي_مابير_يكستراكت_انوتاتيد_ديريكتيفيس` | `graphql_api.mapper.extract_annotated_directives` | دالة |
| `جراف_كيو_إل_أي_بي_آي_موتاتيون_ستشيما_موتاتيون_ستشيما_بويلدير` | `graphql_api.mutation_schema.MutationSchemaBuilder` | دالة |
| `جراف_كيو_إل_أي_بي_آي_موتاتيون_ستشيما_موتاتيون_ستشيما_بويلدير_بويلد` | `graphql_api.mutation_schema.MutationSchemaBuilder.build` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_ادابت_ينوم` | `graphql_api.middleware.middleware_adapt_enum` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_استدعاء_كوراوتين` | `graphql_api.middleware.middleware_call_coroutine` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_ريكويست_كونتيكست` | `graphql_api.middleware.middleware_request_context` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_فيلد_كونتيكست` | `graphql_api.middleware.middleware_field_context` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_كاتش_استثناء` | `graphql_api.middleware.middleware_catch_exception` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_كومبينيد` | `graphql_api.middleware.middleware_combined` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ميدليوار_ميدليوار_لوكال_بروكسي` | `graphql_api.middleware.middleware_local_proxy` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_فيلد_كلينير` | `graphql_api.type_utils.FieldCleaner` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_فيلد_كلينير_احذف_فيلد_قائمة` | `graphql_api.type_utils.FieldCleaner.remove_field_list` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_فيلد_كلينير_احذف_فيلدس` | `graphql_api.type_utils.FieldCleaner.remove_fields` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري` | `graphql_api.type_utils.TypeRegistry` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري_جلب_أساس_نوع_اسم` | `graphql_api.type_utils.TypeRegistry.get_base_type_name` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري_صفّي_حسب_سوفيكس` | `graphql_api.type_utils.TypeRegistry.filter_by_suffix` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_ريجيستري_يملك_سوفيكس` | `graphql_api.type_utils.TypeRegistry.has_suffix` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف` | `graphql_api.type_utils.TypeWrapper` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف_ريوراب` | `graphql_api.type_utils.TypeWrapper.rewrap` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف_ونوراب` | `graphql_api.type_utils.TypeWrapper.unwrap` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_غلاف_ونوراب_ويث_ورابيرس` | `graphql_api.type_utils.TypeWrapper.unwrap_with_wrappers` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_كوليكتور` | `graphql_api.type_utils.TypeCollector` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_كوليكتور_كرر_كل_فيلدس` | `graphql_api.type_utils.TypeCollector.iterate_all_fields` | دالة |
| `جراف_كيو_إل_أي_بي_آي_نوع_وتيلس_نوع_كوليكتور_كوليكت_ينتيرفاك_فيلدس` | `graphql_api.type_utils.TypeCollector.collect_interface_fields` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_إلى_كاميل_كاس_نص` | `graphql_api.utils.to_camel_case_text` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_إلى_ينبوت_قيمة` | `graphql_api.utils.to_input_value` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_جلب_فونكتيون_ديف_نود` | `graphql_api.utils.get_function_def_node` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_كرر_فيلدس` | `graphql_api.utils.iterate_fields` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_هتب_كويري` | `graphql_api.utils.http_query` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_هل_اتحاد_من_سينجل_نوع` | `graphql_api.utils.is_union_of_single_type` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_ورل_إلى_است` | `graphql_api.utils.url_to_ast` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_يكسيكوتور_إلى_است` | `graphql_api.utils.executor_to_ast` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_يملك_سينجل_نوع_اتحاد_ريتورن` | `graphql_api.utils.has_single_type_union_return` | دالة |
| `جراف_كيو_إل_أي_بي_آي_وتيلس_يملك_موتابل` | `graphql_api.utils.has_mutable` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور` | `graphql_api.executor.GraphQLBaseExecutor` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور_فاليدات` | `graphql_api.executor.GraphQLBaseExecutor.validate` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور_يكسيكوت` | `graphql_api.executor.GraphQLBaseExecutor.execute` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_أساس_يكسيكوتور_يكسيكوت_اسينك` | `graphql_api.executor.GraphQLBaseExecutor.execute_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور` | `graphql_api.executor.GraphQLExecutor` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور_سوبسكريب` | `graphql_api.executor.GraphQLExecutor.subscribe` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور_يكسيكوت` | `graphql_api.executor.GraphQLExecutor.execute` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_جراف_QL_يكسيكوتور_يكسيكوت_اسينك` | `graphql_api.executor.GraphQLExecutor.execute_async` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_خطأ_بروتيكتيون_يكسيكوتيون_كونتيكست` | `graphql_api.executor.ErrorProtectionExecutionContext` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_خطأ_بروتيكتيون_يكسيكوتيون_كونتيكست_هاندل_فيلد_خطأ` | `graphql_api.executor.ErrorProtectionExecutionContext.handle_field_error` | دالة |
| `جراف_كيو_إل_أي_بي_آي_يكسيكوتور_نو_خطأ_بروتيكتيون_يكسيكوتيون_كونتيكست` | `graphql_api.executor.NoErrorProtectionExecutionContext` | دالة |
| `جراف_كيو_إل_أي_بي_آي_ديريكتيفيس_افتراضي_ديبريكاتيون_ريسون` | `graphql_api.directives.DEFAULT_DEPRECATION_REASON` | ثابت |
