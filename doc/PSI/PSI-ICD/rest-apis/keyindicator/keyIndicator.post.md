<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /keyIndicator

**Absolute Path:** /serviceQualityManagement/v2/keyIndicator

**TOD Reference:** TOD-06-03-01-Create_Key_Indicator

**Summary:** Creates a KeyIndicator

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST keyIndicator. {#tbl:keyIndicator.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json;charset=utf-8 | KeyIndicator_Create |

Table: Request Body of POST keyIndicator. {#tbl:keyIndicator.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 201 | Created | KeyIndicator |
| 202 | Accepted | N/A |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 500 | Internal Server Error | Error |
| 501 | Not Implemented | Error |
| 503 | Service Unavailable | Error |

Table: Responses of POST keyIndicator. {#tbl:keyIndicator.post.md:responses}

{#page:break}
