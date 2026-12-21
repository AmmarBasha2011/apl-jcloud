"""مولّد تلقائياً — مكتبة jcloud لـ APL.

مكتبة jcloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jcloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JCLOUD_FUNCS = {
    "باي_موجة_ثالثة_ابي_إنشاء": "jcloud.api.create",
    "باي_موجة_ثالثة_ابي_احذف": "jcloud.api.remove",
    "باي_موجة_ثالثة_ابي_اسينسيفي": "jcloud.api.asyncify",
    "باي_موجة_ثالثة_ابي_باوس": "jcloud.api.pause",
    "باي_موجة_ثالثة_ابي_جديد": "jcloud.api.new",
    "باي_موجة_ثالثة_ابي_جلب": "jcloud.api.get",
    "باي_موجة_ثالثة_ابي_حدّث": "jcloud.api.update",
    "باي_موجة_ثالثة_ابي_ديبلوي": "jcloud.api.deploy",
    "باي_موجة_ثالثة_ابي_ريستارت": "jcloud.api.restart",
    "باي_موجة_ثالثة_ابي_ريسوم": "jcloud.api.resume",
    "باي_موجة_ثالثة_ابي_ريكريت": "jcloud.api.recreate",
    "باي_موجة_ثالثة_ابي_ستاتوس": "jcloud.api.status",
    "باي_موجة_ثالثة_ابي_سكال": "jcloud.api.scale",
    "باي_موجة_ثالثة_ابي_قائمة": "jcloud.api.list",
    "باي_موجة_ثالثة_ابي_لوجاوت": "jcloud.api.logout",
    "باي_موجة_ثالثة_ابي_لوجس": "jcloud.api.logs",
    "باي_موجة_ثالثة_ابي_لوجين": "jcloud.api.login",
    "باي_موجة_ثالثة_ابي_نورماليز": "jcloud.api.normalize",
    "باي_موجة_ثالثة_بارسيرس_أساس_ضبط_أساس_بارسير": "jcloud.parsers.base.set_base_parser",
    "باي_موجة_ثالثة_بارسيرس_أساس_ضبط_جديد_بروجيكت_بارسير": "jcloud.parsers.base.set_new_project_parser",
    "باي_موجة_ثالثة_بارسيرس_أساس_ضبط_سيمبل_بارسير": "jcloud.parsers.base.set_simple_parser",
    "باي_موجة_ثالثة_بارسيرس_إنشاء_ضبط_إنشاء_ريساورك_بارسير": "jcloud.parsers.create.set_create_resource_parser",
    "باي_موجة_ثالثة_بارسيرس_احذف_ضبط_احذف_ريساورك_بارسير": "jcloud.parsers.remove.set_remove_resource_parser",
    "باي_موجة_ثالثة_بارسيرس_جلب_ضبط_جلب_ريساورك_بارسير": "jcloud.parsers.get.set_get_resource_parser",
    "باي_موجة_ثالثة_بارسيرس_جلب_مين_بارسير": "jcloud.parsers.get_main_parser",
    "باي_موجة_ثالثة_بارسيرس_حدّث_ضبط_حدّث_ريساورك_بارسير": "jcloud.parsers.update.set_update_resource_parser",
    "باي_موجة_ثالثة_بارسيرس_ديبلوي_ضبط_ديبلوي_بارسير": "jcloud.parsers.deploy.set_deploy_parser",
    "باي_موجة_ثالثة_بارسيرس_ديبلوي_ضبط_ديبلويمينت_ديبلوي_بارسير": "jcloud.parsers.deploy.set_deployment_deploy_parser",
    "باي_موجة_ثالثة_بارسيرس_ديبلوي_ضبط_فلو_ديبلوي_بارسير": "jcloud.parsers.deploy.set_flow_deploy_parser",
    "باي_موجة_ثالثة_بارسيرس_ستاتوس_ضبط_ديبلويمينت_ستاتوس_بارسير": "jcloud.parsers.status.set_deployment_status_parser",
    "باي_موجة_ثالثة_بارسيرس_ستاتوس_ضبط_ستاتوس_بارسير": "jcloud.parsers.status.set_status_parser",
    "باي_موجة_ثالثة_بارسيرس_ستاتوس_ضبط_فلو_ستاتوس_بارسير": "jcloud.parsers.status.set_flow_status_parser",
    "باي_موجة_ثالثة_بارسيرس_قائمة_ضبط_قائمة_ريساورك_بارسير": "jcloud.parsers.list.set_list_resource_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_باوس_بارسير": "jcloud.parsers.custom_actions.set_pause_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_باوس_بارسير": "jcloud.parsers.custom_actions.set_deployment_pause_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_ريستارت_بارسير": "jcloud.parsers.custom_actions.set_deployment_restart_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_ريسوم_بارسير": "jcloud.parsers.custom_actions.set_deployment_resume_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_ريكريت_بارسير": "jcloud.parsers.custom_actions.set_deployment_recreate_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ديبلويمينت_سكال_بارسير": "jcloud.parsers.custom_actions.set_deployment_scale_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ريستارت_بارسير": "jcloud.parsers.custom_actions.set_restart_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ريسوم_بارسير": "jcloud.parsers.custom_actions.set_resume_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_ريكريت_بارسير": "jcloud.parsers.custom_actions.set_recreate_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_سكال_بارسير": "jcloud.parsers.custom_actions.set_scale_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_باوس_بارسير": "jcloud.parsers.custom_actions.set_flow_pause_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_ريستارت_بارسير": "jcloud.parsers.custom_actions.set_flow_restart_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_ريسوم_بارسير": "jcloud.parsers.custom_actions.set_flow_resume_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_ريكريت_بارسير": "jcloud.parsers.custom_actions.set_flow_recreate_parser",
    "باي_موجة_ثالثة_بارسيرس_كوستوم_اكتيونس_ضبط_فلو_سكال_بارسير": "jcloud.parsers.custom_actions.set_flow_scale_parser",
    "باي_موجة_ثالثة_بارسيرس_لوجس_ضبط_لوجس_ريساورك_بارسير": "jcloud.parsers.logs.set_logs_resource_parser",
    "باي_موجة_ثالثة_بارسيرس_نورماليز_ضبط_ديبلويمينت_نورماليز_بارسير": "jcloud.parsers.normalize.set_deployment_normalize_parser",
    "باي_موجة_ثالثة_بارسيرس_نورماليز_ضبط_فلو_نورماليز_بارسير": "jcloud.parsers.normalize.set_flow_normalize_parser",
    "باي_موجة_ثالثة_بارسيرس_نورماليز_ضبط_نورماليز_بارسير": "jcloud.parsers.normalize.set_normalize_parser",
    "باي_موجة_ثالثة_بارسيرس_هيلبير_كولوريد": "jcloud.parsers.helper.colored",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت": "jcloud.deployment.CloudDeployment",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_باوس": "jcloud.deployment.CloudDeployment.pause",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_حدّث": "jcloud.deployment.CloudDeployment.update",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_ريستارت": "jcloud.deployment.CloudDeployment.restart",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_ريسوم": "jcloud.deployment.CloudDeployment.resume",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_ريكريت": "jcloud.deployment.CloudDeployment.recreate",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_سكال": "jcloud.deployment.CloudDeployment.scale",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_فاليدات": "jcloud.deployment.CloudDeployment.validate",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_قائمة_كل": "jcloud.deployment.CloudDeployment.list_all",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_كوستوم_اكتيون": "jcloud.deployment.CloudDeployment.custom_action",
    "باي_موجة_ثالثة_ديبلويمينت_كلاود_ديبلويمينت_لوجس": "jcloud.deployment.CloudDeployment.logs",
    "باي_موجة_ثالثة_فلو_جلب_ريساورك_ورل": "jcloud.flow.get_resource_url",
    "باي_موجة_ثالثة_فلو_كلاود_فلو": "jcloud.flow.CloudFlow",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_إنشاء_جوب": "jcloud.flow.CloudFlow.create_job",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_إنشاء_سيكريت": "jcloud.flow.CloudFlow.create_secret",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_احذف_ريساورك": "jcloud.flow.CloudFlow.delete_resource",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_باوس": "jcloud.flow.CloudFlow.pause",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_جلب_ريساورك": "jcloud.flow.CloudFlow.get_resource",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_جوب_لوجس": "jcloud.flow.CloudFlow.job_logs",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_حدّث": "jcloud.flow.CloudFlow.update",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_حدّث_سيكريت": "jcloud.flow.CloudFlow.update_secret",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_ريستارت": "jcloud.flow.CloudFlow.restart",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_ريسوم": "jcloud.flow.CloudFlow.resume",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_ريكريت": "jcloud.flow.CloudFlow.recreate",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_سكال": "jcloud.flow.CloudFlow.scale",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_فاليدات": "jcloud.flow.CloudFlow.validate",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_قائمة_ريساورسيس": "jcloud.flow.CloudFlow.list_resources",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_قائمة_كل": "jcloud.flow.CloudFlow.list_all",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_كوستوم_اكتيون": "jcloud.flow.CloudFlow.custom_action",
    "باي_موجة_ثالثة_فلو_كلاود_فلو_لوجس": "jcloud.flow.CloudFlow.logs",
    "باي_موجة_ثالثة_كونستانتس_جلب_فاس_فروم_ريسبونس": "jcloud.constants.get_phase_from_response",
    "باي_موجة_ثالثة_كونستانتس_ريساورسيس": "jcloud.constants.Resources",
    "باي_موجة_ثالثة_كونستانتس_فاس": "jcloud.constants.Phase",
    "باي_موجة_ثالثة_كونستانتس_كوستوم_اكتيون": "jcloud.constants.CustomAction",
    "باي_موجة_ثالثة_كونستانتس_كونستانتس": "jcloud.constants.CONSTANTS",
    "باي_موجة_ثالثة_نورماليز_بوش_يكسيكوتورس_إلى_هوبل": "jcloud.normalize.push_executors_to_hubble",
    "باي_موجة_ثالثة_نورماليز_جلب_هوبل_وسيس": "jcloud.normalize.get_hubble_uses",
    "باي_موجة_ثالثة_نورماليز_جينيرات_مانيفيست": "jcloud.normalize.generate_manifest",
    "باي_موجة_ثالثة_نورماليز_حدّث_فلو_بيانات": "jcloud.normalize.update_flow_data",
    "باي_موجة_ثالثة_نورماليز_فلو_نورماليز": "jcloud.normalize.flow_normalize",
    "باي_موجة_ثالثة_نورماليز_هوبل_بوش": "jcloud.normalize.hubble_push",
    "باي_موجة_ثالثة_نورماليز_هوبل_يكسيستس": "jcloud.normalize.hubble_exists",
    "باي_موجة_ثالثة_نورماليز_يكسيكوتور_بيانات": "jcloud.normalize.ExecutorData",
    "باي_موجة_ثالثة_نورماليز_ينسبيكت_يكسيكوتورس": "jcloud.normalize.inspect_executors",
    "باي_موجة_ثالثة_هيلبير_J_كلاود_لابيلس_خطأ": "jcloud.helper.JCloudLabelsError",
    "باي_موجة_ثالثة_هيلبير_أضف_تابل_رو_فن": "jcloud.helper.add_table_row_fn",
    "باي_موجة_ثالثة_هيلبير_احذف_بريفيكس": "jcloud.helper.remove_prefix",
    "باي_موجة_ثالثة_هيلبير_برينت_سيرفير_ريسبونس": "jcloud.helper.print_server_response",
    "باي_موجة_ثالثة_هيلبير_تشيك_اند_ضبط_جكلاود_فيرسيونس": "jcloud.helper.check_and_set_jcloud_versions",
    "باي_موجة_ثالثة_هيلبير_جسونيفي": "jcloud.helper.jsonify",
    "باي_موجة_ثالثة_هيلبير_جكلاود_لوجس_فروم_ريسبونس": "jcloud.helper.jcloud_logs_from_response",
    "باي_موجة_ثالثة_هيلبير_جلب_بار": "jcloud.helper.get_pbar",
    "باي_موجة_ثالثة_هيلبير_جلب_جرافانا_فروم_ريسبونس": "jcloud.helper.get_grafana_from_response",
    "باي_موجة_ثالثة_هيلبير_جلب_داشبورد_فروم_فلويد": "jcloud.helper.get_dashboard_from_flowid",
    "باي_موجة_ثالثة_هيلبير_جلب_فاس_فروم_ريسبونس": "jcloud.helper.get_phase_from_response",
    "باي_موجة_ثالثة_هيلبير_جلب_فيلينام_ينفس": "jcloud.helper.get_filename_envs",
    "باي_موجة_ثالثة_هيلبير_جلب_قاموس_قائمة_مفتاح_مسار": "jcloud.helper.get_dict_list_key_path",
    "باي_موجة_ثالثة_هيلبير_جلب_كف_فروم_ريسبونس": "jcloud.helper.get_cph_from_response",
    "باي_موجة_ثالثة_هيلبير_جلب_لوجير": "jcloud.helper.get_logger",
    "باي_موجة_ثالثة_هيلبير_جلب_نص_يندبوينتس_فروم_ريسبونس": "jcloud.helper.get_str_endpoints_from_response",
    "باي_موجة_ثالثة_هيلبير_جلب_ور_ريوس_لوب": "jcloud.helper.get_or_reuse_loop",
    "باي_موجة_ثالثة_هيلبير_جلب_يندبوينتس_فروم_ريسبونس": "jcloud.helper.get_endpoints_from_response",
    "باي_موجة_ثالثة_هيلبير_جلب_يوهتب_سيسيون": "jcloud.helper.get_aiohttp_session",
    "باي_موجة_ثالثة_هيلبير_حدّث_ديبلويمينت_يمل_اند_اكتب_إلى_ملف": "jcloud.helper.update_deployment_yml_and_write_to_file",
    "باي_موجة_ثالثة_هيلبير_حدّث_فلو_يمل_اند_اكتب_إلى_ملف": "jcloud.helper.update_flow_yml_and_write_to_file",
    "باي_موجة_ثالثة_هيلبير_حمّل_ديبلويمينت_بيانات": "jcloud.helper.load_deployment_data",
    "باي_موجة_ثالثة_هيلبير_حمّل_فلو_بيانات": "jcloud.helper.load_flow_data",
    "باي_موجة_ثالثة_هيلبير_حمّل_ينفس": "jcloud.helper.load_envs",
    "باي_موجة_ثالثة_هيلبير_سترينجيفي": "jcloud.helper.stringify",
    "باي_موجة_ثالثة_هيلبير_سترينجيفي_ديبلويمينت_لابيلس": "jcloud.helper.stringify_deployment_labels",
    "باي_موجة_ثالثة_هيلبير_سترينجيفي_فلو_لابيلس": "jcloud.helper.stringify_flow_labels",
    "باي_موجة_ثالثة_هيلبير_سينتير_اليجن": "jcloud.helper.center_align",
    "باي_موجة_ثالثة_هيلبير_فاليدات_يامل_يكسيستس": "jcloud.helper.validate_yaml_exists",
    "باي_موجة_ثالثة_هيلبير_كلينوب_دت": "jcloud.helper.cleanup_dt",
    "باي_موجة_ثالثة_هيلبير_كوستوم_هيغليغتير": "jcloud.helper.CustomHighlighter",
    "باي_موجة_ثالثة_هيلبير_نورماليزيد": "jcloud.helper.normalized",
    "باي_موجة_ثالثة_هيلبير_هل_فاليد_سيرفيرليس_وري": "jcloud.helper.is_valid_serverless_uri",
    "باي_موجة_ثالثة_هيلبير_هل_لاتيست_فيرسيون": "jcloud.helper.is_latest_version",
    "باي_موجة_ثالثة_هيلبير_يامل_نوت_فاوند": "jcloud.helper.YamlNotFound",
    "باي_موجة_ثالثة_هيلبير_يامليفي": "jcloud.helper.yamlify",
    "باي_موجة_ثالثة_هيلبير_يكسيت_خطأ": "jcloud.helper.exit_error",
    "باي_موجة_ثالثة_هيلبير_يكسيت_يف_فلو_ديفينيس_سيكريت": "jcloud.helper.exit_if_flow_defines_secret",
    "باي_موجة_ثالثة_ينف_هيلبير_بارس_ارج": "jcloud.env_helper.parse_arg",
    "باي_موجة_ثالثة_ينف_هيلبير_كونتيكست_فار_تيمبلات": "jcloud.env_helper.ContextVarTemplate",
    "باي_موجة_ثالثة_ينف_هيلبير_يكسباند_قاموس": "jcloud.env_helper.expand_dict",
    "باي_موجة_ثالثة_ينف_هيلبير_ينفيرونمينت_فاريابليس": "jcloud.env_helper.EnvironmentVariables",
}

JCLOUD_CONSTS = {
    "باي_موجة_ثالثة_ابي_داشبورد_FLOW_URL_ماركدون": "jcloud.api.DASHBOARD_FLOW_URL_MARKDOWN",
    "باي_موجة_ثالثة_ابي_داشبورد_ديبلويمينت_URL_ماركدون": "jcloud.api.DASHBOARD_DEPLOYMENT_URL_MARKDOWN",
    "باي_موجة_ثالثة_ديبلويمينت_داشبورد_ديبلويمينت_URL_LINK": "jcloud.deployment.DASHBOARD_DEPLOYMENT_URL_LINK",
    "باي_موجة_ثالثة_ديبلويمينت_داشبورد_ديبلويمينت_URL_ماركدون": "jcloud.deployment.DASHBOARD_DEPLOYMENT_URL_MARKDOWN",
    "باي_موجة_ثالثة_ديبلويمينت_ديبلويمينتس_API": "jcloud.deployment.DEPLOYMENTS_API",
    "باي_موجة_ثالثة_فلو_FLOWS_API": "jcloud.flow.FLOWS_API",
    "باي_موجة_ثالثة_فلو_JOBS_API": "jcloud.flow.JOBS_API",
    "باي_موجة_ثالثة_فلو_داشبورد_FLOW_URL_LINK": "jcloud.flow.DASHBOARD_FLOW_URL_LINK",
    "باي_موجة_ثالثة_فلو_داشبورد_FLOW_URL_ماركدون": "jcloud.flow.DASHBOARD_FLOW_URL_MARKDOWN",
    "باي_موجة_ثالثة_فلو_سيكريتس_API": "jcloud.flow.SECRETS_API",
    "باي_موجة_ثالثة_كونستانتس_FLOWS_API": "jcloud.constants.FLOWS_API",
    "باي_موجة_ثالثة_كونستانتس_JOBS_API": "jcloud.constants.JOBS_API",
    "باي_موجة_ثالثة_كونستانتس_جكلاود_API": "jcloud.constants.JCLOUD_API",
    "باي_موجة_ثالثة_كونستانتس_داشبورد_FLOW_URL_LINK": "jcloud.constants.DASHBOARD_FLOW_URL_LINK",
    "باي_موجة_ثالثة_كونستانتس_داشبورد_FLOW_URL_ماركدون": "jcloud.constants.DASHBOARD_FLOW_URL_MARKDOWN",
    "باي_موجة_ثالثة_كونستانتس_داشبورد_ديبلويمينت_URL_LINK": "jcloud.constants.DASHBOARD_DEPLOYMENT_URL_LINK",
    "باي_موجة_ثالثة_كونستانتس_داشبورد_ديبلويمينت_URL_ماركدون": "jcloud.constants.DASHBOARD_DEPLOYMENT_URL_MARKDOWN",
    "باي_موجة_ثالثة_كونستانتس_ديبلويمينتس_API": "jcloud.constants.DEPLOYMENTS_API",
    "باي_موجة_ثالثة_كونستانتس_سيكريتس_API": "jcloud.constants.SECRETS_API",
    "باي_موجة_ثالثة_كونستانتس_كونستانتس_افتراضي_ENV_فيلينام": "jcloud.constants.CONSTANTS.DEFAULT_ENV_FILENAME",
    "باي_موجة_ثالثة_كونستانتس_كونستانتس_افتراضي_FLOW_فيلينام": "jcloud.constants.CONSTANTS.DEFAULT_FLOW_FILENAME",
    "باي_موجة_ثالثة_نورماليز_GPU_دوكيرفيل": "jcloud.normalize.GPU_DOCKERFILE",
}

IMPORT_MODULES = ['jcloud', 'jcloud.api', 'jcloud.constants', 'jcloud.deployment', 'jcloud.env_helper', 'jcloud.flow', 'jcloud.helper', 'jcloud.normalize', 'jcloud.parsers', 'jcloud.parsers.base', 'jcloud.parsers.create', 'jcloud.parsers.custom_actions', 'jcloud.parsers.deploy', 'jcloud.parsers.get', 'jcloud.parsers.helper', 'jcloud.parsers.list', 'jcloud.parsers.logs', 'jcloud.parsers.normalize', 'jcloud.parsers.remove', 'jcloud.parsers.status', 'jcloud.parsers.update']
IMPORT_CHECK = r"(?<![\w.])(?:jcloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JCLOUD_HELP = [
    "# jcloud - مكتبة jcloud للغة APL",
]

_JCLOUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jcloud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JCLOUD_CONSTS:
        return JCLOUD_CONSTS[word]
    if word in JCLOUD_FUNCS:
        return JCLOUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JCLOUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JCLOUD_TOKEN.sub(_jcloud_replace, text)
