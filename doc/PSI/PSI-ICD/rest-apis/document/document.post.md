<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /document

**Absolute Path:** /document/v2/document

**Summary:** Creates a Document

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| fields | string | No | Comma-separated properties to be provided in response |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST document. {#tbl:document.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json | Document_FVO |

Table: Request Body of POST document. {#tbl:document.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 201 | OK/Created | Document |
| 202 | Accepted | N/A |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 404 | Not Found | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 500 | Internal Server Error | Error |
| 501 | Not Implemented | Error |
| 503 | Service Unavailable | Error |

Table: Responses of POST document. {#tbl:document.post.md:responses}

{#page:break}
