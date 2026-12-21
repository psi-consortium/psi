<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# GET /document/{documentId}/attachment/{attachmentId}

**Absolute Path:** /document/v2/document/{documentId}/attachment/{attachmentId}

**Summary:** Retrieves an Attachment by ID

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| documentId | string | Yes | The identifier of the Document. |
| attachmentId | string | Yes | The identifier of the Attachment. |
| fields | string | No | Comma-separated properties to be provided in response |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of GET document/{documentId}/attachment/{attachmentId}. {#tbl:document-documentId-attachment-attachmentId.get.md:parameters}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 200 | Success | Attachment |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 404 | Not Found | Error |
| 405 | Method Not allowed | Error |
| 500 | Internal Server Error | Error |
| 501 | Not Implemented | Error |
| 503 | Service Unavailable | Error |

Table: Responses of GET document/{documentId}/attachment/{attachmentId}. {#tbl:document-documentId-attachment-attachmentId.get.md:responses}

{#page:break}
