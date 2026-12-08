"""مولّد تلقائياً — مكتبة sf_exit لـ APL.

مكتبة sf_exit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sf_exit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SF_EXIT_FUNCS = {
    "سف_يكسيت_اوث_اوث_إعداد": "sf_exit.auth.AuthConfig",
    "سف_يكسيت_اوث_اوث_خطأ": "sf_exit.auth.AuthError",
    "سف_يكسيت_اوث_باسورد_فلو": "sf_exit.auth.password_flow",
    "سف_يكسيت_اوث_جوت_اودينك": "sf_exit.auth.jwt_audience",
    "سف_يكسيت_اوث_جوت_فلو": "sf_exit.auth.jwt_flow",
    "سف_يكسيت_اوث_سيسيون": "sf_exit.auth.Session",
    "سف_يكسيت_اوث_فروم_سف_كلي": "sf_exit.auth.from_sf_cli",
    "سف_يكسيت_اوث_كلينت_كريدينتيالس_فلو": "sf_exit.auth.client_credentials_flow",
    "سف_يكسيت_اوث_لوجين": "sf_exit.auth.login",
    "سف_يكسيت_اوث_هل_ساندبوكس_ورل": "sf_exit.auth.is_sandbox_url",
    "سف_يكسيت_اوديت_اناليس_كل": "sf_exit.audit.analyse_all",
    "سف_يكسيت_اوديت_اناليس_وبجيكت": "sf_exit.audit.analyse_object",
    "سف_يكسيت_اوديت_شغّل_اوديت": "sf_exit.audit.run_audit",
    "سف_يكسيت_اوديت_فيلد_إحصاءات": "sf_exit.audit.FieldStats",
    "سف_يكسيت_اوديت_فيندينج": "sf_exit.audit.Finding",
    "سف_يكسيت_اوديت_فيندينجس_فور": "sf_exit.audit.findings_for",
    "سف_يكسيت_اوديت_ميتاداتا_ينفينتوري": "sf_exit.audit.metadata_inventory",
    "سف_يكسيت_اوديت_هيلث_سكور": "sf_exit.audit.health_score",
    "سف_يكسيت_اوديت_وبجيكت_إحصاءات": "sf_exit.audit.ObjectStats",
    "سف_يكسيت_اوديت_وفيردوي_وبورتونيتيس": "sf_exit.audit.overdue_opportunities",
    "سف_يكسيت_بروس_بروس_سيرفير": "sf_exit.browse.BrowseServer",
    "سف_يكسيت_بروس_بروس_سيرفير_داشبورد": "sf_exit.browse.BrowseServer.dashboard",
    "سف_يكسيت_بروس_بروس_سيرفير_سيرف_ين_ثريد": "sf_exit.browse.BrowseServer.serve_in_thread",
    "سف_يكسيت_بروس_تشانجيد_ين_شغّل": "sf_exit.browse.changed_in_run",
    "سف_يكسيت_بروس_تشانجيس": "sf_exit.browse.changes",
    "سف_يكسيت_بروس_داشبورد": "sf_exit.browse.dashboard",
    "سف_يكسيت_بروس_ريكورد": "sf_exit.browse.record",
    "سف_يكسيت_بروس_ريكورد_فيليس": "sf_exit.browse.record_files",
    "سف_يكسيت_بروس_ريكورد_هيستوري": "sf_exit.browse.record_history",
    "سف_يكسيت_بروس_سوماري": "sf_exit.browse.summary",
    "سف_يكسيت_بروس_قائمة_كولومنس": "sf_exit.browse.list_columns",
    "سف_يكسيت_بروس_نوت_فاوند": "sf_exit.browse.NotFound",
    "سف_يكسيت_بروس_وبجيكت_قائمة": "sf_exit.browse.object_list",
    "سف_يكسيت_ديسكوفيري_بلان_وبجيكت": "sf_exit.discovery.plan_object",
    "سف_يكسيت_ديسكوفيري_سيليكت_وبجيكتس": "sf_exit.discovery.select_objects",
    "سف_يكسيت_ديسكوفيري_هل_نوت_يكسبورتابل": "sf_exit.discovery.is_not_exportable",
    "سف_يكسيت_ديسكوفيري_وبجيكت_بلان": "sf_exit.discovery.ObjectPlan",
    "سف_يكسيت_ديسكوفيري_وبجيكت_بلان_سوقل": "sf_exit.discovery.ObjectPlan.soql",
    "سف_يكسيت_ديف_ديف_وبجيكت": "sf_exit.diff.diff_object",
    "سف_يكسيت_ديف_ديف_يكسبورتس": "sf_exit.diff.diff_exports",
    "سف_يكسيت_ديف_وبجيكت_ديف": "sf_exit.diff.ObjectDiff",
    "سف_يكسيت_ريستور_بلان_ريستور": "sf_exit.restore.plan_restore",
    "سف_يكسيت_ريستور_تشيك_تارجيت": "sf_exit.restore.check_target",
    "سف_يكسيت_ريستور_ريستور_خطأ": "sf_exit.restore.RestoreError",
    "سف_يكسيت_ريستور_ريستور_نتيجة": "sf_exit.restore.RestoreResult",
    "سف_يكسيت_ريستور_ريستورير": "sf_exit.restore.Restorer",
    "سف_يكسيت_ريستور_ريستورير_شغّل": "sf_exit.restore.Restorer.run",
    "سف_يكسيت_ريستور_وبجيكت_بلان": "sf_exit.restore.ObjectPlan",
    "سف_يكسيت_ستشيما_إنشاء_تابل_سقل": "sf_exit.schema.create_table_sql",
    "سف_يكسيت_ستشيما_تابل_اسم": "sf_exit.schema.table_name",
    "سف_يكسيت_ستشيما_ريفيرينسيس": "sf_exit.schema.references",
    "سف_يكسيت_ستشيما_ستشيما_سقل": "sf_exit.schema.schema_sql",
    "سف_يكسيت_ستشيما_سقل_نوع": "sf_exit.schema.sql_type",
    "سف_يكسيت_ستشيما_كوت_يدينت": "sf_exit.schema.quote_ident",
    "سف_يكسيت_ستشيما_ميرميد_يرد": "sf_exit.schema.mermaid_erd",
    "سف_يكسيت_سقل_تابليس": "sf_exit.sql.tables",
    "سف_يكسيت_سقل_شغّل": "sf_exit.sql.run",
    "سف_يكسيت_سقل_كونيكت": "sf_exit.sql.connect",
    "سف_يكسيت_فهرس_سيرتش": "sf_exit.index.search",
    "سف_يكسيت_فهرس_فتس_كويري": "sf_exit.index.fts_query",
    "سف_يكسيت_فهرس_فلد": "sf_exit.index.Fld",
    "سف_يكسيت_فهرس_فهرس_مسار": "sf_exit.index.index_path",
    "سف_يكسيت_فهرس_كاتالوج": "sf_exit.index.Catalog",
    "سف_يكسيت_فهرس_كاتالوج_تيتليس": "sf_exit.index.Catalog.titles",
    "سف_يكسيت_فهرس_كاتالوج_وبجيكت_فور_يد": "sf_exit.index.Catalog.object_for_id",
    "سف_يكسيت_فهرس_كونيكت": "sf_exit.index.connect",
    "سف_يكسيت_فهرس_وبج": "sf_exit.index.Obj",
    "سف_يكسيت_فهرس_ينسور_فهرس": "sf_exit.index.ensure_index",
    "سف_يكسيت_فيريفي_تشيك": "sf_exit.verify.Check",
    "سف_يكسيت_فيريفي_حمّل_مانيفيست": "sf_exit.verify.load_manifest",
    "سف_يكسيت_فيريفي_عدد_كسف_روس": "sf_exit.verify.count_csv_rows",
    "سف_يكسيت_فيريفي_فيريفي_ليف": "sf_exit.verify.verify_live",
    "سف_يكسيت_فيريفي_فيريفي_وفلين": "sf_exit.verify.verify_offline",
    "سف_يكسيت_كلي_اوث_خيارات": "sf_exit.cli.auth_options",
    "سف_يكسيت_كلي_ريتش_بروجريس": "sf_exit.cli.RichProgress",
    "سف_يكسيت_كلي_ريتش_بروجريس_ادفانك": "sf_exit.cli.RichProgress.advance",
    "سف_يكسيت_كلي_ريتش_بروجريس_بدء": "sf_exit.cli.RichProgress.start",
    "سف_يكسيت_كلي_ريتش_بروجريس_سجل": "sf_exit.cli.RichProgress.log",
    "سف_يكسيت_كلي_ريتش_بروجريس_فاس": "sf_exit.cli.RichProgress.phase",
    "سف_يكسيت_كلي_ريتش_بروجريس_فينيش": "sf_exit.cli.RichProgress.finish",
    "سف_يكسيت_كلي_ماك_كلينت": "sf_exit.cli.make_client",
    "سف_يكسيت_كلي_مين": "sf_exit.cli.main",
    "سف_يكسيت_كلي_هاندل_يرورس": "sf_exit.cli.handle_errors",
    "سف_يكسيت_كلينت_ساليسفورك_خطأ": "sf_exit.client.SalesforceError",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت": "sf_exit.client.SalesforceClient",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_بولك_كويري_إلى_ملف": "sf_exit.client.SalesforceClient.bulk_query_to_file",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_جلب_جسون": "sf_exit.client.SalesforceClient.get_json",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_دونلود": "sf_exit.client.SalesforceClient.download",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_ديسكريب": "sf_exit.client.SalesforceClient.describe",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_ديسكريب_جلوبال": "sf_exit.client.SalesforceClient.describe_global",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_ديسكريب_كثير": "sf_exit.client.SalesforceClient.describe_many",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_ريكورد_كاونتس": "sf_exit.client.SalesforceClient.record_counts",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_ريكويست": "sf_exit.client.SalesforceClient.request",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_عدد": "sf_exit.client.SalesforceClient.count",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_كومبوسيت_جلب": "sf_exit.client.SalesforceClient.composite_get",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_كويري": "sf_exit.client.SalesforceClient.query",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_لاتيست_ابي_فيرسيون": "sf_exit.client.SalesforceClient.latest_api_version",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_ليميتس": "sf_exit.client.SalesforceClient.limits",
    "سف_يكسيت_كلينت_ساليسفورك_كلينت_ورج_معلومات": "sf_exit.client.SalesforceClient.org_info",
    "سف_يكسيت_كلينت_سوقل_كوت": "sf_exit.client.soql_quote",
    "سف_يكسيت_كلينت_ورج_معلومات": "sf_exit.client.OrgInfo",
    "سف_يكسيت_لودير_بارس_تارجيت": "sf_exit.loader.parse_target",
    "سف_يكسيت_لودير_تابل": "sf_exit.loader.Table",
    "سف_يكسيت_لودير_حمّل": "sf_exit.loader.load",
    "سف_يكسيت_لودير_حمّل_خطأ": "sf_exit.loader.LoadError",
    "سف_يكسيت_لودير_ديسكوفير_تابليس": "sf_exit.loader.discover_tables",
    "سف_يكسيت_مكب_تول_خطأ": "sf_exit.mcp.ToolError",
    "سف_يكسيت_مكب_سيرف": "sf_exit.mcp.serve",
    "سف_يكسيت_مكب_مكب_سيرفير": "sf_exit.mcp.McpServer",
    "سف_يكسيت_مكب_مكب_سيرفير_سيرف": "sf_exit.mcp.McpServer.serve",
    "سف_يكسيت_مكب_مكب_سيرفير_هاندل": "sf_exit.mcp.McpServer.handle",
    "سف_يكسيت_مكب_يكسبورت_تولس": "sf_exit.mcp.ExportTools",
    "سف_يكسيت_مكب_يكسبورت_تولس_اوديت_فيندينجس": "sf_exit.mcp.ExportTools.audit_findings",
    "سف_يكسيت_مكب_يكسبورت_تولس_جلب_ريكورد": "sf_exit.mcp.ExportTools.get_record",
    "سف_يكسيت_مكب_يكسبورت_تولس_جلب_ريكورد_هيستوري": "sf_exit.mcp.ExportTools.get_record_history",
    "سف_يكسيت_مكب_يكسبورت_تولس_ديسكريب_وبجيكت": "sf_exit.mcp.ExportTools.describe_object",
    "سف_يكسيت_مكب_يكسبورت_تولس_سيرتش": "sf_exit.mcp.ExportTools.search",
    "سف_يكسيت_مكب_يكسبورت_تولس_قائمة_وبجيكتس": "sf_exit.mcp.ExportTools.list_objects",
    "سف_يكسيت_مكب_يكسبورت_تولس_كويري": "sf_exit.mcp.ExportTools.query",
    "سف_يكسيت_ميتاداتا_بلان_ميمبيرس": "sf_exit.metadata.plan_members",
    "سف_يكسيت_ميتاداتا_ميتاداتا_كلينت": "sf_exit.metadata.MetadataClient",
    "سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_استدعاء": "sf_exit.metadata.MetadataClient.call",
    "سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_ديسكريب": "sf_exit.metadata.MetadataClient.describe",
    "سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_ريتريف": "sf_exit.metadata.MetadataClient.retrieve",
    "سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_قائمة": "sf_exit.metadata.MetadataClient.list",
    "سف_يكسيت_ميتاداتا_ميتاداتا_نتيجة": "sf_exit.metadata.MetadataResult",
    "سف_يكسيت_ميتاداتا_ميرج_بيرميسيون_كسمل": "sf_exit.metadata.merge_permission_xml",
    "سف_يكسيت_ميتاداتا_يكسبورت_ميتاداتا": "sf_exit.metadata.export_metadata",
    "سف_يكسيت_هيستوري_بارس_وهين": "sf_exit.history.parse_when",
    "سف_يكسيت_هيستوري_باسيلين": "sf_exit.history.baseline",
    "سف_يكسيت_هيستوري_تشانجيد_ريكوردس": "sf_exit.history.changed_records",
    "سف_يكسيت_هيستوري_ديف_روس": "sf_exit.history.diff_rows",
    "سف_يكسيت_هيستوري_رونس": "sf_exit.history.runs",
    "سف_يكسيت_هيستوري_ريكورد_هيستوري": "sf_exit.history.record_history",
    "سف_يكسيت_هيستوري_سنابشوت": "sf_exit.history.snapshot",
    "سف_يكسيت_هيستوري_شغّل": "sf_exit.history.Run",
    "سف_يكسيت_هيستوري_هيستوري_خطأ": "sf_exit.history.HistoryError",
    "سف_يكسيت_وتيلس_ساف_فيلينام": "sf_exit.utils.safe_filename",
    "سف_يكسيت_وتيلس_ملف_شا_256": "sf_exit.utils.file_sha256",
    "سف_يكسيت_وتيلس_هومان_بايتات": "sf_exit.utils.human_bytes",
    "سف_يكسيت_وتيلس_وتكنو": "sf_exit.utils.utcnow",
    "سف_يكسيت_يكسبورتير_اكتب_ريكوردس_كسف": "sf_exit.exporter.write_records_csv",
    "سف_يكسيت_يكسبورتير_بروجريس": "sf_exit.exporter.Progress",
    "سف_يكسيت_يكسبورتير_بروجريس_ادفانك": "sf_exit.exporter.Progress.advance",
    "سف_يكسيت_يكسبورتير_بروجريس_بدء": "sf_exit.exporter.Progress.start",
    "سف_يكسيت_يكسبورتير_بروجريس_سجل": "sf_exit.exporter.Progress.log",
    "سف_يكسيت_يكسبورتير_بروجريس_فاس": "sf_exit.exporter.Progress.phase",
    "سف_يكسيت_يكسبورتير_بروجريس_فينيش": "sf_exit.exporter.Progress.finish",
    "سف_يكسيت_يكسبورتير_جديد_ستامب": "sf_exit.exporter.new_stamp",
    "سف_يكسيت_يكسبورتير_حالة": "sf_exit.exporter.State",
    "سف_يكسيت_يكسبورتير_حالة_بوت": "sf_exit.exporter.State.put",
    "سف_يكسيت_يكسبورتير_حالة_جلب": "sf_exit.exporter.State.get",
    "سف_يكسيت_يكسبورتير_حالة_كومبليت": "sf_exit.exporter.State.complete",
    "سف_يكسيت_يكسبورتير_ريندير_ريبورت": "sf_exit.exporter.render_report",
    "سف_يكسيت_يكسبورتير_وبجيكت_نتيجة": "sf_exit.exporter.ObjectResult",
    "سف_يكسيت_يكسبورتير_وبجيكت_نتيجة_فروم_قاموس": "sf_exit.exporter.ObjectResult.from_dict",
    "سف_يكسيت_يكسبورتير_يكسبورت_خطأ": "sf_exit.exporter.ExportError",
    "سف_يكسيت_يكسبورتير_يكسبورت_خيارات": "sf_exit.exporter.ExportOptions",
    "سف_يكسيت_يكسبورتير_يكسبورت_نتيجة": "sf_exit.exporter.ExportResult",
    "سف_يكسيت_يكسبورتير_يكسبورتير": "sf_exit.exporter.Exporter",
    "سف_يكسيت_يكسبورتير_يكسبورتير_اكتب_اوتبوتس": "sf_exit.exporter.Exporter.write_outputs",
    "سف_يكسيت_يكسبورتير_يكسبورتير_ديسكوفير": "sf_exit.exporter.Exporter.discover",
    "سف_يكسيت_يكسبورتير_يكسبورتير_شغّل": "sf_exit.exporter.Exporter.run",
    "سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_باتش": "sf_exit.exporter.Exporter.export_batch",
    "سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_ريكوردس": "sf_exit.exporter.Exporter.export_records",
    "سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_فيليس": "sf_exit.exporter.Exporter.export_files",
    "سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_كونتينت_دوكومينت_لينكس": "sf_exit.exporter.Exporter.export_content_document_links",
    "سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_ميتاداتا": "sf_exit.exporter.Exporter.export_metadata",
    "سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_وبجيكت": "sf_exit.exporter.Exporter.export_object",
}

SF_EXIT_CONSTS = {
    "سف_يكسيت_اوث_برودوكتيون_LOGIN": "sf_exit.auth.PRODUCTION_LOGIN",
    "سف_يكسيت_اوث_ساندبوكس_LOGIN": "sf_exit.auth.SANDBOX_LOGIN",
    "سف_يكسيت_اوديت_LARGE_وبجيكت_فيلدس": "sf_exit.audit.LARGE_OBJECT_FIELDS",
    "سف_يكسيت_اوديت_MIN_ROWS_FOR_USAGE": "sf_exit.audit.MIN_ROWS_FOR_USAGE",
    "سف_يكسيت_اوديت_RARE_FILL": "sf_exit.audit.RARE_FILL",
    "سف_يكسيت_اوديت_باراليل_ثريشولد_BYTES": "sf_exit.audit.PARALLEL_THRESHOLD_BYTES",
    "سف_يكسيت_بروس_PAGE": "sf_exit.browse.PAGE",
    "سف_يكسيت_بروس_PAGE_HTML": "sf_exit.browse.PAGE_HTML",
    "سف_يكسيت_ديف_باراليل_ثريشولد_BYTES": "sf_exit.diff.PARALLEL_THRESHOLD_BYTES",
    "سف_يكسيت_ريستور_BATCH": "sf_exit.restore.BATCH",
    "سف_يكسيت_ريستور_BULK_بريسينك": "sf_exit.restore.BULK_PRESENCE",
    "سف_يكسيت_فهرس_INDEX_فيرسيون": "sf_exit.index.INDEX_VERSION",
    "سف_يكسيت_كلي_بانير": "sf_exit.cli.BANNER",
    "سف_يكسيت_كلي_ساندبوكس_LOGIN": "sf_exit.cli.SANDBOX_LOGIN",
    "سف_يكسيت_كلينت_USER_AGENT": "sf_exit.client.USER_AGENT",
    "سف_يكسيت_كلينت_فالباك_API_فيرسيون": "sf_exit.client.FALLBACK_API_VERSION",
    "سف_يكسيت_كلينت_كومبوسيت_BATCH_SIZE": "sf_exit.client.COMPOSITE_BATCH_SIZE",
    "سف_يكسيت_كلينت_كومبوسيت_MAX": "sf_exit.client.COMPOSITE_MAX",
    "سف_يكسيت_كلينت_كومبوسيت_MAX_كويريس": "sf_exit.client.COMPOSITE_MAX_QUERIES",
    "سف_يكسيت_مكب_MAX_CELL": "sf_exit.mcp.MAX_CELL",
    "سف_يكسيت_مكب_MAX_ROWS": "sf_exit.mcp.MAX_ROWS",
    "سف_يكسيت_ميتاداتا_MAX_TYPES_PER_ريتريف": "sf_exit.metadata.MAX_TYPES_PER_RETRIEVE",
    "سف_يكسيت_ميتاداتا_MAX_ميمبيرس_PER_ريتريف": "sf_exit.metadata.MAX_MEMBERS_PER_RETRIEVE",
    "سف_يكسيت_ميتاداتا_NS": "sf_exit.metadata.NS",
    "سف_يكسيت_يكسبورتير_BULK_ثريشولد": "sf_exit.exporter.BULK_THRESHOLD",
    "سف_يكسيت_يكسبورتير_CDL_CHUNK": "sf_exit.exporter.CDL_CHUNK",
    "سف_يكسيت_يكسبورتير_MAX_REST_SOQL": "sf_exit.exporter.MAX_REST_SOQL",
    "سف_يكسيت_يكسبورتير_كومبوسيت_MAX": "sf_exit.exporter.COMPOSITE_MAX",
    "سف_يكسيت_يكسبورتير_كومبوسيت_MAX_كويريس": "sf_exit.exporter.COMPOSITE_MAX_QUERIES",
    "سف_يكسيت_يكسبورتير_هيستوري_MAX_BYTES": "sf_exit.exporter.HISTORY_MAX_BYTES",
}

IMPORT_MODULES = ['sf_exit', 'sf_exit.audit', 'sf_exit.auth', 'sf_exit.browse', 'sf_exit.cli', 'sf_exit.client', 'sf_exit.diff', 'sf_exit.discovery', 'sf_exit.exporter', 'sf_exit.history', 'sf_exit.index', 'sf_exit.loader', 'sf_exit.mcp', 'sf_exit.metadata', 'sf_exit.restore', 'sf_exit.schema', 'sf_exit.sql', 'sf_exit.utils', 'sf_exit.verify']
IMPORT_CHECK = r"(?<![\w.])(?:sf_exit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SF_EXIT_HELP = [
    "# sf_exit - مكتبة sf_exit للغة APL",
]

_SF_EXIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sf_exit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SF_EXIT_CONSTS:
        return SF_EXIT_CONSTS[word]
    if word in SF_EXIT_FUNCS:
        return SF_EXIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SF_EXIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SF_EXIT_TOKEN.sub(_sf_exit_replace, text)
