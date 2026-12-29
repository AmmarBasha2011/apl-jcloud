Last updated: 2026-12-21

# مكتبة jcloud للغة APL

مكتبة jcloud للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jcloud`.

## التثبيت

```
عمار مكتبة تحميل jcloud
```

أو من داخل مشروعك:

```apl
استورد jcloud
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jcloud`، فلازم تكون متسطبة:

```
pip install jcloud
```

## الكلمات اللي بتضيفها

**161 عنصراً عربياً** (الدوال: 139، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_موجة_ثالثة_ابي_إنشاء` | `jcloud.api.create` | دالة |
| `باي_موجة_ثالثة_ابي_احذف` | `jcloud.api.remove` | دالة |
| `باي_موجة_ثالثة_ابي_اسينسيفي` | `jcloud.api.asyncify` | دالة |
| `باي_موجة_ثالثة_ابي_باوس` | `jcloud.api.pause` | دالة |
| `باي_موجة_ثالثة_ابي_جديد` | `jcloud.api.new` | دالة |
| `باي_موجة_ثالثة_ابي_جلب` | `jcloud.api.get` | دالة |
| `باي_موجة_ثالثة_ابي_حدّث` | `jcloud.api.update` | دالة |
| `باي_موجة_ثالثة_ابي_ديبلوي` | `jcloud.api.deploy` | دالة |
| `باي_موجة_ثالثة_ابي_ريستارت` | `jcloud.api.restart` | دالة |
| `باي_موجة_ثالثة_ابي_ريسوم` | `jcloud.api.resume` | دالة |
| `باي_موجة_ثالثة_ابي_ريكريت` | `jcloud.api.recreate` | دالة |
| `باي_موجة_ثالثة_ابي_ستاتوس` | `jcloud.api.status` | دالة |
| `باي_موجة_ثالثة_ابي_سكال` | `jcloud.api.scale` | دالة |
| `باي_موجة_ثالثة_ابي_قائمة` | `jcloud.api.list` | دالة |
| `باي_موجة_ثالثة_ابي_لوجاوت` | `jcloud.api.logout` | دالة |
| `باي_موجة_ثالثة_ابي_لوجس` | `jcloud.api.logs` | دالة |
| `باي_موجة_ثالثة_ابي_لوجين` | `jcloud.api.login` | دالة |
| `باي_موجة_ثالثة_ابي_نورماليز` | `jcloud.api.normalize` | دالة |
| `باي_موجة_ثالثة_بارسيرس_أساس_ضبط_أساس_بارسير` | `jcloud.parsers.base.set_base_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_أساس_ضبط_جديد_بروجيكت_بارسير` | `jcloud.parsers.base.set_new_project_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_أساس_ضبط_سيمبل_بارسير` | `jcloud.parsers.base.set_simple_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_إنشاء_ضبط_إنشاء_ريساورك_بارسير` | `jcloud.parsers.create.set_create_resource_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_احذف_ضبط_احذف_ريساورك_بارسير` | `jcloud.parsers.remove.set_remove_resource_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_جلب_ضبط_جلب_ريساورك_بارسير` | `jcloud.parsers.get.set_get_resource_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_جلب_مين_بارسير` | `jcloud.parsers.get_main_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_حدّث_ضبط_حدّث_ريساورك_بارسير` | `jcloud.parsers.update.set_update_resource_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_ديبلوي_ضبط_ديبلوي_بارسير` | `jcloud.parsers.deploy.set_deploy_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_ديبلوي_ضبط_ديبلويمينت_ديبلوي_بارسير` | `jcloud.parsers.deploy.set_deployment_deploy_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_ديبلوي_ضبط_فلو_ديبلوي_بارسير` | `jcloud.parsers.deploy.set_flow_deploy_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_ستاتوس_ضبط_ديبلويمينت_ستاتوس_بارسير` | `jcloud.parsers.status.set_deployment_status_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_ستاتوس_ضبط_ستاتوس_بارسير` | `jcloud.parsers.status.set_status_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_ستاتوس_ضبط_فلو_ستاتوس_بارسير` | `jcloud.parsers.status.set_flow_status_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_قائمة_ضبط_قائمة_ريساورك_بارسير` | `jcloud.parsers.list.set_list_resource_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_باوس_بارسير` | `jcloud.parsers.custom_actions.set_pause_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_باوس_بارسير` | `jcloud.parsers.custom_actions.set_deployment_pause_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_ريستارت_بارسير` | `jcloud.parsers.custom_actions.set_deployment_restart_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_ريسوم_بارسير` | `jcloud.parsers.custom_actions.set_deployment_resume_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_ريكريت_بارسير` | `jcloud.parsers.custom_actions.set_deployment_recreate_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_سكال_بارسير` | `jcloud.parsers.custom_actions.set_deployment_scale_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ريستارت_بارسير` | `jcloud.parsers.custom_actions.set_restart_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ريسوم_بارسير` | `jcloud.parsers.custom_actions.set_resume_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ريكريت_بارسير` | `jcloud.parsers.custom_actions.set_recreate_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_سكال_بارسير` | `jcloud.parsers.custom_actions.set_scale_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_باوس_بارسير` | `jcloud.parsers.custom_actions.set_flow_pause_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_ريستارت_بارسير` | `jcloud.parsers.custom_actions.set_flow_restart_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_ريسوم_بارسير` | `jcloud.parsers.custom_actions.set_flow_resume_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_ريكريت_بارسير` | `jcloud.parsers.custom_actions.set_flow_recreate_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_سكال_بارسير` | `jcloud.parsers.custom_actions.set_flow_scale_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_لوجس_ضبط_لوجس_ريساورك_بارسير` | `jcloud.parsers.logs.set_logs_resource_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_نورماليز_ضبط_ديبلويمينت_نورماليز_بارسير` | `jcloud.parsers.normalize.set_deployment_normalize_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_نورماليز_ضبط_فلو_نورماليز_بارسير` | `jcloud.parsers.normalize.set_flow_normalize_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_نورماليز_ضبط_نورماليز_بارسير` | `jcloud.parsers.normalize.set_normalize_parser` | دالة |
| `باي_موجة_ثالثة_بارسيرس_هيلبير_كولوريد` | `jcloud.parsers.helper.colored` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت` | `jcloud.deployment.CloudDeployment` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_باوس` | `jcloud.deployment.CloudDeployment.pause` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_حدّث` | `jcloud.deployment.CloudDeployment.update` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_ريستارت` | `jcloud.deployment.CloudDeployment.restart` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_ريسوم` | `jcloud.deployment.CloudDeployment.resume` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_ريكريت` | `jcloud.deployment.CloudDeployment.recreate` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_سكال` | `jcloud.deployment.CloudDeployment.scale` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_فاليدات` | `jcloud.deployment.CloudDeployment.validate` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_قائمة_كل` | `jcloud.deployment.CloudDeployment.list_all` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_كوستوم_اكتيون` | `jcloud.deployment.CloudDeployment.custom_action` | دالة |
| `باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_لوجس` | `jcloud.deployment.CloudDeployment.logs` | دالة |
| `باي_موجة_ثالثة_فلو_جلب_ريساورك_ورل` | `jcloud.flow.get_resource_url` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو` | `jcloud.flow.CloudFlow` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_إنشاء_جوب` | `jcloud.flow.CloudFlow.create_job` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_إنشاء_سيكريت` | `jcloud.flow.CloudFlow.create_secret` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_احذف_ريساورك` | `jcloud.flow.CloudFlow.delete_resource` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_باوس` | `jcloud.flow.CloudFlow.pause` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_جلب_ريساورك` | `jcloud.flow.CloudFlow.get_resource` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_جوب_لوجس` | `jcloud.flow.CloudFlow.job_logs` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_حدّث` | `jcloud.flow.CloudFlow.update` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_حدّث_سيكريت` | `jcloud.flow.CloudFlow.update_secret` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_ريستارت` | `jcloud.flow.CloudFlow.restart` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_ريسوم` | `jcloud.flow.CloudFlow.resume` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_ريكريت` | `jcloud.flow.CloudFlow.recreate` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_سكال` | `jcloud.flow.CloudFlow.scale` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_فاليدات` | `jcloud.flow.CloudFlow.validate` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_قائمة_ريساورسيس` | `jcloud.flow.CloudFlow.list_resources` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_قائمة_كل` | `jcloud.flow.CloudFlow.list_all` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_كوستوم_اكتيون` | `jcloud.flow.CloudFlow.custom_action` | دالة |
| `باي_موجة_ثالثة_فلو_كلاود_فلو_لوجس` | `jcloud.flow.CloudFlow.logs` | دالة |
| `باي_موجة_ثالثة_كونستانتس_جلب_فاس_فروم_ريسبونس` | `jcloud.constants.get_phase_from_response` | دالة |
| `باي_موجة_ثالثة_كونستانتس_ريساورسيس` | `jcloud.constants.Resources` | دالة |
| `باي_موجة_ثالثة_كونستانتس_فاس` | `jcloud.constants.Phase` | دالة |
| `باي_موجة_ثالثة_كونستانتس_كوستوم_اكتيون` | `jcloud.constants.CustomAction` | دالة |
| `باي_موجة_ثالثة_كونستانتس_كونستانتس` | `jcloud.constants.CONSTANTS` | دالة |
| `باي_موجة_ثالثة_نورماليز_بوش_يكسيكوتورس_إلى_هوبل` | `jcloud.normalize.push_executors_to_hubble` | دالة |
| `باي_موجة_ثالثة_نورماليز_جلب_هوبل_وسيس` | `jcloud.normalize.get_hubble_uses` | دالة |
| `باي_موجة_ثالثة_نورماليز_جينيرات_مانيفيست` | `jcloud.normalize.generate_manifest` | دالة |
| `باي_موجة_ثالثة_نورماليز_حدّث_فلو_بيانات` | `jcloud.normalize.update_flow_data` | دالة |
| `باي_موجة_ثالثة_نورماليز_فلو_نورماليز` | `jcloud.normalize.flow_normalize` | دالة |
| `باي_موجة_ثالثة_نورماليز_هوبل_بوش` | `jcloud.normalize.hubble_push` | دالة |
| `باي_موجة_ثالثة_نورماليز_هوبل_يكسيستس` | `jcloud.normalize.hubble_exists` | دالة |
| `باي_موجة_ثالثة_نورماليز_يكسيكوتور_بيانات` | `jcloud.normalize.ExecutorData` | دالة |
| `باي_موجة_ثالثة_نورماليز_ينسبيكت_يكسيكوتورس` | `jcloud.normalize.inspect_executors` | دالة |
| `باي_موجة_ثالثة_هيلبير_J_كلاود_لابيلس_خطأ` | `jcloud.helper.JCloudLabelsError` | دالة |
| `باي_موجة_ثالثة_هيلبير_أضف_تابل_رو_فن` | `jcloud.helper.add_table_row_fn` | دالة |
| `باي_موجة_ثالثة_هيلبير_احذف_بريفيكس` | `jcloud.helper.remove_prefix` | دالة |
| `باي_موجة_ثالثة_هيلبير_برينت_سيرفير_ريسبونس` | `jcloud.helper.print_server_response` | دالة |
| `باي_موجة_ثالثة_هيلبير_تشيك_اند_ضبط_جكلاود_فيرسيونس` | `jcloud.helper.check_and_set_jcloud_versions` | دالة |
| `باي_موجة_ثالثة_هيلبير_جسونيفي` | `jcloud.helper.jsonify` | دالة |
| `باي_موجة_ثالثة_هيلبير_جكلاود_لوجس_فروم_ريسبونس` | `jcloud.helper.jcloud_logs_from_response` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_بار` | `jcloud.helper.get_pbar` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_جرافانا_فروم_ريسبونس` | `jcloud.helper.get_grafana_from_response` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_داشبورد_فروم_فلويد` | `jcloud.helper.get_dashboard_from_flowid` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_فاس_فروم_ريسبونس` | `jcloud.helper.get_phase_from_response` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_فيلينام_ينفس` | `jcloud.helper.get_filename_envs` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_قاموس_قائمة_مفتاح_مسار` | `jcloud.helper.get_dict_list_key_path` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_كف_فروم_ريسبونس` | `jcloud.helper.get_cph_from_response` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_لوجير` | `jcloud.helper.get_logger` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_نص_يندبوينتس_فروم_ريسبونس` | `jcloud.helper.get_str_endpoints_from_response` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_ور_ريوس_لوب` | `jcloud.helper.get_or_reuse_loop` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_يندبوينتس_فروم_ريسبونس` | `jcloud.helper.get_endpoints_from_response` | دالة |
| `باي_موجة_ثالثة_هيلبير_جلب_يوهتب_سيسيون` | `jcloud.helper.get_aiohttp_session` | دالة |
| `باي_موجة_ثالثة_هيلبير_حدّث_ديبلويمينت_يمل_اند_اكتب_إلى_ملف` | `jcloud.helper.update_deployment_yml_and_write_to_file` | دالة |
| `باي_موجة_ثالثة_هيلبير_حدّث_فلو_يمل_اند_اكتب_إلى_ملف` | `jcloud.helper.update_flow_yml_and_write_to_file` | دالة |
| `باي_موجة_ثالثة_هيلبير_حمّل_ديبلويمينت_بيانات` | `jcloud.helper.load_deployment_data` | دالة |
| `باي_موجة_ثالثة_هيلبير_حمّل_فلو_بيانات` | `jcloud.helper.load_flow_data` | دالة |
| `باي_موجة_ثالثة_هيلبير_حمّل_ينفس` | `jcloud.helper.load_envs` | دالة |
| `باي_موجة_ثالثة_هيلبير_سترينجيفي` | `jcloud.helper.stringify` | دالة |
| `باي_موجة_ثالثة_هيلبير_سترينجيفي_ديبلويمينت_لابيلس` | `jcloud.helper.stringify_deployment_labels` | دالة |
| `باي_موجة_ثالثة_هيلبير_سترينجيفي_فلو_لابيلس` | `jcloud.helper.stringify_flow_labels` | دالة |
| `باي_موجة_ثالثة_هيلبير_سينتير_اليجن` | `jcloud.helper.center_align` | دالة |
| `باي_موجة_ثالثة_هيلبير_فاليدات_يامل_يكسيستس` | `jcloud.helper.validate_yaml_exists` | دالة |
| `باي_موجة_ثالثة_هيلبير_كلينوب_دت` | `jcloud.helper.cleanup_dt` | دالة |
| `باي_موجة_ثالثة_هيلبير_كوستوم_هيغليغتير` | `jcloud.helper.CustomHighlighter` | دالة |
| `باي_موجة_ثالثة_هيلبير_نورماليزيد` | `jcloud.helper.normalized` | دالة |
| `باي_موجة_ثالثة_هيلبير_هل_فاليد_سيرفيرليس_وري` | `jcloud.helper.is_valid_serverless_uri` | دالة |
| `باي_موجة_ثالثة_هيلبير_هل_لاتيست_فيرسيون` | `jcloud.helper.is_latest_version` | دالة |
| `باي_موجة_ثالثة_هيلبير_يامل_نوت_فاوند` | `jcloud.helper.YamlNotFound` | دالة |
| `باي_موجة_ثالثة_هيلبير_يامليفي` | `jcloud.helper.yamlify` | دالة |
| `باي_موجة_ثالثة_هيلبير_يكسيت_خطأ` | `jcloud.helper.exit_error` | دالة |
| `باي_موجة_ثالثة_هيلبير_يكسيت_يف_فلو_ديفينيس_سيكريت` | `jcloud.helper.exit_if_flow_defines_secret` | دالة |
| `باي_موجة_ثالثة_ينف_هيلبير_بارس_ارج` | `jcloud.env_helper.parse_arg` | دالة |
| `باي_موجة_ثالثة_ينف_هيلبير_كونتيكست_فار_تيمبلات` | `jcloud.env_helper.ContextVarTemplate` | دالة |
| `باي_موجة_ثالثة_ينف_هيلبير_يكسباند_قاموس` | `jcloud.env_helper.expand_dict` | دالة |
| `باي_موجة_ثالثة_ينف_هيلبير_ينفيرونمينت_فاريابليس` | `jcloud.env_helper.EnvironmentVariables` | دالة |
| `باي_موجة_ثالثة_ابي_داشبورد_FLOW_URL_ماركدون` | `jcloud.api.DASHBOARD_FLOW_URL_MARKDOWN` | ثابت |
| `باي_موجة_ثالثة_ابي_داشبورد_ديبلويمينت_URL_ماركدون` | `jcloud.api.DASHBOARD_DEPLOYMENT_URL_MARKDOWN` | ثابت |
| `باي_موجة_ثالثة_ديبلويمينت_داشبورد_ديبلويمينت_URL_LINK` | `jcloud.deployment.DASHBOARD_DEPLOYMENT_URL_LINK` | ثابت |
| `باي_موجة_ثالثة_ديبلويمينت_داشبورد_ديبلويمينت_URL_ماركدون` | `jcloud.deployment.DASHBOARD_DEPLOYMENT_URL_MARKDOWN` | ثابت |
| `باي_موجة_ثالثة_ديبلويمينت_ديبلويمينتس_API` | `jcloud.deployment.DEPLOYMENTS_API` | ثابت |
| `باي_موجة_ثالثة_فلو_FLOWS_API` | `jcloud.flow.FLOWS_API` | ثابت |
| `باي_موجة_ثالثة_فلو_JOBS_API` | `jcloud.flow.JOBS_API` | ثابت |
| `باي_موجة_ثالثة_فلو_داشبورد_FLOW_URL_LINK` | `jcloud.flow.DASHBOARD_FLOW_URL_LINK` | ثابت |
| `باي_موجة_ثالثة_فلو_داشبورد_FLOW_URL_ماركدون` | `jcloud.flow.DASHBOARD_FLOW_URL_MARKDOWN` | ثابت |
| `باي_موجة_ثالثة_فلو_سيكريتس_API` | `jcloud.flow.SECRETS_API` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_FLOWS_API` | `jcloud.constants.FLOWS_API` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_JOBS_API` | `jcloud.constants.JOBS_API` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_جكلاود_API` | `jcloud.constants.JCLOUD_API` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_داشبورد_FLOW_URL_LINK` | `jcloud.constants.DASHBOARD_FLOW_URL_LINK` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_داشبورد_FLOW_URL_ماركدون` | `jcloud.constants.DASHBOARD_FLOW_URL_MARKDOWN` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_داشبورد_ديبلويمينت_URL_LINK` | `jcloud.constants.DASHBOARD_DEPLOYMENT_URL_LINK` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_داشبورد_ديبلويمينت_URL_ماركدون` | `jcloud.constants.DASHBOARD_DEPLOYMENT_URL_MARKDOWN` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_ديبلويمينتس_API` | `jcloud.constants.DEPLOYMENTS_API` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_سيكريتس_API` | `jcloud.constants.SECRETS_API` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_كونستانتس_افتراضي_ENV_فيلينام` | `jcloud.constants.CONSTANTS.DEFAULT_ENV_FILENAME` | ثابت |
| `باي_موجة_ثالثة_كونستانتس_كونستانتس_افتراضي_FLOW_فيلينام` | `jcloud.constants.CONSTANTS.DEFAULT_FLOW_FILENAME` | ثابت |
| `باي_موجة_ثالثة_نورماليز_GPU_دوكيرفيل` | `jcloud.normalize.GPU_DOCKERFILE` | ثابت |
