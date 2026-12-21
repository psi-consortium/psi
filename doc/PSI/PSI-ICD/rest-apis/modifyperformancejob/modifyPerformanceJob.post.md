<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /modifyPerformanceJob

**Absolute Path:** /performanceMonitoring/v2/modifyPerformanceJob

**TOD Reference:** TOD-06-04-02-Update_Performance_Monitoring_Job


## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST modifyPerformanceJob. {#tbl:modifyPerformanceJob.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json;charset=utf-8 | ModifyPerformanceJob_Create |

Table: Request Body of POST modifyPerformanceJob. {#tbl:modifyPerformanceJob.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 201 | Created | ModifyPerformanceJob |
| 400 | Bad Request | Error400 |
| 401 | Unauthorized | Error401 |
| 403 | Forbidden | Error403 |
| 422 | Unprocessable entity due to the business validation problems | N/A |
| 500 | Internal Server Error | Error500 |
| 501 | Method not implemented. | Error501 |

Table: Responses of POST modifyPerformanceJob. {#tbl:modifyPerformanceJob.post.md:responses}

{#page:break}
