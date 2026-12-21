<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# GET /modifyPerformanceJob/{id}

**Absolute Path:** /performanceMonitoring/v2/modifyPerformanceJob/{id}

**Summary:** Retrieves a ModifyPerformanceJob by ID.

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| id | string | Yes | Identifier of the ModifyPerformanceJob |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of GET modifyPerformanceJob/{id}. {#tbl:modifyPerformanceJob-id.get.md:parameters}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 200 | Success | ModifyPerformanceJob |
| 400 | Bad Request | Error400 |
| 401 | Unauthorized | Error401 |
| 403 | Forbidden | Error403 |
| 404 | Not Found | Error404 |
| 500 | Internal Server Error | Error500 |
| 501 | Method not implemented. | Error501 |

Table: Responses of GET modifyPerformanceJob/{id}. {#tbl:modifyPerformanceJob-id.get.md:responses}

{#page:break}
