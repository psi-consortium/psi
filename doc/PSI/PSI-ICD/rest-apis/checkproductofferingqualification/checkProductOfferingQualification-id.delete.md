<!--
    ATTENTION: This file was generated via gradle!
               Do NOT manually edit this file! Any such changes will be overwritten!
-->

# DELETE /checkProductOfferingQualification/{id}

**Absolute Path:** /productOfferingQualification/v2/checkProductOfferingQualification/{id}

**Summary:** Deletes a CheckProductOfferingQualification

## Parameters

| Name | Type | Required | Description |
| ------ | ------ | --- | ------------ |
| id | string | Yes | Identifier of the Resource |
| X-Correlation-ID | string | No | Correlation identifier of the processing. See PSI-ICD, chapter Observability. |
| traceparent | string | No | W3C Trace Context. See PSI-ICD, chapter Observability. |

Table: Parameters of DELETE checkProductOfferingQualification/{id}. {#tbl:checkProductOfferingQualification-id.delete.md:parameters}

## Responses

| Code | Description | Content |
|------|-------------|---------|
| 202 | Accepted | N/A |
| 204 | Deleted | N/A |
| 400 | Bad Request | Error |
| 401 | Unauthorized | Error |
| 403 | Forbidden | Error |
| 404 | Not Found | Error |
| 405 | Method Not allowed | Error |
| 409 | Conflict | Error |
| 500 | Internal Server Error | Error |
| 503 | Service Unavailable | Error |

Table: Responses of DELETE checkProductOfferingQualification/{id}. {#tbl:checkProductOfferingQualification-id.delete.md:responses}

{#page:break}
