# مكتبة sf_exit للغة APL

مكتبة sf_exit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sf_exit`.

## التثبيت

```
عمار مكتبة تحميل sf_exit
```

أو من داخل مشروعك:

```apl
استورد sf_exit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sf_exit`، فلازم تكون متسطبة:

```
pip install sf-exit
```

## الكلمات اللي بتضيفها

**199 عنصراً عربياً** (الدوال: 169، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سف_يكسيت_اوث_اوث_إعداد` | `sf_exit.auth.AuthConfig` | دالة |
| `سف_يكسيت_اوث_اوث_خطأ` | `sf_exit.auth.AuthError` | دالة |
| `سف_يكسيت_اوث_باسورد_فلو` | `sf_exit.auth.password_flow` | دالة |
| `سف_يكسيت_اوث_جوت_اودينك` | `sf_exit.auth.jwt_audience` | دالة |
| `سف_يكسيت_اوث_جوت_فلو` | `sf_exit.auth.jwt_flow` | دالة |
| `سف_يكسيت_اوث_سيسيون` | `sf_exit.auth.Session` | دالة |
| `سف_يكسيت_اوث_فروم_سف_كلي` | `sf_exit.auth.from_sf_cli` | دالة |
| `سف_يكسيت_اوث_كلينت_كريدينتيالس_فلو` | `sf_exit.auth.client_credentials_flow` | دالة |
| `سف_يكسيت_اوث_لوجين` | `sf_exit.auth.login` | دالة |
| `سف_يكسيت_اوث_هل_ساندبوكس_ورل` | `sf_exit.auth.is_sandbox_url` | دالة |
| `سف_يكسيت_اوديت_اناليس_كل` | `sf_exit.audit.analyse_all` | دالة |
| `سف_يكسيت_اوديت_اناليس_وبجيكت` | `sf_exit.audit.analyse_object` | دالة |
| `سف_يكسيت_اوديت_شغّل_اوديت` | `sf_exit.audit.run_audit` | دالة |
| `سف_يكسيت_اوديت_فيلد_إحصاءات` | `sf_exit.audit.FieldStats` | دالة |
| `سف_يكسيت_اوديت_فيندينج` | `sf_exit.audit.Finding` | دالة |
| `سف_يكسيت_اوديت_فيندينجس_فور` | `sf_exit.audit.findings_for` | دالة |
| `سف_يكسيت_اوديت_ميتاداتا_ينفينتوري` | `sf_exit.audit.metadata_inventory` | دالة |
| `سف_يكسيت_اوديت_هيلث_سكور` | `sf_exit.audit.health_score` | دالة |
| `سف_يكسيت_اوديت_وبجيكت_إحصاءات` | `sf_exit.audit.ObjectStats` | دالة |
| `سف_يكسيت_اوديت_وفيردوي_وبورتونيتيس` | `sf_exit.audit.overdue_opportunities` | دالة |
| `سف_يكسيت_بروس_بروس_سيرفير` | `sf_exit.browse.BrowseServer` | دالة |
| `سف_يكسيت_بروس_بروس_سيرفير_داشبورد` | `sf_exit.browse.BrowseServer.dashboard` | دالة |
| `سف_يكسيت_بروس_بروس_سيرفير_سيرف_ين_ثريد` | `sf_exit.browse.BrowseServer.serve_in_thread` | دالة |
| `سف_يكسيت_بروس_تشانجيد_ين_شغّل` | `sf_exit.browse.changed_in_run` | دالة |
| `سف_يكسيت_بروس_تشانجيس` | `sf_exit.browse.changes` | دالة |
| `سف_يكسيت_بروس_داشبورد` | `sf_exit.browse.dashboard` | دالة |
| `سف_يكسيت_بروس_ريكورد` | `sf_exit.browse.record` | دالة |
| `سف_يكسيت_بروس_ريكورد_فيليس` | `sf_exit.browse.record_files` | دالة |
| `سف_يكسيت_بروس_ريكورد_هيستوري` | `sf_exit.browse.record_history` | دالة |
| `سف_يكسيت_بروس_سوماري` | `sf_exit.browse.summary` | دالة |
| `سف_يكسيت_بروس_قائمة_كولومنس` | `sf_exit.browse.list_columns` | دالة |
| `سف_يكسيت_بروس_نوت_فاوند` | `sf_exit.browse.NotFound` | دالة |
| `سف_يكسيت_بروس_وبجيكت_قائمة` | `sf_exit.browse.object_list` | دالة |
| `سف_يكسيت_ديسكوفيري_بلان_وبجيكت` | `sf_exit.discovery.plan_object` | دالة |
| `سف_يكسيت_ديسكوفيري_سيليكت_وبجيكتس` | `sf_exit.discovery.select_objects` | دالة |
| `سف_يكسيت_ديسكوفيري_هل_نوت_يكسبورتابل` | `sf_exit.discovery.is_not_exportable` | دالة |
| `سف_يكسيت_ديسكوفيري_وبجيكت_بلان` | `sf_exit.discovery.ObjectPlan` | دالة |
| `سف_يكسيت_ديسكوفيري_وبجيكت_بلان_سوقل` | `sf_exit.discovery.ObjectPlan.soql` | دالة |
| `سف_يكسيت_ديف_ديف_وبجيكت` | `sf_exit.diff.diff_object` | دالة |
| `سف_يكسيت_ديف_ديف_يكسبورتس` | `sf_exit.diff.diff_exports` | دالة |
| `سف_يكسيت_ديف_وبجيكت_ديف` | `sf_exit.diff.ObjectDiff` | دالة |
| `سف_يكسيت_ريستور_بلان_ريستور` | `sf_exit.restore.plan_restore` | دالة |
| `سف_يكسيت_ريستور_تشيك_تارجيت` | `sf_exit.restore.check_target` | دالة |
| `سف_يكسيت_ريستور_ريستور_خطأ` | `sf_exit.restore.RestoreError` | دالة |
| `سف_يكسيت_ريستور_ريستور_نتيجة` | `sf_exit.restore.RestoreResult` | دالة |
| `سف_يكسيت_ريستور_ريستورير` | `sf_exit.restore.Restorer` | دالة |
| `سف_يكسيت_ريستور_ريستورير_شغّل` | `sf_exit.restore.Restorer.run` | دالة |
| `سف_يكسيت_ريستور_وبجيكت_بلان` | `sf_exit.restore.ObjectPlan` | دالة |
| `سف_يكسيت_ستشيما_إنشاء_تابل_سقل` | `sf_exit.schema.create_table_sql` | دالة |
| `سف_يكسيت_ستشيما_تابل_اسم` | `sf_exit.schema.table_name` | دالة |
| `سف_يكسيت_ستشيما_ريفيرينسيس` | `sf_exit.schema.references` | دالة |
| `سف_يكسيت_ستشيما_ستشيما_سقل` | `sf_exit.schema.schema_sql` | دالة |
| `سف_يكسيت_ستشيما_سقل_نوع` | `sf_exit.schema.sql_type` | دالة |
| `سف_يكسيت_ستشيما_كوت_يدينت` | `sf_exit.schema.quote_ident` | دالة |
| `سف_يكسيت_ستشيما_ميرميد_يرد` | `sf_exit.schema.mermaid_erd` | دالة |
| `سف_يكسيت_سقل_تابليس` | `sf_exit.sql.tables` | دالة |
| `سف_يكسيت_سقل_شغّل` | `sf_exit.sql.run` | دالة |
| `سف_يكسيت_سقل_كونيكت` | `sf_exit.sql.connect` | دالة |
| `سف_يكسيت_فهرس_سيرتش` | `sf_exit.index.search` | دالة |
| `سف_يكسيت_فهرس_فتس_كويري` | `sf_exit.index.fts_query` | دالة |
| `سف_يكسيت_فهرس_فلد` | `sf_exit.index.Fld` | دالة |
| `سف_يكسيت_فهرس_فهرس_مسار` | `sf_exit.index.index_path` | دالة |
| `سف_يكسيت_فهرس_كاتالوج` | `sf_exit.index.Catalog` | دالة |
| `سف_يكسيت_فهرس_كاتالوج_تيتليس` | `sf_exit.index.Catalog.titles` | دالة |
| `سف_يكسيت_فهرس_كاتالوج_وبجيكت_فور_يد` | `sf_exit.index.Catalog.object_for_id` | دالة |
| `سف_يكسيت_فهرس_كونيكت` | `sf_exit.index.connect` | دالة |
| `سف_يكسيت_فهرس_وبج` | `sf_exit.index.Obj` | دالة |
| `سف_يكسيت_فهرس_ينسور_فهرس` | `sf_exit.index.ensure_index` | دالة |
| `سف_يكسيت_فيريفي_تشيك` | `sf_exit.verify.Check` | دالة |
| `سف_يكسيت_فيريفي_حمّل_مانيفيست` | `sf_exit.verify.load_manifest` | دالة |
| `سف_يكسيت_فيريفي_عدد_كسف_روس` | `sf_exit.verify.count_csv_rows` | دالة |
| `سف_يكسيت_فيريفي_فيريفي_ليف` | `sf_exit.verify.verify_live` | دالة |
| `سف_يكسيت_فيريفي_فيريفي_وفلين` | `sf_exit.verify.verify_offline` | دالة |
| `سف_يكسيت_كلي_اوث_خيارات` | `sf_exit.cli.auth_options` | دالة |
| `سف_يكسيت_كلي_ريتش_بروجريس` | `sf_exit.cli.RichProgress` | دالة |
| `سف_يكسيت_كلي_ريتش_بروجريس_ادفانك` | `sf_exit.cli.RichProgress.advance` | دالة |
| `سف_يكسيت_كلي_ريتش_بروجريس_بدء` | `sf_exit.cli.RichProgress.start` | دالة |
| `سف_يكسيت_كلي_ريتش_بروجريس_سجل` | `sf_exit.cli.RichProgress.log` | دالة |
| `سف_يكسيت_كلي_ريتش_بروجريس_فاس` | `sf_exit.cli.RichProgress.phase` | دالة |
| `سف_يكسيت_كلي_ريتش_بروجريس_فينيش` | `sf_exit.cli.RichProgress.finish` | دالة |
| `سف_يكسيت_كلي_ماك_كلينت` | `sf_exit.cli.make_client` | دالة |
| `سف_يكسيت_كلي_مين` | `sf_exit.cli.main` | دالة |
| `سف_يكسيت_كلي_هاندل_يرورس` | `sf_exit.cli.handle_errors` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_خطأ` | `sf_exit.client.SalesforceError` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت` | `sf_exit.client.SalesforceClient` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_بولك_كويري_إلى_ملف` | `sf_exit.client.SalesforceClient.bulk_query_to_file` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_جلب_جسون` | `sf_exit.client.SalesforceClient.get_json` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_دونلود` | `sf_exit.client.SalesforceClient.download` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_ديسكريب` | `sf_exit.client.SalesforceClient.describe` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_ديسكريب_جلوبال` | `sf_exit.client.SalesforceClient.describe_global` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_ديسكريب_كثير` | `sf_exit.client.SalesforceClient.describe_many` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_ريكورد_كاونتس` | `sf_exit.client.SalesforceClient.record_counts` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_ريكويست` | `sf_exit.client.SalesforceClient.request` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_عدد` | `sf_exit.client.SalesforceClient.count` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_كومبوسيت_جلب` | `sf_exit.client.SalesforceClient.composite_get` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_كويري` | `sf_exit.client.SalesforceClient.query` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_لاتيست_ابي_فيرسيون` | `sf_exit.client.SalesforceClient.latest_api_version` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_ليميتس` | `sf_exit.client.SalesforceClient.limits` | دالة |
| `سف_يكسيت_كلينت_ساليسفورك_كلينت_ورج_معلومات` | `sf_exit.client.SalesforceClient.org_info` | دالة |
| `سف_يكسيت_كلينت_سوقل_كوت` | `sf_exit.client.soql_quote` | دالة |
| `سف_يكسيت_كلينت_ورج_معلومات` | `sf_exit.client.OrgInfo` | دالة |
| `سف_يكسيت_لودير_بارس_تارجيت` | `sf_exit.loader.parse_target` | دالة |
| `سف_يكسيت_لودير_تابل` | `sf_exit.loader.Table` | دالة |
| `سف_يكسيت_لودير_حمّل` | `sf_exit.loader.load` | دالة |
| `سف_يكسيت_لودير_حمّل_خطأ` | `sf_exit.loader.LoadError` | دالة |
| `سف_يكسيت_لودير_ديسكوفير_تابليس` | `sf_exit.loader.discover_tables` | دالة |
| `سف_يكسيت_مكب_تول_خطأ` | `sf_exit.mcp.ToolError` | دالة |
| `سف_يكسيت_مكب_سيرف` | `sf_exit.mcp.serve` | دالة |
| `سف_يكسيت_مكب_مكب_سيرفير` | `sf_exit.mcp.McpServer` | دالة |
| `سف_يكسيت_مكب_مكب_سيرفير_سيرف` | `sf_exit.mcp.McpServer.serve` | دالة |
| `سف_يكسيت_مكب_مكب_سيرفير_هاندل` | `sf_exit.mcp.McpServer.handle` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس` | `sf_exit.mcp.ExportTools` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس_اوديت_فيندينجس` | `sf_exit.mcp.ExportTools.audit_findings` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس_جلب_ريكورد` | `sf_exit.mcp.ExportTools.get_record` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس_جلب_ريكورد_هيستوري` | `sf_exit.mcp.ExportTools.get_record_history` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس_ديسكريب_وبجيكت` | `sf_exit.mcp.ExportTools.describe_object` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس_سيرتش` | `sf_exit.mcp.ExportTools.search` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس_قائمة_وبجيكتس` | `sf_exit.mcp.ExportTools.list_objects` | دالة |
| `سف_يكسيت_مكب_يكسبورت_تولس_كويري` | `sf_exit.mcp.ExportTools.query` | دالة |
| `سف_يكسيت_ميتاداتا_بلان_ميمبيرس` | `sf_exit.metadata.plan_members` | دالة |
| `سف_يكسيت_ميتاداتا_ميتاداتا_كلينت` | `sf_exit.metadata.MetadataClient` | دالة |
| `سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_استدعاء` | `sf_exit.metadata.MetadataClient.call` | دالة |
| `سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_ديسكريب` | `sf_exit.metadata.MetadataClient.describe` | دالة |
| `سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_ريتريف` | `sf_exit.metadata.MetadataClient.retrieve` | دالة |
| `سف_يكسيت_ميتاداتا_ميتاداتا_كلينت_قائمة` | `sf_exit.metadata.MetadataClient.list` | دالة |
| `سف_يكسيت_ميتاداتا_ميتاداتا_نتيجة` | `sf_exit.metadata.MetadataResult` | دالة |
| `سف_يكسيت_ميتاداتا_ميرج_بيرميسيون_كسمل` | `sf_exit.metadata.merge_permission_xml` | دالة |
| `سف_يكسيت_ميتاداتا_يكسبورت_ميتاداتا` | `sf_exit.metadata.export_metadata` | دالة |
| `سف_يكسيت_هيستوري_بارس_وهين` | `sf_exit.history.parse_when` | دالة |
| `سف_يكسيت_هيستوري_باسيلين` | `sf_exit.history.baseline` | دالة |
| `سف_يكسيت_هيستوري_تشانجيد_ريكوردس` | `sf_exit.history.changed_records` | دالة |
| `سف_يكسيت_هيستوري_ديف_روس` | `sf_exit.history.diff_rows` | دالة |
| `سف_يكسيت_هيستوري_رونس` | `sf_exit.history.runs` | دالة |
| `سف_يكسيت_هيستوري_ريكورد_هيستوري` | `sf_exit.history.record_history` | دالة |
| `سف_يكسيت_هيستوري_سنابشوت` | `sf_exit.history.snapshot` | دالة |
| `سف_يكسيت_هيستوري_شغّل` | `sf_exit.history.Run` | دالة |
| `سف_يكسيت_هيستوري_هيستوري_خطأ` | `sf_exit.history.HistoryError` | دالة |
| `سف_يكسيت_وتيلس_ساف_فيلينام` | `sf_exit.utils.safe_filename` | دالة |
| `سف_يكسيت_وتيلس_ملف_شا_256` | `sf_exit.utils.file_sha256` | دالة |
| `سف_يكسيت_وتيلس_هومان_بايتات` | `sf_exit.utils.human_bytes` | دالة |
| `سف_يكسيت_وتيلس_وتكنو` | `sf_exit.utils.utcnow` | دالة |
| `سف_يكسيت_يكسبورتير_اكتب_ريكوردس_كسف` | `sf_exit.exporter.write_records_csv` | دالة |
| `سف_يكسيت_يكسبورتير_بروجريس` | `sf_exit.exporter.Progress` | دالة |
| `سف_يكسيت_يكسبورتير_بروجريس_ادفانك` | `sf_exit.exporter.Progress.advance` | دالة |
| `سف_يكسيت_يكسبورتير_بروجريس_بدء` | `sf_exit.exporter.Progress.start` | دالة |
| `سف_يكسيت_يكسبورتير_بروجريس_سجل` | `sf_exit.exporter.Progress.log` | دالة |
| `سف_يكسيت_يكسبورتير_بروجريس_فاس` | `sf_exit.exporter.Progress.phase` | دالة |
| `سف_يكسيت_يكسبورتير_بروجريس_فينيش` | `sf_exit.exporter.Progress.finish` | دالة |
| `سف_يكسيت_يكسبورتير_جديد_ستامب` | `sf_exit.exporter.new_stamp` | دالة |
| `سف_يكسيت_يكسبورتير_حالة` | `sf_exit.exporter.State` | دالة |
| `سف_يكسيت_يكسبورتير_حالة_بوت` | `sf_exit.exporter.State.put` | دالة |
| `سف_يكسيت_يكسبورتير_حالة_جلب` | `sf_exit.exporter.State.get` | دالة |
| `سف_يكسيت_يكسبورتير_حالة_كومبليت` | `sf_exit.exporter.State.complete` | دالة |
| `سف_يكسيت_يكسبورتير_ريندير_ريبورت` | `sf_exit.exporter.render_report` | دالة |
| `سف_يكسيت_يكسبورتير_وبجيكت_نتيجة` | `sf_exit.exporter.ObjectResult` | دالة |
| `سف_يكسيت_يكسبورتير_وبجيكت_نتيجة_فروم_قاموس` | `sf_exit.exporter.ObjectResult.from_dict` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورت_خطأ` | `sf_exit.exporter.ExportError` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورت_خيارات` | `sf_exit.exporter.ExportOptions` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورت_نتيجة` | `sf_exit.exporter.ExportResult` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير` | `sf_exit.exporter.Exporter` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_اكتب_اوتبوتس` | `sf_exit.exporter.Exporter.write_outputs` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_ديسكوفير` | `sf_exit.exporter.Exporter.discover` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_شغّل` | `sf_exit.exporter.Exporter.run` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_باتش` | `sf_exit.exporter.Exporter.export_batch` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_ريكوردس` | `sf_exit.exporter.Exporter.export_records` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_فيليس` | `sf_exit.exporter.Exporter.export_files` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_كونتينت_دوكومينت_لينكس` | `sf_exit.exporter.Exporter.export_content_document_links` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_ميتاداتا` | `sf_exit.exporter.Exporter.export_metadata` | دالة |
| `سف_يكسيت_يكسبورتير_يكسبورتير_يكسبورت_وبجيكت` | `sf_exit.exporter.Exporter.export_object` | دالة |
| `سف_يكسيت_اوث_برودوكتيون_LOGIN` | `sf_exit.auth.PRODUCTION_LOGIN` | ثابت |
| `سف_يكسيت_اوث_ساندبوكس_LOGIN` | `sf_exit.auth.SANDBOX_LOGIN` | ثابت |
| `سف_يكسيت_اوديت_LARGE_وبجيكت_فيلدس` | `sf_exit.audit.LARGE_OBJECT_FIELDS` | ثابت |
| `سف_يكسيت_اوديت_MIN_ROWS_FOR_USAGE` | `sf_exit.audit.MIN_ROWS_FOR_USAGE` | ثابت |
| `سف_يكسيت_اوديت_RARE_FILL` | `sf_exit.audit.RARE_FILL` | ثابت |
| `سف_يكسيت_اوديت_باراليل_ثريشولد_BYTES` | `sf_exit.audit.PARALLEL_THRESHOLD_BYTES` | ثابت |
| `سف_يكسيت_بروس_PAGE` | `sf_exit.browse.PAGE` | ثابت |
| `سف_يكسيت_بروس_PAGE_HTML` | `sf_exit.browse.PAGE_HTML` | ثابت |
| `سف_يكسيت_ديف_باراليل_ثريشولد_BYTES` | `sf_exit.diff.PARALLEL_THRESHOLD_BYTES` | ثابت |
| `سف_يكسيت_ريستور_BATCH` | `sf_exit.restore.BATCH` | ثابت |
| `سف_يكسيت_ريستور_BULK_بريسينك` | `sf_exit.restore.BULK_PRESENCE` | ثابت |
| `سف_يكسيت_فهرس_INDEX_فيرسيون` | `sf_exit.index.INDEX_VERSION` | ثابت |
| `سف_يكسيت_كلي_بانير` | `sf_exit.cli.BANNER` | ثابت |
| `سف_يكسيت_كلي_ساندبوكس_LOGIN` | `sf_exit.cli.SANDBOX_LOGIN` | ثابت |
| `سف_يكسيت_كلينت_USER_AGENT` | `sf_exit.client.USER_AGENT` | ثابت |
| `سف_يكسيت_كلينت_فالباك_API_فيرسيون` | `sf_exit.client.FALLBACK_API_VERSION` | ثابت |
| `سف_يكسيت_كلينت_كومبوسيت_BATCH_SIZE` | `sf_exit.client.COMPOSITE_BATCH_SIZE` | ثابت |
| `سف_يكسيت_كلينت_كومبوسيت_MAX` | `sf_exit.client.COMPOSITE_MAX` | ثابت |
| `سف_يكسيت_كلينت_كومبوسيت_MAX_كويريس` | `sf_exit.client.COMPOSITE_MAX_QUERIES` | ثابت |
| `سف_يكسيت_مكب_MAX_CELL` | `sf_exit.mcp.MAX_CELL` | ثابت |
| `سف_يكسيت_مكب_MAX_ROWS` | `sf_exit.mcp.MAX_ROWS` | ثابت |
| `سف_يكسيت_ميتاداتا_MAX_TYPES_PER_ريتريف` | `sf_exit.metadata.MAX_TYPES_PER_RETRIEVE` | ثابت |
| `سف_يكسيت_ميتاداتا_MAX_ميمبيرس_PER_ريتريف` | `sf_exit.metadata.MAX_MEMBERS_PER_RETRIEVE` | ثابت |
| `سف_يكسيت_ميتاداتا_NS` | `sf_exit.metadata.NS` | ثابت |
| `سف_يكسيت_يكسبورتير_BULK_ثريشولد` | `sf_exit.exporter.BULK_THRESHOLD` | ثابت |
| `سف_يكسيت_يكسبورتير_CDL_CHUNK` | `sf_exit.exporter.CDL_CHUNK` | ثابت |
| `سف_يكسيت_يكسبورتير_MAX_REST_SOQL` | `sf_exit.exporter.MAX_REST_SOQL` | ثابت |
| `سف_يكسيت_يكسبورتير_كومبوسيت_MAX` | `sf_exit.exporter.COMPOSITE_MAX` | ثابت |
| `سف_يكسيت_يكسبورتير_كومبوسيت_MAX_كويريس` | `sf_exit.exporter.COMPOSITE_MAX_QUERIES` | ثابت |
| `سف_يكسيت_يكسبورتير_هيستوري_MAX_BYTES` | `sf_exit.exporter.HISTORY_MAX_BYTES` | ثابت |
