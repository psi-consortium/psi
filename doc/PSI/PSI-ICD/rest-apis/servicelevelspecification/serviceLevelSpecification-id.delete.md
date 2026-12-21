<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# DELETE /serviceLevelSpecification/{id}

**Absolute Path:** /serviceQualityManagement/v2/serviceLevelSpecification/{id}

**TOD Reference:** TOD-06-02-03-Remove_Service_Level_Specification

**Summary:** Deletes a ServiceLevelSpecification

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| id | string | Yes | Identifier of the ServiceLevelSpecification |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of DELETE serviceLevelSpecification/{id}. {#tbl:serviceLevelSpecification-id.delete.md:parameters}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 204 | Deleted | N/A |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 404 | Not Found | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 500 | Internal Server Error | Error |

Table: Responses of DELETE serviceLevelSpecification/{id}. {#tbl:serviceLevelSpecification-id.delete.md:responses}

{#page:break}
