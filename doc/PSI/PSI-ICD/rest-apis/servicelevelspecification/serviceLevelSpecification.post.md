<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /serviceLevelSpecification

**Absolute Path:** /serviceQualityManagement/v2/serviceLevelSpecification

**TOD Reference:** TOD-06-02-01-Create_Service_Level_Specification

**Summary:** Creates a ServiceLevelSpecification

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST serviceLevelSpecification. {#tbl:serviceLevelSpecification.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json;charset=utf-8 | ServiceLevelSpecification_Create |

Table: Request Body of POST serviceLevelSpecification. {#tbl:serviceLevelSpecification.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 201 | Created | ServiceLevelSpecification |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 500 | Internal Server Error | Error |

Table: Responses of POST serviceLevelSpecification. {#tbl:serviceLevelSpecification.post.md:responses}

{#page:break}
