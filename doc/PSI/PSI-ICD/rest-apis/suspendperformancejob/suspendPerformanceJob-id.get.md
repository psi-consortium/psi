<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# GET /suspendPerformanceJob/{id}

**Absolute Path:** /performanceMonitoring/v2/suspendPerformanceJob/{id}

**Summary:** Retrieves a SuspendPerformanceJob by ID

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| id | string | Yes | Identifier of the SuspendPerformanceJob |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of GET suspendPerformanceJob/{id}. {#tbl:suspendPerformanceJob-id.get.md:parameters}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 200 | Success | SuspendPerformanceJob |
| 400 | Bad Request | Error400 |
| 401 | Unauthorized | Error401 |
| 403 | Forbidden | Error403 |
| 404 | Not Found | Error404 |
| 500 | Internal Server Error | Error500 |
| 501 | Method not implemented. | Error501 |

Table: Responses of GET suspendPerformanceJob/{id}. {#tbl:suspendPerformanceJob-id.get.md:responses}

{#page:break}
