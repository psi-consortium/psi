<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# POST /checkProductOfferingQualification

**Absolute Path:** /productOfferingQualification/v2/checkProductOfferingQualification

**TOD Reference:** TOD-03-05-01-Create_Product_Offering_Qualification

**Summary:** Creates a CheckProductOfferingQualification

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| fields | string | No | Comma-separated properties to be provided in response |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of POST checkProductOfferingQualification. {#tbl:checkProductOfferingQualification.post.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json | CheckProductOfferingQualification_FVO |

Table: Request Body of POST checkProductOfferingQualification. {#tbl:checkProductOfferingQualification.post.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 201 | OK/Created | CheckProductOfferingQualification |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 405 | Method Not allowed | Error |
| 422 | Unprocessable Content | Error |
| 500 | Internal Server Error | Error |
| 501 | Not Implemented | Error |
| 503 | Service Unavailable | Error |

Table: Responses of POST checkProductOfferingQualification. {#tbl:checkProductOfferingQualification.post.md:responses}

{#page:break}
