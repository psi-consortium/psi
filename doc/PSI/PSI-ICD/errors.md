=begin

# Errors and Validation

=end

A server that can check a request synchronously, before it answers, refuses a request that fails a check at once, with an HTTP error status and an error in the body, and creates or changes nothing; for a business rule, the server may instead create the resource already in its failed state.
Where a request is processed asynchronously, e.g. a quote, a problem may come up only after the server has created the resource; the server then answers with the reason for the problem in the resource itself (see [Refusal after the Answer](#refusal-after-the-answer)).
This chapter describes both options, following Part 1 of the TMF630 REST API Design Guidelines.
It applies to the PSI APIs that follow the rules for deviations from TM Forum APIs (as defined by ADR048): PSID648 Quote Management, PSID679 Product Offering Qualification, and the other PSI APIs once it is decided, for each API, to align it with the rules of ADR048; until then, their OpenAPI definitions apply.
A PSI API taken over from a MEF (Mplify) API, e.g. PSID143 Performance Monitoring (MEF W143), is not aligned: it keeps the error handling of that API.

## HTTP Status

A server answers a request that it does not accept with one of the following statuses:

| Status | When |
|---|---|
| `400` | The request does not conform to the OpenAPI definition of the operation, e.g. a required attribute is missing, a value has the wrong type or is not one of the values of an enumeration, or a query parameter is invalid; or a product configuration in the request does not conform to the product schema of its product type, e.g. a characteristic has a value that the schema does not allow. |
| `401` | The request carries no credentials, or invalid ones (see [Security Considerations](#security-considerations)). |
| `403` | The caller may not use the operation, or may not access the resource, e.g. a resource that another party created (see [Authorization and Data Visibility](#authorization-and-data-visibility)). |
| `404` | Applies to a request with the identifier of a resource in the path, when there is no resource with that identifier. A `GET` of a list that no resource matches is answered with `200` and an empty list, and a request whose body refers to an entity that does not exist, with `422` (or, on `POST`, by the resource created in its failed state). |
| `405` | The resource does not support the method, e.g. `PUT`, or the server does not offer the operation although the PSI API defines the method, e.g. the removal of a resource; the answer carries the header `Allow`, which lists the methods that the server offers for the resource (RFC 9110). |
| `409` | The current state of the resource does not allow the request, e.g. an attempt to change a resource in its final state. |
| `422` | The request conforms to the definitions, but a business rule prevents it, e.g. an offering that is not in the catalog of the server, or the request contains an attribute that the client may not set (see [Schema or Business Rule](#schema-or-business-rule)). |
| `500` | An unexpected error of the server; the client can try again later. |
| `501` | The request uses an optional feature that the server does not offer, e.g. JSONPath in an attribute selection, a filter or a JSON Patch Query, or a method that the server does not recognise at all. |
| `503` | The server is temporarily unavailable. |

Table: HTTP statuses. {#tbl:errors-http-status}

* A request that is answered with an error status (`4xx` or `5xx`) creates and changes nothing.
* Which status a server answers when several apply, e.g. to a change with an invalid body (`400`) of a resource that does not exist (`404`), is up to its implementation; the answer reports one of the problems and may name the others in *message*.
* A server, or an intermediary such as an API gateway, may also answer other statuses of TMF630 Part 1 that concern HTTP rather than the API, e.g. `406`, `413`, `414`, `415` (see [Changes with PATCH](#changes-with-patch)) or `429`; a client handles them as HTTP defines them.

### Schema or Business Rule

* A request that does not conform to a schema, i.e. to the OpenAPI definition of the operation or to the product schema of a product type, is answered with `400`: a check against the schemas alone finds the problem.
* A request that conforms to the schemas, but breaks a rule that the server checks against its data or the data of the provider, is answered with `422`, e.g. a product offering that is not in the catalog, a value that the product specification or the offering does not allow (a product specification may narrow the values of its product type, and an offering those of its product specification), or a product that is not in the product inventory: the server finds the problem by its rules and its data.

A server answers `422` to a request that contains:

* an attribute that the client may not set, e.g. the identifier of a resource, which the server assigns;
* an attribute that the OpenAPI definition does not define, unless it belongs to a subtype that the request names in *@type* and *@schemaLocation*;
* a characteristic that the product specification does not define.

Such an attribute or characteristic passes a check against the schemas, since neither the OpenAPI definitions of PSI nor the product schemas forbid additional properties, but it breaks a rule of the server.
To show the client clearly that its request contains something that is not allowed, the server refuses the request instead of ignoring it.
An attribute that the client may not set is answered with `422` also where a permission of the client decides it (see [Security Considerations](#security-considerations)); `403` concerns the operation or the resource as a whole.

## Changes with PATCH

A server accepts a change with the media type `application/json`, which it applies by the rules of JSON Merge Patch (RFC 7396), as TMF630 Part 1 requires.
The other media types that the OpenAPI definition of an API declares, e.g. `application/merge-patch+json`, `application/json-patch+json` or `application/json-patch-query+json`, are optional; a server that does not support the requested one answers `415`, with the header `Accept-Patch`, which lists the media types that it supports (RFC 5789).
A server that accepts a JSON Patch Query but does not support the JSONPath expression in it answers `501`.

## Refusal after the Answer

Some resources, e.g. a product offering qualification or a quote, are processed and may fail after the server has answered the request that created them.
Such a resource reports the failure with a final failed state; which state this is differs between the APIs and is given in the TOD of each API.

* A business rule that the server checks before its answer may be reported either with `422`, creating no resource, or by creating the resource already in its failed state; both are allowed, and a client handles both.
* A business rule that the server checks only later, e.g. when a provider refuses an item, puts the resource in its failed state, as does a problem that ends the processing, e.g. a provider that does not answer.

A resource that was created in its failed state, or failed later, carries the reason in its attribute for it, e.g. *terminationError* of the items of a qualification or *quoteErrorMessage* of a quote.
A negative result of processing is not an error: the processing ends successfully, and its result marks what cannot be done, e.g. a qualification of a product that cannot be delivered ends `done` with the result `red`.

## Error Body

The body of an error answer is an object of the schema `Error`, which every PSI API defines:

| Attribute | Content |
|---|---|
| *@type* | `Error`. |
| *code* | The code of the error (see [Error Codes](#error-codes)). |
| *reason* | A short text that explains the error and can be shown to a user, e.g. "Unknown product offering". |
| *message* | Optional: details that help to correct the request (see [Error Codes](#error-codes)). |
| *status* | Optional: an extension of the HTTP status. |
| *referenceError* | Optional: the URI of documentation that describes the error. |

Table: Error body. {#tbl:errors-error-body}

## Error Codes

This section is informative; only the HTTP status is normative.
PSI recommends the following values of *code*, so that implementations use the same ones.
A server may use other values; a client decides by the HTTP status and by the state of the resource, not by the code.

| Status | *code* | Meaning |
|---|---|---|
| `400` | `invalidQuery` | The query part of the URI is invalid, e.g. a negative *offset* or a parameter without a value. |
| `400` | `invalidBody` | The body is not JSON, does not conform to the OpenAPI definition of the operation, or a product configuration does not conform to the schema of its product type. |
| `401` | `missingCredentials` | No credentials were provided. |
| `401` | `invalidCredentials` | The credentials are invalid or have expired. |
| `403` | `accessDenied` | The caller may not use the operation or access the resource. |
| `404` | `notFound` | There is no resource with the identifier in the path. |
| `405` | `methodNotAllowed` | The resource does not support the method, or the server does not offer the operation. |
| `409` | `stateConflict` | The current state of the resource does not allow the request. |
| `415` | `unsupportedMediaType` | The body has a media type that the server does not support. |
| `422` | `missingProperty` | A property that a business rule requires is missing. |
| `422` | `invalidValue` | A property has a value that the definitions allow and a business rule does not. |
| `422` | `invalidFormat` | A property value does not have the format that a business rule expects. |
| `422` | `unexpectedProperty` | The request contains an attribute that the client may not set or that the OpenAPI definition does not define, or a characteristic that the product specification does not define. |
| `422` | `referenceNotFound` | An entity that the request refers to, e.g. a product offering or a product, does not exist for the server, or the caller may not access it. |
| `422` | `otherIssue` | Another business rule; *reason* and *message* explain it. |
| `500` | `internalError` | An unexpected error of the server. |
| `501` | `notImplemented` | The server does not offer an optional feature of the request, or does not recognise the method. |
| `503` | `serviceUnavailable` | The server is temporarily unavailable. |

Table: Error codes. {#tbl:errors-error-codes}

For `400` and `422`, *message* can start with the JSON Pointer (RFC 6901) of the property concerned, followed by a colon and the explanation, e.g. `/checkProductOfferingQualificationItem/0/productOffering/id: no product offering with this identifier in the catalog`.

A resource that the server creates in its failed state, or refuses after its initial `2xx` answer, carries the reason with a code, e.g. `referenceNotFound` for an unknown product offering.
The code and the text that explains it go into the attribute that the API gives for the reason, e.g. *id*, which PSI uses for the code, and *value* of a *terminationError* of an item of a qualification, or *code* and *reason* of a *quoteErrorMessage* of a quote.
The reasons for a negative result, e.g. *eligibilityResultReason* of a qualification, are business reasons of the provider, not errors; PSI does not define their codes.
