=begin

# TOD-03-06-Quote_Management

> The heading has to be included in the document including this document.

=end

The Quote Management task takes care of the handling of quotes requested by a customer from a PSS and answered by the provider of the quoted product offering.

A quote states the binding price and the terms of one specific, fully configured product offering before it is ordered: the price of each quote item and the total price (one-time and recurring charges), the contract terms (e.g. duration, renewal) and the period for which the quote is valid.
SLA information is not part of the quote itself; it is conveyed by the quoted product offering and the product characteristics.

**Position in the customer journey**

The quote completes the pre-order steps: the customer inquiry (see [TOD-03-01](#tod-03-01-customerinquirymanagement)) finds candidate offerings for a request, the product offering qualification (POQ, see TOD-03-05) confirms that the candidates are available and can be delivered, and the quote fixes the final price and terms of the selected offerings.

POQ and quote are both optional from the point of view of the interface, each on its own.
A product order (see [TOD-03-02](#tod-03-02-productordermanagement)) refers to the POQ and to the quote where they were done.
The starting point is a customer inquiry, the product catalog (the customer browses the catalog instead of stating requirements) or an existing product that is to be modified or terminated, and any of POQ and quote may be left out.

```plantuml
@startuml
left to right direction
skinparam rectangle {
  RoundCorner 15
}

rectangle "Customer inquiry\n(TOD-03-01)"                       as CI
rectangle "Product catalog\n(TOD-02-03, TOD-02-04)"             as CAT
rectangle "Existing product, modify / delete\n(TOD-05-03)"      as INV
circle " "                                                      as J
rectangle "POQ\n(TOD-03-05)"                                    as POQ
rectangle "Quote\n(TOD-03-06)"                                  as Q
rectangle "Product order\n(TOD-03-02)"                          as PO

CI  --  J
CAT --  J
INV --  J
J   --> POQ
POQ --> Q
Q   --> PO
J   ..> Q   : without POQ
POQ ..> PO  : without quote
J   ..> PO  : without POQ and quote
@enduml

```

![TOD-03-06: Quote Sequences](../../common/pixel.png){#fig:TOD-03-06-Quote_Sequences}

Whether a quote is required before an order is accepted is not defined by the interface; it may be required by the provider, by the governance of the PSS or by the PSS implementer, and it may depend on the product and on the provider's processes.

Who requests the quote is not defined by the interface either.
The customer may request a quote for an offering of its choice, or the PSS may request quotes on its own; which of the two a PSS does is a configuration left to the PSS implementer.

**Roles and interfaces**

The quote endpoints are implemented both by the PSS and by the provider's system:

* The customer, or another PSS, calls the endpoints of the PSS.
* The PSS calls the same endpoints on the provider's system via the PSS-PVD I/F, to forward the quote request and the customer's updates and to retrieve the provider's answer.
  The PSS therefore acts as the server towards the customer and as the client towards the provider.
* The provider informs the PSS about the changes of a quote (e.g. that it has been priced) by notifications via the Event Management API (see [TOD-01-02](#tod-01-02-eventmanagement)), and the PSS informs the customer in the same way.
* As for the product offering qualification, the PSS-PVD I/F is used in one direction only, from the PSS to the provider's system.
  The provider keeps its quotes in its own system and does not call the quote endpoints of the PSS.

```plantuml
@startuml
skinparam rectangle {
  RoundCorner 15
}

rectangle "Customer\n(or another PSS)"                     as C
rectangle "PSS\nQuote API (server)\nclient towards providers" as P
rectangle "Provider's system\nQuote API (server)"           as V

C -down-> P  : POST / PATCH / GET /quote
P -down-> V  : POST / PATCH / GET /quote\n(PSS-PVD I/F)
V .up.>   P  : notifications\n(Event Management)
P .up.>   C  : notifications\n(Event Management)
@enduml

```

![TOD-03-06: Quote Interfaces](../../common/pixel.png){#fig:TOD-03-06-Quote_Interfaces}

Every atomic product offering has exactly one provider.
A customer who wants to compare the offerings of several providers requests one quote per offering and selects among them.
The customer selects the product offering, and the offering determines the provider: the PSS forwards the quote request to the provider of the selected offering and does not search among the providers for one that fits better.
The governance of the PSS may, however, apply rules that filter the offerings before the customer sees them.

**Content of a quote request**

A quote is requested for a fully configured product.
If the inquiry left open characteristics that the provider needs to price the product (e.g. the frequency band), the customer sets them before requesting the quote.

The terms of a product (e.g. contract duration, renewal, charge period) are given in its product terms (*productTerm*).
The implementer MAY require equal terms for all quote items.

Prices are usually given in an ISO 4217 currency, but a PSS MAY also accept its own prepaid tokens (credits) as the currency of a quote and of the subsequent product order; the *unit* of a price then names the token instead of an ISO 4217 code.

**Data taken over from a POQ**

If a quote follows a POQ, the quote request can be built from the qualified items, so that the customer does not have to enter their data again.
Whether the GUI validates that the duplicated attributes are unchanged, or whether a user interface fills them in for the user from the POQ, is left to the implementer of the user interface.
The quote refers to the POQ in *productOfferingQualification*, and each quote item to the qualified item in *productOfferingQualificationItem*.

The following attributes of a qualified item are taken over into the quote item and SHOULD NOT be changed, so that the quote prices what has been qualified:

* *action* and *productOffering*;
* in *product*: *productSpecification*, the characteristics set in the POQ (*productCharacteristic*; their values are not changed, but characteristics that the POQ did not set may be added), *place* and, for the actions `modify` and `delete`, the identifier of the existing product (*id*);
* *quantity*;
* the structure of the items, i.e. nested items and their relationships (*qualificationItemRelationship* in the POQ, *quoteItemRelationship* in the quote);
* at the level of the request, *channel* and the customer in *relatedParty*.

The API interfaces themselves are not changed by this: the quote request remains a complete request that conforms to the PSID648 OpenAPI specification.
The taken-over attributes are duplicated in the quote request, i.e. sent again with their values from the POQ; the references to the POQ do not replace them.

**Bundles and several providers**

For a bundle offering composed by the PSS from offerings of one or several providers, the PSS decomposes the quote request into one quote request per bundled offering, sends each to its provider (or to another PSS in a distributed matchmaking) and aggregates the answers into one quote for the bundle offering.

```plantuml
@startuml
left to right direction
skinparam rectangle {
  RoundCorner 15
}

rectangle "Customer"                                                                       as C
rectangle "PSS\ndecomposes the request,\naggregates the answers\n(one currency, all or nothing)" as P
rectangle "Provider A\nquote for part 1"                                                   as A
rectangle "Provider B\nquote for part 2"                                                   as B
rectangle "Another PSS\n(distributed matchmaking)\nquote for part 3"                       as O

C --> P : quote for the\nbundle offering
P --> A
P --> B
P --> O
@enduml

```

![TOD-03-06: Quote Decomposition](../../common/pixel.png){#fig:TOD-03-06-Quote_Decomposition}

* Where POQs were done for the parts of a bundle, the quote can be requested once the POQs of all parts have been completed; it does not follow from them automatically.
  Since the POQ is optional, a quote can also be requested without a POQ before it.
* The PSS unifies the currency: the total price of the quote is given in one currency, also when the providers price their parts in different currencies.
  The choice of the currency and of the exchange rate is left to the PSS implementer.
* The PSS SHOULD unify the terms: the logic of unification is left to the PSS implementer.
* The quote succeeds only as a whole: if one part is rejected or not answered, the whole quote is `rejected`, and the reason names the part that failed.
  A part that its provider cannot offer with the common terms SHOULD fail as well.
  The PSS does not need to cancel the quotes of the other parts at their providers: a quote binds no one until it is accepted, and it can no longer be accepted after its validity period.

The same applies when the customer selects several offerings, from the catalog or from the results of an inquiry, and requests one quote with several quote items: each item is sent to the provider of its offering, and if one item fails, the whole quote fails.


**Changes to an existing product**

Quotes are also used for changes to an existing product.
A modification (`modify`) or termination (`delete`) of a product from the product inventory does not go through a customer inquiry.
It is a product order with the action `modify` or `delete`, which may be preceded by a POQ, by a quote, or by both; a quote answers e.g. the price of the change or the fee for a termination.

A modification changes the characteristics of the product, within the bounds that its product offering allows, or the product offering itself, e.g. an upgrade to another offering of the same provider.
The product specification and the provider of a product cannot be changed by a modification.
Replacing a product by one of another provider is the termination of the existing product and a new order, usually after a new customer inquiry.

**Synchronous and asynchronous processing**

A quote can be processed synchronously or asynchronously; the client states its expectation with *instantSyncQuote*:

* `true` - The server prices the quote at once and returns it in the response, in the state `approved` or, if it fails the business validation, `rejected`.
* `false` - The server stores the request and returns the quote in a state that is not final, `acknowledged` or `inProgress`; the pricing continues afterwards.
  This is the usual case when the provider needs time or human intervention to price the quote.

In both cases the quote is created and the server answers with `201` and the quote in the response; the state of the quote tells the client which answer it got.
Though *instantSyncQuote* signals the expectation of the client, the server may answer asynchronously when it cannot price the quote at once, and the client has to handle both answers (as for Check Product Stock, see [TOD-05-04-01](#tod-05-04-01-checkproductstock)).
A synchronous answer from the PSS requires that the PSS in turn obtains a synchronous answer from the provider (from each provider of a bundle offering).
In synchronous processing, the server answers within the HTTP request, before the HTTP timeout of the client.

For an asynchronous quote, the PSS learns the provider's answer from the provider's notifications, and the customer learns it from the notifications of the PSS (see [TOD-01-02](#tod-01-02-eventmanagement)); both can also view the quote at any time.
In asynchronous processing, to avoid long delays, the governance of the PSS can set in the profile of each provider or PSS the time it is given to return the priced quote (*responseTime*, see [TOD-01-01-02](#tod-01-01-02-updatepartyprofile)).
What the PSS does when the requested party has not answered in time is up to its implementation, e.g. it ends the quote `rejected`, naming the part that was not answered (see Bundles and several providers above).

The provider states for how long the quote is valid (*validFor*); the customer accepts or refuses the quote within that period, and an accepted quote is referenced by the product order.
After the validity period has ended, the quote stays in the state `approved` but can no longer be accepted; there is no separate state for an expired quote.
A product order cannot be requested with a quote whose validity period has ended, even if the quote was accepted.

**Quote lifecycle**

A quote and each of its quote items go through the following states, which are based on those of TMF648 with these changes:

* `declined` is not used;
* the TMF648 state `rejected`, in which the customer rejects the quote, is renamed to `refused`;
* `rejected` is used for a quote that failed the business validation, as for product orders.

| State          | Meaning                                                                                                                                                                                                                  | Processing     |
|------------------|--------------------------------------------------------------------|:------------:|
| `acknowledged` | The quote request has been received and stored by the server (PSS or provider), and its identifier has been returned to the client; the quote has not been priced yet. Set by the server (PSS or provider).            | async          |
| `inProgress`   | The quote is being priced; at the PSS this means that it has been forwarded to the provider (to every provider of a decomposed quote). Set by the server (PSS or provider).                                             | async          |
| `pending`      | The provider needs further information or an internal authorisation before it can price the quote. Set by the server (PSS or provider).                                                                                | async          |
| `approved`     | The quote is priced and valid for the period *validFor*; it waits for the customer's decision. Set by the server (PSS or provider); for a decomposed quote, the PSS sets it once all parts are approved. It stays `approved` after *validFor* has ended, but can then no longer be accepted. | sync and async |
| `accepted`     | The customer has accepted the quote within its validity period; it can be referenced by a product order. Set by the customer only.                                                                                      | sync and async |
| `refused`      | The customer refuses the quote, i.e. its price or terms. Set by the customer only.                                                                                                                                      | sync and async |
| `rejected`     | The quote failed the business validation, in the same way as a rejected product order, or a part of a decomposed quote failed; the reason is given in *quoteErrorMessage*. Set by the server (PSS or provider).          | sync and async |
| `cancelled`    | The customer withdrew the quote request before it was accepted or refused, also after it was priced (`approved`). Set by the customer only; the provider cannot cancel a quote, it rejects it.                        | sync and async |

Table: Quote States. {#tbl:quote-states}

`accepted`, `refused`, `rejected` and `cancelled` are final states; a quote in one of them cannot be updated and does not change its state any more.

As for product orders, only the customer cancels: it sets the state to `cancelled` in the PSS, and the PSS forwards the update to the provider.
A provider that cannot or will not price a quote does not cancel it but sets it to `rejected` with the reason in *quoteErrorMessage*.
The PSS cancels quotes at the provider only on behalf of the customer.

**Failure handling**

* A quote request that does not conform to the PSID648 schema is refused with `400`, and no quote is stored.
* A quote request that fails a business validation which the server can carry out at once (e.g. an unknown product offering) is refused with `422`, and no quote is stored.
* An error that is found only later, during the pricing (in particular by the provider), ends the quote in the state `rejected` with the reason in *quoteErrorMessage*, which names the failed quote items; it reaches the client in a notification and when the quote is viewed.
  In a synchronous quote both kinds of errors are found during the request.
  Business validation failures are e.g.:
  * an unknown or not accessible product offering,
  * a characteristic outside the bounds of the product specification or offering,
  * an item with action `modify` or `delete` without a reference to the existing product,
  * an item with action `modify` that changes the product specification or the provider,
  * characteristics that differ from the referenced POQ, if the implementation checks them (see *Data taken over from a POQ* above),
  * a part or item that its provider cannot offer with the common terms,
  * an offering that no provider of the PSS delivers (then no call reaches a provider).

  These validations are examples, not a closed list; the error messages returned for them (*reason*, *message*) are left to the implementer.
* If a part of a decomposed quote fails, the whole quote is `rejected`.
* An update that the current state of the quote does not allow, including any update of a quote in a final state and the acceptance of a quote whose validity period has ended, is refused with `409` and leaves the quote unchanged.

The PSS and the provider answer the quote operations with the following codes; a refused request carries an error with a code and the reason.

| Code  | Operations             | Meaning                                                                                                   |
|-------|------------------------|-----------------------------------------------------------------------------------------------------------|
| `201` | Create                 | The quote is created; it is returned in the state `acknowledged`, `inProgress`, `approved` or `rejected`. |
| `200` | Update, View, View All | The quote is updated, or the quote or a page of quotes is returned.                                      |
| `202` | Update                 | The update is accepted and processed afterwards; its result reaches the client in a notification.       |
| `400` | All                    | The request does not conform to the PSID648 schema, or a parameter is invalid; nothing is stored or changed. |
| `401` | All                    | The client is not authenticated.                                                                          |
| `403` | All                    | The client is not allowed to carry out the operation, e.g. on a quote of another customer.               |
| `404` | Update, View           | There is no quote with the given identifier.                                                             |
| `405` | All                    | The HTTP method is not allowed on the resource, e.g. the server does not offer the operation.             |
| `409` | Update                 | The current state of the quote does not allow the update; the quote is unchanged.                        |
| `422` | Create, Update         | The request fails a business validation that the server carries out at once (e.g. an unknown product offering, or a characteristic outside the bounds of the offering); nothing is stored or changed. |
| `500` | All                    | An error of the server; the client can retry later.                                                       |
| `501` | All                    | The server does not implement the operation.                                                              |
| `503` | All                    | The server is temporarily unavailable; the client can retry later.                                       |

Table: Quote Response Codes. {#tbl:quote-response-codes}

**Observability**

The requests and events of a quote carry the trace context and the correlation identifier as described in [PSI-ICD], Observability.

**Operations and endpoints**

```plantuml
@startuml

usecase "Quote Management"          as Task
rectangle "Create Quote"            as O1
rectangle "Update Quote"            as O2
rectangle "View Quote"              as O3
rectangle "View All Quotes"         as O4

Task  ..> O1    : <<includes>>
Task  ..> O2    : <<includes>>
Task  ..> O3    : <<includes>>
Task  ..> O4    : <<includes>>
@enduml

```

![TOD-03-06: Quote Management](../../common/pixel.png){#fig:TOD-03-06-Quote_Management}

|                     |  Customer  |  Provider  | Other PSS  | Governance |    PSS     |
|---------------------|:----------:|:----------:|:----------:|:----------:|:----------:|
| **Create Quote**    | \checkmark |            | \checkmark |            | \checkmark |
| **Update Quote**    | \checkmark |            | \checkmark |            | \checkmark |
| **View Quote**      | \checkmark |            | \checkmark |            | \checkmark |
| **View All Quotes** | \checkmark |            | \checkmark |            | \checkmark |

Table: Quote Management Matrix. {#tbl:quote-management-matrix}

Please note that each endpoint is implemented both by the PSS and by the provider's system.
The column PSS marks the calls of the PSS to the provider's system, where the PSS acts as the client (for an update, on behalf of the customer); another PSS calls the PSS in the role of a customer.
Besides these calls, the provider informs the PSS about changes of its quotes by notifications.

**eTOM Reference**

The task is based on the 1.1.9 process identifier from the eTOM.
