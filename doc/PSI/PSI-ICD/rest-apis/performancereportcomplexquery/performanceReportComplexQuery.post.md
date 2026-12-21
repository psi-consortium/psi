<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /performanceReportComplexQuery

**Absolute Path:** /performanceMonitoring/v2/performanceReportComplexQuery

**TOD Reference:** TOD-06-05-03-View_All_Performance_Monitoring_Report

**Summary:** Creates a PerformanceReportComplexQuery.

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST performanceReportComplexQuery. {#tbl:performanceReportComplexQuery.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json;charset=utf-8 | PerformanceReportComplexQuery_Create |

Table: Request Body of POST performanceReportComplexQuery. {#tbl:performanceReportComplexQuery.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 200 | 'OK. (https://tools.ietf.org/html/rfc7231#section-6.3.1)' | N/A |
| 400 | Bad Request | Error400 |
| 401 | Unauthorized | Error401 |
| 403 | Forbidden | Error403 |
| 422 | Unprocessable entity due to the business validation problems | N/A |
| 500 | Internal Server Error | Error500 |

Table: Responses of POST performanceReportComplexQuery. {#tbl:performanceReportComplexQuery.post.md:responses}

{#page:break}
