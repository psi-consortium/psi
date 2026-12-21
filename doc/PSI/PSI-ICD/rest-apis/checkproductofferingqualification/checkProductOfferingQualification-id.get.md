<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# GET /checkProductOfferingQualification/{id}

**Absolute Path:** /productOfferingQualification/v2/checkProductOfferingQualification/{id}

**TOD Reference:** TOD-03-05-03-View_Product_Offering_Qualification

**Summary:** Retrieves a CheckProductOfferingQualification by ID

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| id | string | Yes | Identifier of the Resource |
| fields | string | No | Comma-separated properties to be provided in response |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of GET checkProductOfferingQualification/{id}. {#tbl:checkProductOfferingQualification-id.get.md:parameters}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 200 | Success | CheckProductOfferingQualification |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 404 | Not Found | Error |
| 405 | Method Not allowed | Error |
| 500 | Internal Server Error | Error |
| 501 | Not Implemented | Error |
| 503 | Service Unavailable | Error |

Table: Responses of GET checkProductOfferingQualification/{id}. {#tbl:checkProductOfferingQualification-id.get.md:responses}

{#page:break}
