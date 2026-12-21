<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# PATCH /checkProductOfferingQualification/{id}

**Absolute Path:** /productOfferingQualification/v2/checkProductOfferingQualification/{id}

**TOD Reference:** TOD-03-05-02-Update_Product_Offering_Qualification

**Summary:** Updates partially a CheckProductOfferingQualification

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| id | string | Yes | Identifier of the Resource |
| fields | string | No | Comma-separated properties to be provided in response |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of PATCH checkProductOfferingQualification/{id}. {#tbl:checkProductOfferingQualification-id.patch.md:parameters}

## Request Body

| Content Type | Reference |
|--------------|-----------|
| application/json | CheckProductOfferingQualification_MVO |
| application/merge-patch+json | CheckProductOfferingQualification_MVO |
| application/json-patch+json | JsonPatchOperations |
| application/json-patch-query+json | JsonPatchOperations |

Table: Request Body of PATCH checkProductOfferingQualification/{id}. {#tbl:checkProductOfferingQualification-id.patch.md:request_body}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 200 | Success | CheckProductOfferingQualification |
| 202 | Accepted | N/A |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 404 | Not Found | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 422 | Unprocessable Content | Error |
| 500 | Internal Server Error | Error |
| 501 | Not Implemented | Error |
| 503 | Service Unavailable | Error |

Table: Responses of PATCH checkProductOfferingQualification/{id}. {#tbl:checkProductOfferingQualification-id.patch.md:responses}

{#page:break}
