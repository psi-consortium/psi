<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /serviceLevelObjective

**Absolute Path:** /serviceQualityManagement/v2/serviceLevelObjective

**TOD Reference:** TOD-06-01-01-Create_Service_Level_Objective

**Summary:** Creates a ServiceLevelObjective

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST serviceLevelObjective. {#tbl:serviceLevelObjective.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json;charset=utf-8 | ServiceLevelObjective_Create |

Table: Request Body of POST serviceLevelObjective. {#tbl:serviceLevelObjective.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 201 | Created | ServiceLevelObjective |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 500 | Internal Server Error | Error |

Table: Responses of POST serviceLevelObjective. {#tbl:serviceLevelObjective.post.md:responses}

{#page:break}
