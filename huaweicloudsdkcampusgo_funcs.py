"""مولّد تلقائياً — مكتبة huaweicloudsdkcampusgo لـ APL.

مكتبة huaweicloudsdkcampusgo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية huaweicloudsdkcampusgo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HUAWEICLOUDSDKCAMPUSGO_FUNCS = {
    "هواويكلاودسدكامبوسجو_ف_2_ريجيون_كامبوسجو_ريجيون_كامبوس_جو_ريجيون": "huaweicloudsdkcampusgo.v2.region.campusgo_region.CampusGoRegion",
    "هواويكلاودسدكامبوسجو_ف_2_ريجيون_كامبوسجو_ريجيون_كامبوس_جو_ريجيون_قيمة_من": "huaweicloudsdkcampusgo.v2.region.campusgo_region.CampusGoRegion.value_of",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_إنشاء_تاسكس_اسينك": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.create_tasks_async",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_إنشاء_تاسكس_اسينك_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.create_tasks_async_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_احذف_تاسك_اسينك": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.delete_task_async",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_احذف_تاسك_اسينك_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.delete_task_async_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_استدعاء_ابي": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.call_api",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_جديد_بويلدير": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.new_builder",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_شو_تاسك_اسينك": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.show_task_async",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_شو_تاسك_اسينك_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.show_task_async_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_قائمة_تاسكس_ديتيلس_اسينك": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.list_tasks_details_async",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_اسينك_كلينت_كامبوس_جو_اسينك_كلينت_قائمة_تاسكس_ديتيلس_اسينك_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_async_client.CampusGoAsyncClient.list_tasks_details_async_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_إنشاء_تاسكس": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.create_tasks",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_إنشاء_تاسكس_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.create_tasks_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_احذف_تاسك": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.delete_task",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_احذف_تاسك_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.delete_task_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_استدعاء_ابي": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.call_api",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_جديد_بويلدير": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.new_builder",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_شو_تاسك": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.show_task",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_شو_تاسك_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.show_task_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_قائمة_تاسكس_ديتيلس": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.list_tasks_details",
    "هواويكلاودسدكامبوسجو_ف_2_كامبوسجو_كلينت_كامبوس_جو_كلينت_قائمة_تاسكس_ديتيلس_ينفوكير": "huaweicloudsdkcampusgo.v2.campusgo_client.CampusGoClient.list_tasks_details_invoker",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريسبونس_إنشاء_تاسكس_ريسبونس": "huaweicloudsdkcampusgo.v2.model.create_tasks_response.CreateTasksResponse",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريسبونس_إنشاء_تاسكس_ريسبونس_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.create_tasks_response.CreateTasksResponse.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريسبونس_إنشاء_تاسكس_ريسبونس_إلى_نص": "huaweicloudsdkcampusgo.v2.model.create_tasks_response.CreateTasksResponse.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريكويست_إنشاء_تاسكس_ريكويست": "huaweicloudsdkcampusgo.v2.model.create_tasks_request.CreateTasksRequest",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريكويست_إنشاء_تاسكس_ريكويست_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.create_tasks_request.CreateTasksRequest.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريكويست_إنشاء_تاسكس_ريكويست_إلى_نص": "huaweicloudsdkcampusgo.v2.model.create_tasks_request.CreateTasksRequest.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريكويست_بودي_إنشاء_تاسكس_ريكويست_بودي": "huaweicloudsdkcampusgo.v2.model.create_tasks_request_body.CreateTasksRequestBody",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريكويست_بودي_إنشاء_تاسكس_ريكويست_بودي_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.create_tasks_request_body.CreateTasksRequestBody.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_تاسكس_ريكويست_بودي_إنشاء_تاسكس_ريكويست_بودي_إلى_نص": "huaweicloudsdkcampusgo.v2.model.create_tasks_request_body.CreateTasksRequestBody.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_ريسبونس_بودي_إنشاء_ريسبونس_بودي": "huaweicloudsdkcampusgo.v2.model.create_response_body.CreateResponseBody",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_ريسبونس_بودي_إنشاء_ريسبونس_بودي_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.create_response_body.CreateResponseBody.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_إنشاء_ريسبونس_بودي_إنشاء_ريسبونس_بودي_إلى_نص": "huaweicloudsdkcampusgo.v2.model.create_response_body.CreateResponseBody.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_احذف_تاسك_ريسبونس_احذف_تاسك_ريسبونس": "huaweicloudsdkcampusgo.v2.model.delete_task_response.DeleteTaskResponse",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_احذف_تاسك_ريسبونس_احذف_تاسك_ريسبونس_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.delete_task_response.DeleteTaskResponse.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_احذف_تاسك_ريسبونس_احذف_تاسك_ريسبونس_إلى_نص": "huaweicloudsdkcampusgo.v2.model.delete_task_response.DeleteTaskResponse.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_احذف_تاسك_ريكويست_احذف_تاسك_ريكويست": "huaweicloudsdkcampusgo.v2.model.delete_task_request.DeleteTaskRequest",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_احذف_تاسك_ريكويست_احذف_تاسك_ريكويست_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.delete_task_request.DeleteTaskRequest.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_احذف_تاسك_ريكويست_احذف_تاسك_ريكويست_إلى_نص": "huaweicloudsdkcampusgo.v2.model.delete_task_request.DeleteTaskRequest.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_تاسك_اوتبوت": "huaweicloudsdkcampusgo.v2.model.task_output.TaskOutput",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_تاسك_اوتبوت_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_output.TaskOutput.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_تاسك_اوتبوت_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_output.TaskOutput.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_ديس_تاسك_اوتبوت_ديس": "huaweicloudsdkcampusgo.v2.model.task_output_dis.TaskOutputDis",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_ديس_تاسك_اوتبوت_ديس_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_output_dis.TaskOutputDis.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_ديس_تاسك_اوتبوت_ديس_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_output_dis.TaskOutputDis.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_فور_ديسبلي_تاسك_اوتبوت_فور_ديسبلي": "huaweicloudsdkcampusgo.v2.model.task_output_for_display.TaskOutputForDisplay",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_فور_ديسبلي_تاسك_اوتبوت_فور_ديسبلي_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_output_for_display.TaskOutputForDisplay.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_فور_ديسبلي_تاسك_اوتبوت_فور_ديسبلي_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_output_for_display.TaskOutputForDisplay.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_لوكالباث_تاسك_اوتبوت_لوكالباث": "huaweicloudsdkcampusgo.v2.model.task_output_localpath.TaskOutputLocalpath",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_لوكالباث_تاسك_اوتبوت_لوكالباث_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_output_localpath.TaskOutputLocalpath.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_لوكالباث_تاسك_اوتبوت_لوكالباث_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_output_localpath.TaskOutputLocalpath.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_وبس_تاسك_اوتبوت_وبس": "huaweicloudsdkcampusgo.v2.model.task_output_obs.TaskOutputObs",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_وبس_تاسك_اوتبوت_وبس_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_output_obs.TaskOutputObs.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_وبس_تاسك_اوتبوت_وبس_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_output_obs.TaskOutputObs.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_ويبهوك_تاسك_اوتبوت_ويبهوك": "huaweicloudsdkcampusgo.v2.model.task_output_webhook.TaskOutputWebhook",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_ويبهوك_تاسك_اوتبوت_ويبهوك_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_output_webhook.TaskOutputWebhook.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_اوتبوت_ويبهوك_تاسك_اوتبوت_ويبهوك_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_output_webhook.TaskOutputWebhook.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_تاسك_ديتيلس": "huaweicloudsdkcampusgo.v2.model.task_details.TaskDetails",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_تاسك_ديتيلس_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_details.TaskDetails.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_تاسك_ديتيلس_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_details.TaskDetails.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_خطأ_تاسك_ديتيلس_خطأ": "huaweicloudsdkcampusgo.v2.model.task_details_error.TaskDetailsError",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_خطأ_تاسك_ديتيلس_خطأ_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_details_error.TaskDetailsError.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_خطأ_تاسك_ديتيلس_خطأ_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_details_error.TaskDetailsError.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_سيرفيك_تيتل_تاسك_ديتيلس_سيرفيك_تيتل": "huaweicloudsdkcampusgo.v2.model.task_details_service_title.TaskDetailsServiceTitle",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_سيرفيك_تيتل_تاسك_ديتيلس_سيرفيك_تيتل_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_details_service_title.TaskDetailsServiceTitle.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ديتيلس_سيرفيك_تيتل_تاسك_ديتيلس_سيرفيك_تيتل_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_details_service_title.TaskDetailsServiceTitle.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_سيرفيك_إعداد_تاسك_سيرفيك_إعداد": "huaweicloudsdkcampusgo.v2.model.task_service_config.TaskServiceConfig",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_سيرفيك_إعداد_تاسك_سيرفيك_إعداد_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_service_config.TaskServiceConfig.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_سيرفيك_إعداد_تاسك_سيرفيك_إعداد_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_service_config.TaskServiceConfig.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_بيانات_تاسك_ينبوت_بيانات": "huaweicloudsdkcampusgo.v2.model.task_input_data.TaskInputData",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_بيانات_تاسك_ينبوت_بيانات_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_input_data.TaskInputData.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_بيانات_تاسك_ينبوت_بيانات_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_input_data.TaskInputData.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_تاسك_ينبوت": "huaweicloudsdkcampusgo.v2.model.task_input.TaskInput",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_تاسك_ينبوت_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_input.TaskInput.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_تاسك_ينبوت_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_input.TaskInput.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_فكن_تاسك_ينبوت_فكن": "huaweicloudsdkcampusgo.v2.model.task_input_vcn.TaskInputVcn",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_فكن_تاسك_ينبوت_فكن_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.task_input_vcn.TaskInputVcn.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_تاسك_ينبوت_فكن_تاسك_ينبوت_فكن_إلى_نص": "huaweicloudsdkcampusgo.v2.model.task_input_vcn.TaskInputVcn.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_شو_تاسك_ريسبونس_شو_تاسك_ريسبونس": "huaweicloudsdkcampusgo.v2.model.show_task_response.ShowTaskResponse",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_شو_تاسك_ريسبونس_شو_تاسك_ريسبونس_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.show_task_response.ShowTaskResponse.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_شو_تاسك_ريسبونس_شو_تاسك_ريسبونس_إلى_نص": "huaweicloudsdkcampusgo.v2.model.show_task_response.ShowTaskResponse.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_شو_تاسك_ريكويست_شو_تاسك_ريكويست": "huaweicloudsdkcampusgo.v2.model.show_task_request.ShowTaskRequest",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_شو_تاسك_ريكويست_شو_تاسك_ريكويست_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.show_task_request.ShowTaskRequest.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_شو_تاسك_ريكويست_شو_تاسك_ريكويست_إلى_نص": "huaweicloudsdkcampusgo.v2.model.show_task_request.ShowTaskRequest.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_قائمة_تاسكس_ديتيلس_ريسبونس_قائمة_تاسكس_ديتيلس_ريسبونس": "huaweicloudsdkcampusgo.v2.model.list_tasks_details_response.ListTasksDetailsResponse",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_قائمة_تاسكس_ديتيلس_ريسبونس_قائمة_تاسكس_ديتيلس_ريسبونس_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.list_tasks_details_response.ListTasksDetailsResponse.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_قائمة_تاسكس_ديتيلس_ريسبونس_قائمة_تاسكس_ديتيلس_ريسبونس_إلى_نص": "huaweicloudsdkcampusgo.v2.model.list_tasks_details_response.ListTasksDetailsResponse.to_str",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_قائمة_تاسكس_ديتيلس_ريكويست_قائمة_تاسكس_ديتيلس_ريكويست": "huaweicloudsdkcampusgo.v2.model.list_tasks_details_request.ListTasksDetailsRequest",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_قائمة_تاسكس_ديتيلس_ريكويست_قائمة_تاسكس_ديتيلس_ريكويست_إلى_قاموس": "huaweicloudsdkcampusgo.v2.model.list_tasks_details_request.ListTasksDetailsRequest.to_dict",
    "هواويكلاودسدكامبوسجو_ف_2_موديل_قائمة_تاسكس_ديتيلس_ريكويست_قائمة_تاسكس_ديتيلس_ريكويست_إلى_نص": "huaweicloudsdkcampusgo.v2.model.list_tasks_details_request.ListTasksDetailsRequest.to_str",
}

HUAWEICLOUDSDKCAMPUSGO_CONSTS = {
}

IMPORT_MODULES = ['huaweicloudsdkcampusgo', 'huaweicloudsdkcampusgo.v2.campusgo_async_client', 'huaweicloudsdkcampusgo.v2.campusgo_client', 'huaweicloudsdkcampusgo.v2.model.create_response_body', 'huaweicloudsdkcampusgo.v2.model.create_tasks_request', 'huaweicloudsdkcampusgo.v2.model.create_tasks_request_body', 'huaweicloudsdkcampusgo.v2.model.create_tasks_response', 'huaweicloudsdkcampusgo.v2.model.delete_task_request', 'huaweicloudsdkcampusgo.v2.model.delete_task_response', 'huaweicloudsdkcampusgo.v2.model.list_tasks_details_request', 'huaweicloudsdkcampusgo.v2.model.list_tasks_details_response', 'huaweicloudsdkcampusgo.v2.model.show_task_request', 'huaweicloudsdkcampusgo.v2.model.show_task_response', 'huaweicloudsdkcampusgo.v2.model.task_details', 'huaweicloudsdkcampusgo.v2.model.task_details_error', 'huaweicloudsdkcampusgo.v2.model.task_details_service_title', 'huaweicloudsdkcampusgo.v2.model.task_input', 'huaweicloudsdkcampusgo.v2.model.task_input_data', 'huaweicloudsdkcampusgo.v2.model.task_input_vcn', 'huaweicloudsdkcampusgo.v2.model.task_output', 'huaweicloudsdkcampusgo.v2.model.task_output_dis', 'huaweicloudsdkcampusgo.v2.model.task_output_for_display', 'huaweicloudsdkcampusgo.v2.model.task_output_localpath', 'huaweicloudsdkcampusgo.v2.model.task_output_obs', 'huaweicloudsdkcampusgo.v2.model.task_output_webhook', 'huaweicloudsdkcampusgo.v2.model.task_service_config', 'huaweicloudsdkcampusgo.v2.region.campusgo_region']
IMPORT_CHECK = r"(?<![\w.])(?:huaweicloudsdkcampusgo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HUAWEICLOUDSDKCAMPUSGO_HELP = [
    "# huaweicloudsdkcampusgo - مكتبة huaweicloudsdkcampusgo للغة APL",
]

_HUAWEICLOUDSDKCAMPUSGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _huaweicloudsdkcampusgo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HUAWEICLOUDSDKCAMPUSGO_CONSTS:
        return HUAWEICLOUDSDKCAMPUSGO_CONSTS[word]
    if word in HUAWEICLOUDSDKCAMPUSGO_FUNCS:
        return HUAWEICLOUDSDKCAMPUSGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HUAWEICLOUDSDKCAMPUSGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HUAWEICLOUDSDKCAMPUSGO_TOKEN.sub(_huaweicloudsdkcampusgo_replace, text)
