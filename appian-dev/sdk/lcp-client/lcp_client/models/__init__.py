"""Contains all the data models used in inputs/outputs"""

from .agent_design_object import AgentDesignObject
from .agent_list import AgentList
from .agent_parameter_definition import AgentParameterDefinition
from .agent_parameter_definition_variable_type import AgentParameterDefinitionVariableType
from .agent_run_instance import AgentRunInstance
from .agent_run_instance_error_type_0 import AgentRunInstanceErrorType0
from .agent_run_instance_expected_outputs_type_0 import AgentRunInstanceExpectedOutputsType0
from .agent_run_instance_input_type_0 import AgentRunInstanceInputType0
from .agent_run_instance_output_type_0 import AgentRunInstanceOutputType0
from .agent_run_instance_status import AgentRunInstanceStatus
from .agent_run_instance_tags import AgentRunInstanceTags
from .agent_run_list import AgentRunList
from .agent_run_outputs_request import AgentRunOutputsRequest
from .agent_run_outputs_request_outputs import AgentRunOutputsRequestOutputs
from .agent_run_reference import AgentRunReference
from .agent_run_step import AgentRunStep
from .agent_run_step_delta import AgentRunStepDelta
from .agent_run_step_error_type_0 import AgentRunStepErrorType0
from .agent_run_step_input_type_0 import AgentRunStepInputType0
from .agent_run_step_list import AgentRunStepList
from .agent_run_step_metadata_type_0 import AgentRunStepMetadataType0
from .agent_run_step_output_type_0 import AgentRunStepOutputType0
from .agent_run_step_status import AgentRunStepStatus
from .agent_run_step_write import AgentRunStepWrite
from .agent_test_case import AgentTestCase
from .agent_test_case_create import AgentTestCaseCreate
from .agent_test_case_expected_output import AgentTestCaseExpectedOutput
from .agent_test_case_variable import AgentTestCaseVariable
from .agent_tool import AgentTool
from .agent_tool_tool_metadata import AgentToolToolMetadata
from .agent_tool_tool_type import AgentToolToolType
from .ai_skill_design_object import AISkillDesignObject
from .ai_skill_list import AISkillList
from .api_version_info import ApiVersionInfo
from .api_version_list import ApiVersionList
from .application import Application
from .application_content_list import ApplicationContentList
from .application_content_reference import ApplicationContentReference
from .application_content_reference_object_type import ApplicationContentReferenceObjectType
from .application_content_reference_write import ApplicationContentReferenceWrite
from .application_content_reference_write_object_type import ApplicationContentReferenceWriteObjectType
from .application_list import ApplicationList
from .application_write import ApplicationWrite
from .authorization_detail import AuthorizationDetail
from .batch_semantic_search_request import BatchSemanticSearchRequest
from .bulk_execution_agent_test_case import BulkExecutionAgentTestCase
from .bulk_execution_agent_test_case_inputs_type_0 import BulkExecutionAgentTestCaseInputsType0
from .business_process import BusinessProcess
from .business_process_dataset import BusinessProcessDataset
from .business_process_dataset_create import BusinessProcessDatasetCreate
from .business_process_field import BusinessProcessField
from .business_process_field_create import BusinessProcessFieldCreate
from .business_process_field_create_semantic import BusinessProcessFieldCreateSemantic
from .business_process_field_semantic import BusinessProcessFieldSemantic
from .business_process_filter import BusinessProcessFilter
from .business_process_filter_operator import BusinessProcessFilterOperator
from .business_process_filter_set import BusinessProcessFilterSet
from .business_process_filter_set_filter_combination import BusinessProcessFilterSetFilterCombination
from .business_process_list import BusinessProcessList
from .business_process_sync_schedule import BusinessProcessSyncSchedule
from .business_process_sync_schedule_day_of_week import BusinessProcessSyncScheduleDayOfWeek
from .business_process_sync_schedule_frequency import BusinessProcessSyncScheduleFrequency
from .business_process_sync_schedule_time import BusinessProcessSyncScheduleTime
from .checkpoint_created_response import CheckpointCreatedResponse
from .checkpoint_detail_response import CheckpointDetailResponse
from .checkpoint_object import CheckpointObject
from .checkpoint_object_detail import CheckpointObjectDetail
from .checkpoint_object_snapshot import CheckpointObjectSnapshot
from .checkpoint_object_status import CheckpointObjectStatus
from .checkpoint_object_type import CheckpointObjectType
from .checkpoint_restore_response import CheckpointRestoreResponse
from .checkpoint_restore_result import CheckpointRestoreResult
from .checkpoint_restore_result_status import CheckpointRestoreResultStatus
from .checkpoint_status import CheckpointStatus
from .checkpoint_summary import CheckpointSummary
from .connected_system import ConnectedSystem
from .connected_system_action import ConnectedSystemAction
from .connected_system_action_input_schema_type_0 import ConnectedSystemActionInputSchemaType0
from .connected_system_action_list import ConnectedSystemActionList
from .connected_system_capabilities_type_0 import ConnectedSystemCapabilitiesType0
from .connected_system_configurations_type_0 import ConnectedSystemConfigurationsType0
from .connected_system_list import ConnectedSystemList
from .connected_system_pending_authorization import ConnectedSystemPendingAuthorization
from .count_kpi_activity_subject import CountKPIActivitySubject
from .count_kpi_attribute_subject import CountKPIAttributeSubject
from .count_kpi_definition import CountKPIDefinition
from .count_kpi_sequence_subject import CountKPISequenceSubject
from .create_business_process_request import CreateBusinessProcessRequest
from .create_checkpoint_request import CreateCheckpointRequest
from .create_dashboard_request import CreateDashboardRequest
from .create_dataset_report_request import CreateDatasetReportRequest
from .create_expression_rule import CreateExpressionRule
from .create_interface_request import CreateInterfaceRequest
from .create_process_kpi_report_request import CreateProcessKPIReportRequest
from .create_process_report_request import CreateProcessReportRequest
from .dashboard import Dashboard
from .dashboard_filter import DashboardFilter
from .dashboard_filter_config import DashboardFilterConfig
from .dashboard_filter_config_source_type import DashboardFilterConfigSourceType
from .dashboard_item import DashboardItem
from .dashboard_item_layout import DashboardItemLayout
from .dashboard_list import DashboardList
from .dataset_report import DatasetReport
from .design_object_search_request import DesignObjectSearchRequest
from .design_object_search_request_object_type import DesignObjectSearchRequestObjectType
from .design_object_search_request_search_type import DesignObjectSearchRequestSearchType
from .design_object_search_result import DesignObjectSearchResult
from .design_object_search_result_list import DesignObjectSearchResultList
from .design_object_search_result_object_type import DesignObjectSearchResultObjectType
from .design_object_search_results import DesignObjectSearchResults
from .design_object_summary import DesignObjectSummary
from .design_object_summary_capabilities import DesignObjectSummaryCapabilities
from .design_object_summary_object_type import DesignObjectSummaryObjectType
from .discover_business_process_cases_sort import DiscoverBusinessProcessCasesSort
from .document import Document
from .document_text import DocumentText
from .duration_kpi_activity_subject import DurationKPIActivitySubject
from .duration_kpi_case_subject import DurationKPICaseSubject
from .duration_kpi_definition import DurationKPIDefinition
from .duration_kpi_definition_unit_option import DurationKPIDefinitionUnitOption
from .duration_kpi_sequence_subject import DurationKPISequenceSubject
from .error_response import ErrorResponse
from .expression_content import ExpressionContent
from .expression_rule import ExpressionRule
from .expression_rule_execute_request import ExpressionRuleExecuteRequest
from .expression_rule_execute_request_inputs_type_0 import ExpressionRuleExecuteRequestInputsType0
from .expression_rule_execute_response import ExpressionRuleExecuteResponse
from .expression_rule_list import ExpressionRuleList
from .folder import Folder
from .interface_design_object import InterfaceDesignObject
from .interface_list import InterfaceList
from .kpi_baseline import KPIBaseline
from .kpi_baseline_display_type import KPIBaselineDisplayType
from .list_agent_runs_sort import ListAgentRunsSort
from .list_agent_runs_status import ListAgentRunsStatus
from .list_processes_sort import ListProcessesSort
from .list_record_types_capabilities import ListRecordTypesCapabilities
from .mcp_feature_state import MCPFeatureState
from .mcp_tool_category import MCPToolCategory
from .o_auth_error_response import OAuthErrorResponse
from .o_auth_error_response_error import OAuthErrorResponseError
from .process_instance import ProcessInstance
from .process_instance_errors_type_0_item import ProcessInstanceErrorsType0Item
from .process_instance_variables import ProcessInstanceVariables
from .process_kpi_report import ProcessKPIReport
from .process_list import ProcessList
from .process_mining_activity_duration_filter import ProcessMiningActivityDurationFilter
from .process_mining_activity_factor import ProcessMiningActivityFactor
from .process_mining_activity_filter import ProcessMiningActivityFilter
from .process_mining_activity_performance import ProcessMiningActivityPerformance
from .process_mining_activity_performance_extrema import ProcessMiningActivityPerformanceExtrema
from .process_mining_aggregate_request import ProcessMiningAggregateRequest
from .process_mining_aggregate_response import ProcessMiningAggregateResponse
from .process_mining_aggregation_options import ProcessMiningAggregationOptions
from .process_mining_aggregation_query import ProcessMiningAggregationQuery
from .process_mining_aggregation_result import ProcessMiningAggregationResult
from .process_mining_aggregation_result_data_item import ProcessMiningAggregationResultDataItem
from .process_mining_aggregation_result_data_item_columns_item import ProcessMiningAggregationResultDataItemColumnsItem
from .process_mining_aggregation_result_data_item_columns_item_datatype import (
    ProcessMiningAggregationResultDataItemColumnsItemDatatype,
)
from .process_mining_aggregation_result_data_item_columns_item_type import (
    ProcessMiningAggregationResultDataItemColumnsItemType,
)
from .process_mining_attribute_binning import ProcessMiningAttributeBinning
from .process_mining_attribute_value_metric import ProcessMiningAttributeValueMetric
from .process_mining_attribute_value_metric_aggregation_function import (
    ProcessMiningAttributeValueMetricAggregationFunction,
)
from .process_mining_attributes_request import ProcessMiningAttributesRequest
from .process_mining_attributes_response import ProcessMiningAttributesResponse
from .process_mining_attributes_response_items_item import ProcessMiningAttributesResponseItemsItem
from .process_mining_attributes_response_value_counts_item import ProcessMiningAttributesResponseValueCountsItem
from .process_mining_by_activity_binning import ProcessMiningByActivityBinning
from .process_mining_case import ProcessMiningCase
from .process_mining_case_case_attributes_item import ProcessMiningCaseCaseAttributesItem
from .process_mining_case_durations import ProcessMiningCaseDurations
from .process_mining_case_name_filter import ProcessMiningCaseNameFilter
from .process_mining_cases_request import ProcessMiningCasesRequest
from .process_mining_cases_response import ProcessMiningCasesResponse
from .process_mining_categorical_attribute_filter import ProcessMiningCategoricalAttributeFilter
from .process_mining_categorical_factor import ProcessMiningCategoricalFactor
from .process_mining_date_binning import ProcessMiningDateBinning
from .process_mining_date_binning_date_type import ProcessMiningDateBinningDateType
from .process_mining_direct_follower_performance import ProcessMiningDirectFollowerPerformance
from .process_mining_direct_follower_performance_statistics import ProcessMiningDirectFollowerPerformanceStatistics
from .process_mining_duration_metric import ProcessMiningDurationMetric
from .process_mining_duration_metric_aggregation_function import ProcessMiningDurationMetricAggregationFunction
from .process_mining_end_date_metric import ProcessMiningEndDateMetric
from .process_mining_end_date_metric_aggregation_function import ProcessMiningEndDateMetricAggregationFunction
from .process_mining_endpoint_filter import ProcessMiningEndpointFilter
from .process_mining_event import ProcessMiningEvent
from .process_mining_event_attributes_item import ProcessMiningEventAttributesItem
from .process_mining_event_duration_filter import ProcessMiningEventDurationFilter
from .process_mining_event_timespan_filter import ProcessMiningEventTimespanFilter
from .process_mining_events_in_case_request import ProcessMiningEventsInCaseRequest
from .process_mining_events_in_case_response import ProcessMiningEventsInCaseResponse
from .process_mining_events_in_case_response_items_inner import ProcessMiningEventsInCaseResponseItemsInner
from .process_mining_filter_set import ProcessMiningFilterSet
from .process_mining_follower_duration_filter import ProcessMiningFollowerDurationFilter
from .process_mining_follower_factor import ProcessMiningFollowerFactor
from .process_mining_follower_filter import ProcessMiningFollowerFilter
from .process_mining_follower_occurrence_metric import ProcessMiningFollowerOccurrenceMetric
from .process_mining_follower_occurrence_metric_count_format import ProcessMiningFollowerOccurrenceMetricCountFormat
from .process_mining_follower_occurrence_metric_level import ProcessMiningFollowerOccurrenceMetricLevel
from .process_mining_frequency_metric import ProcessMiningFrequencyMetric
from .process_mining_frequency_metric_count_type import ProcessMiningFrequencyMetricCountType
from .process_mining_generate_insights_request import ProcessMiningGenerateInsightsRequest
from .process_mining_generated_insights import ProcessMiningGeneratedInsights
from .process_mining_generated_insights_report import ProcessMiningGeneratedInsightsReport
from .process_mining_generated_insights_report_status import ProcessMiningGeneratedInsightsReportStatus
from .process_mining_hide_activity_filter import ProcessMiningHideActivityFilter
from .process_mining_impact_factor_data import ProcessMiningImpactFactorData
from .process_mining_impact_factor_data_additional_metrics import ProcessMiningImpactFactorDataAdditionalMetrics
from .process_mining_insight import ProcessMiningInsight
from .process_mining_insights_job import ProcessMiningInsightsJob
from .process_mining_insights_job_status import ProcessMiningInsightsJobStatus
from .process_mining_insights_request import ProcessMiningInsightsRequest
from .process_mining_model_statistics_request import ProcessMiningModelStatisticsRequest
from .process_mining_model_statistics_response import ProcessMiningModelStatisticsResponse
from .process_mining_model_statistics_response_activity_performance_statistics import (
    ProcessMiningModelStatisticsResponseActivityPerformanceStatistics,
)
from .process_mining_scope_activity import ProcessMiningScopeActivity
from .process_mining_scope_all_sequences import ProcessMiningScopeAllSequences
from .process_mining_scope_sequence import ProcessMiningScopeSequence
from .process_mining_scope_simple import ProcessMiningScopeSimple
from .process_mining_simple_binning import ProcessMiningSimpleBinning
from .process_mining_start_date_metric import ProcessMiningStartDateMetric
from .process_mining_start_date_metric_aggregation_function import ProcessMiningStartDateMetricAggregationFunction
from .process_mining_start_filter import ProcessMiningStartFilter
from .process_mining_time_range_filter import ProcessMiningTimeRangeFilter
from .process_mining_trace_duration_filter import ProcessMiningTraceDurationFilter
from .process_model import ProcessModel
from .process_model_create_properties import ProcessModelCreateProperties
from .process_model_diagnostic import ProcessModelDiagnostic
from .process_model_diagnostic_severity import ProcessModelDiagnosticSeverity
from .process_model_folder import ProcessModelFolder
from .process_model_folder_list import ProcessModelFolderList
from .process_model_list import ProcessModelList
from .process_model_tool_metadata import ProcessModelToolMetadata
from .process_model_update_properties import ProcessModelUpdateProperties
from .process_model_validation_result import ProcessModelValidationResult
from .process_model_variable import ProcessModelVariable
from .process_model_variable_parameter_mode import ProcessModelVariableParameterMode
from .process_report import ProcessReport
from .process_report_activity_duration_filter import ProcessReportActivityDurationFilter
from .process_report_activity_duration_filter_operator import ProcessReportActivityDurationFilterOperator
from .process_report_activity_filter import ProcessReportActivityFilter
from .process_report_activity_filter_operator import ProcessReportActivityFilterOperator
from .process_report_attribute_filter import ProcessReportAttributeFilter
from .process_report_attribute_filter_operator import ProcessReportAttributeFilterOperator
from .process_report_case_duration_filter import ProcessReportCaseDurationFilter
from .process_report_case_duration_filter_operator import ProcessReportCaseDurationFilterOperator
from .process_report_sequence_duration_filter import ProcessReportSequenceDurationFilter
from .process_report_sequence_duration_filter_operator import ProcessReportSequenceDurationFilterOperator
from .process_report_sequence_filter import ProcessReportSequenceFilter
from .process_report_sequence_filter_operator import ProcessReportSequenceFilterOperator
from .process_start_result import ProcessStartResult
from .process_status import ProcessStatus
from .process_summary import ProcessSummary
from .query_document_request import QueryDocumentRequest
from .query_document_request_mode import QueryDocumentRequestMode
from .query_document_response import QueryDocumentResponse
from .query_record_type_request import QueryRecordTypeRequest
from .query_record_type_request_filter import QueryRecordTypeRequestFilter
from .query_record_type_request_filter_operator import QueryRecordTypeRequestFilterOperator
from .query_record_type_request_filters_operator import QueryRecordTypeRequestFiltersOperator
from .query_record_type_response import QueryRecordTypeResponse
from .query_record_type_response_data_item import QueryRecordTypeResponseDataItem
from .query_record_type_sort_info import QueryRecordTypeSortInfo
from .record_type_design_object import RecordTypeDesignObject
from .record_type_design_object_capabilities_type_0 import RecordTypeDesignObjectCapabilitiesType0
from .record_type_field import RecordTypeField
from .record_type_field_type import RecordTypeFieldType
from .record_type_list import RecordTypeList
from .record_type_relationship import RecordTypeRelationship
from .record_type_relationship_relationship_type import RecordTypeRelationshipRelationshipType
from .record_type_relationship_update_behavior import RecordTypeRelationshipUpdateBehavior
from .report_actions_config import ReportActionsConfig
from .report_area_visualization import ReportAreaVisualization
from .report_area_visualization_stacking import ReportAreaVisualizationStacking
from .report_bar_visualization import ReportBarVisualization
from .report_bar_visualization_stacking import ReportBarVisualizationStacking
from .report_base import ReportBase
from .report_chart_display_base import ReportChartDisplayBase
from .report_column import ReportColumn
from .report_column_config_base import ReportColumnConfigBase
from .report_column_visualization import ReportColumnVisualization
from .report_column_visualization_stacking import ReportColumnVisualizationStacking
from .report_complex_color_scheme import ReportComplexColorScheme
from .report_complex_color_scheme_color_scheme import ReportComplexColorSchemeColorScheme
from .report_conditional_color import ReportConditionalColor
from .report_conditional_color_color import ReportConditionalColorColor
from .report_conditional_color_operator import ReportConditionalColorOperator
from .report_create_base import ReportCreateBase
from .report_data_filter import ReportDataFilter
from .report_data_filter_operator import ReportDataFilterOperator
from .report_dataset_data_config import ReportDatasetDataConfig
from .report_dataset_data_config_filter_mode import ReportDatasetDataConfigFilterMode
from .report_duration_unit import ReportDurationUnit
from .report_field_rename import ReportFieldRename
from .report_grid_visualization import ReportGridVisualization
from .report_grouping_column_config import ReportGroupingColumnConfig
from .report_grouping_column_config_grouping_interval import ReportGroupingColumnConfigGroupingInterval
from .report_heatmap_visualization import ReportHeatmapVisualization
from .report_kpi_count_option import ReportKpiCountOption
from .report_kpi_count_primary_display_type import ReportKpiCountPrimaryDisplayType
from .report_kpi_count_subject_type import ReportKpiCountSubjectType
from .report_kpi_duration_subject_type import ReportKpiDurationSubjectType
from .report_kpi_measure_option import ReportKpiMeasureOption
from .report_kpi_target_config import ReportKpiTargetConfig
from .report_kpi_target_config_display_as import ReportKpiTargetConfigDisplayAs
from .report_kpi_trend_direction import ReportKpiTrendDirection
from .report_kpi_type import ReportKpiType
from .report_kpi_visualization import ReportKpiVisualization
from .report_line_visualization import ReportLineVisualization
from .report_link_config import ReportLinkConfig
from .report_list import ReportList
from .report_measure_column_config import ReportMeasureColumnConfig
from .report_measure_column_config_measure_function import ReportMeasureColumnConfigMeasureFunction
from .report_number_format import ReportNumberFormat
from .report_number_format_decimal_style import ReportNumberFormatDecimalStyle
from .report_number_format_thousands_separator import ReportNumberFormatThousandsSeparator
from .report_pie_visualization import ReportPieVisualization
from .report_pie_visualization_series_label_style import ReportPieVisualizationSeriesLabelStyle
from .report_pie_visualization_style import ReportPieVisualizationStyle
from .report_process_column import ReportProcessColumn
from .report_process_column_duration_format_selection import ReportProcessColumnDurationFormatSelection
from .report_process_data_config import ReportProcessDataConfig
from .report_process_data_config_query_type import ReportProcessDataConfigQueryType
from .report_process_diagram_visualization import ReportProcessDiagramVisualization
from .report_process_duration_filter_base import ReportProcessDurationFilterBase
from .report_process_duration_filter_base_operator import ReportProcessDurationFilterBaseOperator
from .report_process_field_metadata import ReportProcessFieldMetadata
from .report_process_field_metadata_data_type import ReportProcessFieldMetadataDataType
from .report_process_field_metadata_field_source import ReportProcessFieldMetadataFieldSource
from .report_process_filter_type import ReportProcessFilterType
from .report_process_kpi_definition_base import ReportProcessKpiDefinitionBase
from .report_process_sequence_type import ReportProcessSequenceType
from .report_reference_line import ReportReferenceLine
from .report_reference_line_style import ReportReferenceLineStyle
from .report_scatter_visualization import ReportScatterVisualization
from .report_selection_column_config import ReportSelectionColumnConfig
from .report_sort import ReportSort
from .report_standard_chart_base import ReportStandardChartBase
from .report_time_filter_config import ReportTimeFilterConfig
from .report_time_filter_config_time_range_period import ReportTimeFilterConfigTimeRangePeriod
from .report_type import ReportType
from .report_user_filter_config import ReportUserFilterConfig
from .report_user_filter_config_type import ReportUserFilterConfigType
from .robotic_task_design_object import RoboticTaskDesignObject
from .robotic_task_list import RoboticTaskList
from .rule_input_definition import RuleInputDefinition
from .run_agent_test_cases_request import RunAgentTestCasesRequest
from .run_agent_test_cases_response import RunAgentTestCasesResponse
from .semantic_search_result import SemanticSearchResult
from .semantic_search_result_list import SemanticSearchResultList
from .semantic_search_result_metadata_type_0 import SemanticSearchResultMetadataType0
from .sql_query_record_type_request import SQLQueryRecordTypeRequest
from .start_agent_run_request import StartAgentRunRequest
from .start_agent_run_request_inputs_type_0 import StartAgentRunRequestInputsType0
from .start_process_request import StartProcessRequest
from .start_process_request_parameters import StartProcessRequestParameters
from .test_connection_result import TestConnectionResult
from .token_request import TokenRequest
from .token_request_audience import TokenRequestAudience
from .token_request_grant_type import TokenRequestGrantType
from .token_request_subject_token_type import TokenRequestSubjectTokenType
from .token_response import TokenResponse
from .token_response_token_type import TokenResponseTokenType
from .typed_value import TypedValue
from .update_business_process_request import UpdateBusinessProcessRequest
from .update_dashboard_request import UpdateDashboardRequest
from .update_expression_rule import UpdateExpressionRule
from .update_interface import UpdateInterface
from .update_report_request import UpdateReportRequest
from .version_list import VersionList
from .version_summary import VersionSummary

__all__ = (
    "AgentDesignObject",
    "AgentList",
    "AgentParameterDefinition",
    "AgentParameterDefinitionVariableType",
    "AgentRunInstance",
    "AgentRunInstanceErrorType0",
    "AgentRunInstanceExpectedOutputsType0",
    "AgentRunInstanceInputType0",
    "AgentRunInstanceOutputType0",
    "AgentRunInstanceStatus",
    "AgentRunInstanceTags",
    "AgentRunList",
    "AgentRunOutputsRequest",
    "AgentRunOutputsRequestOutputs",
    "AgentRunReference",
    "AgentRunStep",
    "AgentRunStepDelta",
    "AgentRunStepErrorType0",
    "AgentRunStepInputType0",
    "AgentRunStepList",
    "AgentRunStepMetadataType0",
    "AgentRunStepOutputType0",
    "AgentRunStepStatus",
    "AgentRunStepWrite",
    "AgentTestCase",
    "AgentTestCaseCreate",
    "AgentTestCaseExpectedOutput",
    "AgentTestCaseVariable",
    "AgentTool",
    "AgentToolToolMetadata",
    "AgentToolToolType",
    "AISkillDesignObject",
    "AISkillList",
    "ApiVersionInfo",
    "ApiVersionList",
    "Application",
    "ApplicationContentList",
    "ApplicationContentReference",
    "ApplicationContentReferenceObjectType",
    "ApplicationContentReferenceWrite",
    "ApplicationContentReferenceWriteObjectType",
    "ApplicationList",
    "ApplicationWrite",
    "AuthorizationDetail",
    "BatchSemanticSearchRequest",
    "BulkExecutionAgentTestCase",
    "BulkExecutionAgentTestCaseInputsType0",
    "BusinessProcess",
    "BusinessProcessDataset",
    "BusinessProcessDatasetCreate",
    "BusinessProcessField",
    "BusinessProcessFieldCreate",
    "BusinessProcessFieldCreateSemantic",
    "BusinessProcessFieldSemantic",
    "BusinessProcessFilter",
    "BusinessProcessFilterOperator",
    "BusinessProcessFilterSet",
    "BusinessProcessFilterSetFilterCombination",
    "BusinessProcessList",
    "BusinessProcessSyncSchedule",
    "BusinessProcessSyncScheduleDayOfWeek",
    "BusinessProcessSyncScheduleFrequency",
    "BusinessProcessSyncScheduleTime",
    "CheckpointCreatedResponse",
    "CheckpointDetailResponse",
    "CheckpointObject",
    "CheckpointObjectDetail",
    "CheckpointObjectSnapshot",
    "CheckpointObjectStatus",
    "CheckpointObjectType",
    "CheckpointRestoreResponse",
    "CheckpointRestoreResult",
    "CheckpointRestoreResultStatus",
    "CheckpointStatus",
    "CheckpointSummary",
    "ConnectedSystem",
    "ConnectedSystemAction",
    "ConnectedSystemActionInputSchemaType0",
    "ConnectedSystemActionList",
    "ConnectedSystemCapabilitiesType0",
    "ConnectedSystemConfigurationsType0",
    "ConnectedSystemList",
    "ConnectedSystemPendingAuthorization",
    "CountKPIActivitySubject",
    "CountKPIAttributeSubject",
    "CountKPIDefinition",
    "CountKPISequenceSubject",
    "CreateBusinessProcessRequest",
    "CreateCheckpointRequest",
    "CreateDashboardRequest",
    "CreateDatasetReportRequest",
    "CreateExpressionRule",
    "CreateInterfaceRequest",
    "CreateProcessKPIReportRequest",
    "CreateProcessReportRequest",
    "Dashboard",
    "DashboardFilter",
    "DashboardFilterConfig",
    "DashboardFilterConfigSourceType",
    "DashboardItem",
    "DashboardItemLayout",
    "DashboardList",
    "DatasetReport",
    "DesignObjectSearchRequest",
    "DesignObjectSearchRequestObjectType",
    "DesignObjectSearchRequestSearchType",
    "DesignObjectSearchResult",
    "DesignObjectSearchResultList",
    "DesignObjectSearchResultObjectType",
    "DesignObjectSearchResults",
    "DesignObjectSummary",
    "DesignObjectSummaryCapabilities",
    "DesignObjectSummaryObjectType",
    "DiscoverBusinessProcessCasesSort",
    "Document",
    "DocumentText",
    "DurationKPIActivitySubject",
    "DurationKPICaseSubject",
    "DurationKPIDefinition",
    "DurationKPIDefinitionUnitOption",
    "DurationKPISequenceSubject",
    "ErrorResponse",
    "ExpressionContent",
    "ExpressionRule",
    "ExpressionRuleExecuteRequest",
    "ExpressionRuleExecuteRequestInputsType0",
    "ExpressionRuleExecuteResponse",
    "ExpressionRuleList",
    "Folder",
    "InterfaceDesignObject",
    "InterfaceList",
    "KPIBaseline",
    "KPIBaselineDisplayType",
    "ListAgentRunsSort",
    "ListAgentRunsStatus",
    "ListProcessesSort",
    "ListRecordTypesCapabilities",
    "MCPFeatureState",
    "MCPToolCategory",
    "OAuthErrorResponse",
    "OAuthErrorResponseError",
    "ProcessInstance",
    "ProcessInstanceErrorsType0Item",
    "ProcessInstanceVariables",
    "ProcessKPIReport",
    "ProcessList",
    "ProcessMiningActivityDurationFilter",
    "ProcessMiningActivityFactor",
    "ProcessMiningActivityFilter",
    "ProcessMiningActivityPerformance",
    "ProcessMiningActivityPerformanceExtrema",
    "ProcessMiningAggregateRequest",
    "ProcessMiningAggregateResponse",
    "ProcessMiningAggregationOptions",
    "ProcessMiningAggregationQuery",
    "ProcessMiningAggregationResult",
    "ProcessMiningAggregationResultDataItem",
    "ProcessMiningAggregationResultDataItemColumnsItem",
    "ProcessMiningAggregationResultDataItemColumnsItemDatatype",
    "ProcessMiningAggregationResultDataItemColumnsItemType",
    "ProcessMiningAttributeBinning",
    "ProcessMiningAttributesRequest",
    "ProcessMiningAttributesResponse",
    "ProcessMiningAttributesResponseItemsItem",
    "ProcessMiningAttributesResponseValueCountsItem",
    "ProcessMiningAttributeValueMetric",
    "ProcessMiningAttributeValueMetricAggregationFunction",
    "ProcessMiningByActivityBinning",
    "ProcessMiningCase",
    "ProcessMiningCaseCaseAttributesItem",
    "ProcessMiningCaseDurations",
    "ProcessMiningCaseNameFilter",
    "ProcessMiningCasesRequest",
    "ProcessMiningCasesResponse",
    "ProcessMiningCategoricalAttributeFilter",
    "ProcessMiningCategoricalFactor",
    "ProcessMiningDateBinning",
    "ProcessMiningDateBinningDateType",
    "ProcessMiningDirectFollowerPerformance",
    "ProcessMiningDirectFollowerPerformanceStatistics",
    "ProcessMiningDurationMetric",
    "ProcessMiningDurationMetricAggregationFunction",
    "ProcessMiningEndDateMetric",
    "ProcessMiningEndDateMetricAggregationFunction",
    "ProcessMiningEndpointFilter",
    "ProcessMiningEvent",
    "ProcessMiningEventAttributesItem",
    "ProcessMiningEventDurationFilter",
    "ProcessMiningEventsInCaseRequest",
    "ProcessMiningEventsInCaseResponse",
    "ProcessMiningEventsInCaseResponseItemsInner",
    "ProcessMiningEventTimespanFilter",
    "ProcessMiningFilterSet",
    "ProcessMiningFollowerDurationFilter",
    "ProcessMiningFollowerFactor",
    "ProcessMiningFollowerFilter",
    "ProcessMiningFollowerOccurrenceMetric",
    "ProcessMiningFollowerOccurrenceMetricCountFormat",
    "ProcessMiningFollowerOccurrenceMetricLevel",
    "ProcessMiningFrequencyMetric",
    "ProcessMiningFrequencyMetricCountType",
    "ProcessMiningGeneratedInsights",
    "ProcessMiningGeneratedInsightsReport",
    "ProcessMiningGeneratedInsightsReportStatus",
    "ProcessMiningGenerateInsightsRequest",
    "ProcessMiningHideActivityFilter",
    "ProcessMiningImpactFactorData",
    "ProcessMiningImpactFactorDataAdditionalMetrics",
    "ProcessMiningInsight",
    "ProcessMiningInsightsJob",
    "ProcessMiningInsightsJobStatus",
    "ProcessMiningInsightsRequest",
    "ProcessMiningModelStatisticsRequest",
    "ProcessMiningModelStatisticsResponse",
    "ProcessMiningModelStatisticsResponseActivityPerformanceStatistics",
    "ProcessMiningScopeActivity",
    "ProcessMiningScopeAllSequences",
    "ProcessMiningScopeSequence",
    "ProcessMiningScopeSimple",
    "ProcessMiningSimpleBinning",
    "ProcessMiningStartDateMetric",
    "ProcessMiningStartDateMetricAggregationFunction",
    "ProcessMiningStartFilter",
    "ProcessMiningTimeRangeFilter",
    "ProcessMiningTraceDurationFilter",
    "ProcessModel",
    "ProcessModelCreateProperties",
    "ProcessModelDiagnostic",
    "ProcessModelDiagnosticSeverity",
    "ProcessModelFolder",
    "ProcessModelFolderList",
    "ProcessModelList",
    "ProcessModelToolMetadata",
    "ProcessModelUpdateProperties",
    "ProcessModelValidationResult",
    "ProcessModelVariable",
    "ProcessModelVariableParameterMode",
    "ProcessReport",
    "ProcessReportActivityDurationFilter",
    "ProcessReportActivityDurationFilterOperator",
    "ProcessReportActivityFilter",
    "ProcessReportActivityFilterOperator",
    "ProcessReportAttributeFilter",
    "ProcessReportAttributeFilterOperator",
    "ProcessReportCaseDurationFilter",
    "ProcessReportCaseDurationFilterOperator",
    "ProcessReportSequenceDurationFilter",
    "ProcessReportSequenceDurationFilterOperator",
    "ProcessReportSequenceFilter",
    "ProcessReportSequenceFilterOperator",
    "ProcessStartResult",
    "ProcessStatus",
    "ProcessSummary",
    "QueryDocumentRequest",
    "QueryDocumentRequestMode",
    "QueryDocumentResponse",
    "QueryRecordTypeRequest",
    "QueryRecordTypeRequestFilter",
    "QueryRecordTypeRequestFilterOperator",
    "QueryRecordTypeRequestFiltersOperator",
    "QueryRecordTypeResponse",
    "QueryRecordTypeResponseDataItem",
    "QueryRecordTypeSortInfo",
    "RecordTypeDesignObject",
    "RecordTypeDesignObjectCapabilitiesType0",
    "RecordTypeField",
    "RecordTypeFieldType",
    "RecordTypeList",
    "RecordTypeRelationship",
    "RecordTypeRelationshipRelationshipType",
    "RecordTypeRelationshipUpdateBehavior",
    "ReportActionsConfig",
    "ReportAreaVisualization",
    "ReportAreaVisualizationStacking",
    "ReportBarVisualization",
    "ReportBarVisualizationStacking",
    "ReportBase",
    "ReportChartDisplayBase",
    "ReportColumn",
    "ReportColumnConfigBase",
    "ReportColumnVisualization",
    "ReportColumnVisualizationStacking",
    "ReportComplexColorScheme",
    "ReportComplexColorSchemeColorScheme",
    "ReportConditionalColor",
    "ReportConditionalColorColor",
    "ReportConditionalColorOperator",
    "ReportCreateBase",
    "ReportDataFilter",
    "ReportDataFilterOperator",
    "ReportDatasetDataConfig",
    "ReportDatasetDataConfigFilterMode",
    "ReportDurationUnit",
    "ReportFieldRename",
    "ReportGridVisualization",
    "ReportGroupingColumnConfig",
    "ReportGroupingColumnConfigGroupingInterval",
    "ReportHeatmapVisualization",
    "ReportKpiCountOption",
    "ReportKpiCountPrimaryDisplayType",
    "ReportKpiCountSubjectType",
    "ReportKpiDurationSubjectType",
    "ReportKpiMeasureOption",
    "ReportKpiTargetConfig",
    "ReportKpiTargetConfigDisplayAs",
    "ReportKpiTrendDirection",
    "ReportKpiType",
    "ReportKpiVisualization",
    "ReportLineVisualization",
    "ReportLinkConfig",
    "ReportList",
    "ReportMeasureColumnConfig",
    "ReportMeasureColumnConfigMeasureFunction",
    "ReportNumberFormat",
    "ReportNumberFormatDecimalStyle",
    "ReportNumberFormatThousandsSeparator",
    "ReportPieVisualization",
    "ReportPieVisualizationSeriesLabelStyle",
    "ReportPieVisualizationStyle",
    "ReportProcessColumn",
    "ReportProcessColumnDurationFormatSelection",
    "ReportProcessDataConfig",
    "ReportProcessDataConfigQueryType",
    "ReportProcessDiagramVisualization",
    "ReportProcessDurationFilterBase",
    "ReportProcessDurationFilterBaseOperator",
    "ReportProcessFieldMetadata",
    "ReportProcessFieldMetadataDataType",
    "ReportProcessFieldMetadataFieldSource",
    "ReportProcessFilterType",
    "ReportProcessKpiDefinitionBase",
    "ReportProcessSequenceType",
    "ReportReferenceLine",
    "ReportReferenceLineStyle",
    "ReportScatterVisualization",
    "ReportSelectionColumnConfig",
    "ReportSort",
    "ReportStandardChartBase",
    "ReportTimeFilterConfig",
    "ReportTimeFilterConfigTimeRangePeriod",
    "ReportType",
    "ReportUserFilterConfig",
    "ReportUserFilterConfigType",
    "RoboticTaskDesignObject",
    "RoboticTaskList",
    "RuleInputDefinition",
    "RunAgentTestCasesRequest",
    "RunAgentTestCasesResponse",
    "SemanticSearchResult",
    "SemanticSearchResultList",
    "SemanticSearchResultMetadataType0",
    "SQLQueryRecordTypeRequest",
    "StartAgentRunRequest",
    "StartAgentRunRequestInputsType0",
    "StartProcessRequest",
    "StartProcessRequestParameters",
    "TestConnectionResult",
    "TokenRequest",
    "TokenRequestAudience",
    "TokenRequestGrantType",
    "TokenRequestSubjectTokenType",
    "TokenResponse",
    "TokenResponseTokenType",
    "TypedValue",
    "UpdateBusinessProcessRequest",
    "UpdateDashboardRequest",
    "UpdateExpressionRule",
    "UpdateInterface",
    "UpdateReportRequest",
    "VersionList",
    "VersionSummary",
)
