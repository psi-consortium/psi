<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /customerInquiry

**Absolute Path:** /customerInquiry/v2/customerInquiry

**TOD Reference:** TOD-03-01-01-Create_Customer_Inquiry

**Summary:** Creates a CustomerInquiry

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST customerInquiry. {#tbl:customerInquiry.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json | CustomerInquiry_FVO |

Table: Request Body of POST customerInquiry. {#tbl:customerInquiry.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 202 | Accepted | CustomerInquiry |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 500 | Internal Server Error | Error |

Table: Responses of POST customerInquiry. {#tbl:customerInquiry.post.md:responses}

{#page:break}
