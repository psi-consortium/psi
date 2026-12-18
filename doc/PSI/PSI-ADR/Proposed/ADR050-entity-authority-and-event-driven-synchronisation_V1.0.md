# Entity Authority and Event-Driven Synchronisation

* ID: ADR-TBD
* Status: :proposed:
* Deciders: @cgr @do
* Date: 2026-12-18
* Version: 1.0
* Category: Architecture
* Supersedes: ADR014 - Asynchronous Workflow Approach

## Context and Problem Statement

ADR014 selected the TM Forum Event Management API (TMF688) for asynchronous communication between PSSs and providers.
This decision remains valid, including the possibility of using message queues internally without imposing a particular message queue technology on other systems.

However, ADR014 also envisages that the PSS and the provider maintain an order under the same ID and propagate changes to each other through events.
This leaves open which system is authoritative for the order, which system may change its attributes and how conflicting changes are resolved.
Even where a shared ID is globally unique, it does not identify the system responsible for the entity's lifecycle.

The same problem applies beyond asynchronous workflows such as orders, POQ, quotes and inquiries.
For example, a provider may offer its products through multiple PSSs, which may in turn make these offerings available to other PSSs.
Changes to the original offering need to be propagated to all affected systems without creating multiple independently maintained versions of the same offering.
At the same time, a PSS may act either as a broker of existing offerings or as a reseller creating offerings of its own, as described in the PSI terminology.
A provider without a suitable machine-to-machine interface shall still be able to participate through a PSS.

The aim of this decision record is to establish a clear responsibility for each entity exchanged via the PSI APIs, distinguish replication from the creation of new entities, and define the role of the Event Management API in keeping distributed systems synchronised.

## Decision Drivers

* Unambiguous identification of the authoritative system for each entity.
* Prevention of conflicting updates and ambiguous responsibility for state transitions.
* Support for provider-to-PSS and PSS-to-PSS communication without requiring a central authority for the entire ecosystem.
* Support for providers that make the same portfolio available to multiple PSSs.
* Clear distinction between brokerage and resale, including accountability for modified offerings.
* Support for providers without an API implementation.
* Support for local copies to enable matchmaking, aggregation and operation during temporary connectivity loss.
* Reliable recovery after communication failures without continuous busy-waiting.
* Alignment with the RESTful approach and TM Forum Open API design principles adopted by PSI.
* Reuse of the Event Management API and independence from internal message queue technologies.
* Protection of commercial and operational information across organisational boundaries.

## Considered Options

* Shared entity IDs and bidirectional state synchronisation (approach envisaged in ADR014).
* Independent entities in each system with explicit cross-system mappings.
* Centralised entity authority at a PSS or shared registry.
* Distributed entity authority with server-assigned IDs and event-driven synchronisation.

## Decision Outcome

Chosen option: *Distributed entity authority with server-assigned IDs and event-driven synchronisation*, because it establishes a single source of truth for each entity while allowing multiple independent systems to manage and exchange entities.

The decision to use the TM Forum Event Management API in ADR014 is retained and extended to the synchronisation of entities in general, including catalog and inventory entities.
The shared-ID, bidirectional state synchronisation approach of ADR014 is superseded.

### Entity Identity and Authority

* The server on which an entity is created shall assign its `id` and `href`.
  A client shall not assign these attributes when creating an entity via a PSI API.
* The `href` shall identify the authoritative API resource and shall be preserved when the entity is copied or exposed by another system.
  The `id` is interpreted within the namespace of the authoritative resource; it shall not be assumed to be globally unique.
* The authoritative system shall be the only system that commits changes to the entity's canonical state, including its creation, modification and deletion.
  It shall validate requests, enforce access rights and apply the relevant lifecycle rules.
* Other systems may retrieve the entity and maintain local copies.
  Such copies do not constitute newly created PSI entities and shall preserve the original identity.
  Internal database identifiers may be used for implementation purposes but shall not replace the original `id` or `href` in exchanged representations.
* A system that wishes to initiate a change shall submit an authorised request to the authoritative server using the applicable API operation (e.g. `PATCH` or a dedicated lifecycle operation).

### Event-Driven Synchronisation

A system exposing authoritative entities to other systems shall implement the Event Management API for publishing relevant creation, update, state change and deletion notifications to authorised subscribers.
This applies to both PSSs and provider systems, according to the entities for which they are authoritative.
Systems consuming these notifications shall implement the corresponding receiving functionality.

The purpose of an event is to inform interested systems about a fact that has already been committed by the authority.
Events shall not be used to overwrite authoritative entities on another system or to implicitly request a business operation.
A consumer may update its local copy from an authenticated event if the payload and freshness information are sufficient, or retrieve the current representation from the authority using the `href`.

### Retrieval and Synchronisation of Provider Catalogs

The provider maintains its specifications and offerings in its own system.
A PSS retrieves the relevant portfolio and may store local copies for matchmaking and other internal processes.
Once the provider changes an offering, it notifies the subscribed PSSs through the Event Management API.

```plantuml
@startuml
title Provider Catalog - Retrieval and Synchronisation
participant "Provider (authority)" as Provider
participant "PSS A" as A
participant "PSS B" as B

autonumber
A -> Provider : Register event subscription
Provider --> A : Subscription confirmed
B -> Provider : Register event subscription
Provider --> B : Subscription confirmed
A -> Provider : GET /productOffering
Provider --> A : Offering (id: 42, href: https://provider.eu/.../42)
B -> Provider : GET /productOffering
Provider --> B : Offering (id: 42, href: https://provider.eu/.../42)
note over A, B : Store local copies with original identity
... some time later ...
Provider -> Provider : Commit offering update
Provider -> A : Event API: offering changed (href)
A --> Provider : Ack
Provider -> B : Event API: offering changed (href)
B --> Provider : Ack
A -> Provider : GET /productOffering/42
Provider --> A : Current offering
B -> Provider : GET /productOffering/42
Provider --> B : Current offering
note over A, B : Refresh local copies
@enduml
```

### Orders and Asynchronous Workflows

When a PSS places an order with a provider, the provider creates the order and returns its identity to the PSS.
The provider is authoritative for that order and notifies the PSS when its state changes.
The PSS may maintain a local copy and notify the customer accordingly.
If the customer requests cancellation, the PSS submits a cancellation request to the provider rather than marking the provider's order as cancelled itself.

A customer-facing order created separately by the PSS (for example to aggregate orders with multiple providers), is a distinct entity with its own identity and lifecycle.
The PSS may derive its state from the underlying provider orders according to its business rules.
The mapping between those orders shall be maintained by the PSS.
This also applies to inquiries and other workflows, with authority determined by the system that creates the respective entity rather than by a fixed PSS or provider role.

```plantuml
@startuml
title Order Process - Multiple Providers

actor Customer
participant PSS
participant "Provider A" as ProvA
participant "Provider B" as ProvB

autonumber

group Event subscriptions
    PSS -> ProvA : Register event subscription
    ProvA --> PSS : Subscription confirmed
    PSS -> ProvB : Register event subscription
    ProvB --> PSS : Subscription confirmed
end

Customer -> PSS : POST /productOrder (two offerings)
PSS -> PSS : Create customer order\n(id: 123, state: pending)
PSS --> Customer : 201 Created\n(href: https://pss.eu/.../123, state: pending)

par Order from Provider A
    PSS -> ProvA : POST /productOrder\n(Offering A, no order id or href)
    ProvA -> ProvA : Create order (id: 567, state: pending)
    ProvA --> PSS : 201 Created (href: https://provider-a.eu/.../567)
    PSS -> PSS : Associate provider order with customer order
else Order from Provider B
    PSS -> ProvB : POST /productOrder\n(Offering B, no order id or href)
    ProvB -> ProvB : Create order (id: 890, state: pending)
    ProvB --> PSS : 201 Created (href: https://provider-b.eu/.../890)
    PSS -> PSS : Associate provider order with customer order
end

note over PSS
    Customer order: https://pss.eu/.../123
    Associated provider orders:
    * https://provider-a.eu/.../567
    * https://provider-b.eu/.../890
end note

... some time later ...

ProvA -> ProvA : Confirm order (acknowledged)
ProvA -> PSS : Event API: order state changed (567)
PSS --> ProvA : Ack
PSS -> PSS : Update local copy of provider order
PSS -> PSS : Recalculate customer order state
note right of PSS : Provider B is still pending.\nOverall order remains pending.

... some time later ...

ProvB -> ProvB : Confirm order (acknowledged)
ProvB -> PSS : Event API: order state changed (890)
PSS --> ProvB : Ack
PSS -> PSS : Update local copy of provider order
PSS -> PSS : Set customer order to acknowledged
PSS -> Customer : Notify confirmed state

@enduml
```

The same principle applies where a PSS is the authoritative server: the provider submits authorised requests to the PSS and subscribes to changes as necessary.

### Providers Without API Access

A PSS may offer providers an HMI, file import or another mechanism to create and maintain catalog and inventory entries within the PSS.
In this case, the PSS assigns the IDs and `href`s and becomes the authoritative system for these PSI entities.
The provider remains identified in the relevant party relationships and retains its business responsibilities.
The PSS shall publish changes to these entities through its Event Management API when they are exposed to other systems.

```plantuml
@startuml
title Provider Without API Access
actor "Provider staff" as Staff
participant "Hosting PSS (authority)" as Host
participant "Other PSS" as Peer

autonumber
Staff -> Host : Enter or import offering via HMI
Host -> Host : Create offering with local id and href
Host --> Staff : Offering created
Peer -> Host : Register event subscription
Host --> Peer : Subscription confirmed
Peer -> Host : GET /productOffering
Host --> Peer : Offering (id: 81, href: https://pss-a/.../81)
... some time later ...
Staff -> Host : Update offering via HMI
Host -> Host : Validate and commit update
Host -> Peer : Event API: offering changed (href)
Peer -> Host : GET /productOffering/81
Host --> Peer : Current offering
@enduml
```

### Brokerage and Resale

When a PSS exposes information obtained from another system, it shall distinguish the following two cases at the level of each entity.
A PSS may act as a broker for some entities and a reseller for others.

#### Broker Mode

The PSS exposes the original entity without modifying its attributes, except for adding its own party reference with the role of broker to `relatedParties`.
The original `id`, `href`, related parties and references shall be preserved.
The broker addition is contextual information in the exposed representation, not a change to the authoritative record.
The broker shall not publish it as an authoritative change or send it back as a modification of the original record.
Local accreditation, pool membership, visibility decisions and matchmaking metadata may be maintained separately, without changing the externally exposed entity.
If onward disclosure is not authorised, the entity shall not be forwarded; the broker shall not silently alter its business attributes to make it suitable for disclosure.

```plantuml
@startuml
title Broker Mode - Preserve Original Entity Identity
participant "Provider (authority)" as Provider
participant "Broker PSS" as Broker
participant "Other PSS" as Consumer

autonumber
Broker -> Provider ++: GET /productOffering/42
return Offering (id: 42, href: provider/.../42)
Consumer -> Broker ++: GET available offerings
return Original offering + broker relatedParty
note over Provider, Consumer : Same id and href; business attributes unchanged
... some time later ...
Provider -> Provider : Commit offering update
Provider -> Broker : Event API: offering changed (href)
Broker -> Consumer : Event API: offering changed (href)
Consumer -> Broker ++: GET /productOffering/42
Broker -> Provider ++: GET /productOffering/42
return Current authoritative offering
return Current authoritative offering
@enduml
```

#### Reseller Mode

If a PSS wishes to modify the business attributes of an externally sourced entity (e.g. price, validity, characteristics or service level specification of an offering), it shall create a new entity under its own authority.
The new entity receives an ID and `href` assigned by the PSS and shall represent the PSS in the appropriate provider or supplier role, as applicable.
The PSS shall maintain the relationship to the original entity internally, including the information required to manage its upstream dependencies and fulfil its commitments.
The relationship need not be disclosed to downstream systems unless required by the applicable business process, contract or data model.
Unmodified referenced entities may retain their original identities; it is not necessary to duplicate an entire specification hierarchy merely because the offering changes.

Changes to upstream entities shall be assessed by the reseller.
They shall not automatically overwrite the reseller's own entities or alter existing contractual commitments.
The reseller shall publish events for changes committed to its own entities.

```plantuml
@startuml
title Reseller Mode - Create a New Entity
participant "Provider (upstream authority)" as Provider
participant "Reseller PSS (downstream authority)" as Reseller
participant "Other PSS" as Consumer

autonumber
Reseller -> Provider ++: GET /productOffering/42
return Offering (id: 42, href: https://provider/.../42)
Reseller -> Reseller : Create modified offering (e.g. different price)
note over Reseller : Assign id: 91, href: https://pss/.../91\nMaintain internal mapping to https://provider/.../42
Consumer -> Reseller ++: GET /productOffering/91
return Reseller offering (id: 91, href: https://pss/.../91)
... some time later ...
Provider -> Reseller : Event API: upstream offering changed
Reseller -> Provider ++: GET /productOffering/42
return Current upstream offering
Reseller -> Reseller : Assess impact on own offering
opt Own offering needs modification
    Reseller -> Reseller : Commit change to offering 91
    Reseller -> Consumer : Event API: reseller offering changed
end
@enduml
```

## Compliance

* Update the PSI-ICD and applicable API schemas to define server-assigned `id` and `href`, canonical identity, reference handling and the distinction between creation and replication.
* Define which entity types and lifecycle events are exposed by each authoritative API and the corresponding Event Management API subscriptions.
* Include sequence diagrams for provider catalog retrieval, asynchronous orders, providers without APIs, brokerage and resale in the ICD.
* Review existing records and integrations for shared IDs, push-based catalog creation and bidirectional state propagation, and define a migration strategy that preserves existing references and avoids duplicate identities.

## Pros and Cons of the Options

### Shared Entity IDs and Bidirectional State Synchronisation

This option retains the shared identity and state propagation approach illustrated in ADR014.
Systems maintain copies of the same entity and exchange updates in both directions.
A conflict resolution mechanism or agreed ownership of individual attributes would be needed where multiple systems can commit changes.

* Good, because a common ID simplifies correlation of records.
* Good, because each system can maintain its own local representation and continue processing during communication outages.
* Bad, because a common ID does not establish a source of truth or a route to the authoritative record.
* Bad, because concurrent changes, message ordering and feedback loops require additional coordination.
* Bad, because allowing clients to assign IDs requires changes to APIs that assume server-assigned identities.
* Bad, because the distinction between replication and creation of a commercially distinct entity remains ambiguous.

### Independent Entities in Each System With Explicit Cross-System Mappings

Each system creates its own entity, assigns its own ID and maintains a mapping to corresponding entities in other systems.
Events inform the other systems of changes relevant to their own records.
This resembles the separate-order-ID approach considered in ADR014 for the TM Forum API Hub, but does not require the use of API-specific hubs.

* Good, because each system retains control over its own entities and can expose a different lifecycle or commercial representation.
* Good, because the approach is useful where distinct contractual relationships or business processes exist (e.g. reseller orders).
* Bad, because even transparent brokerage would create additional identities for the same offering.
* Bad, because mappings and synchronisation logic are required at every integration boundary.
* Bad, because multiple copies of the same portfolio become difficult to recognise across a network of PSSs.
* Bad, because a mapping does not resolve conflicting claims over the same business facts or physical capacity.

### Centralised Entity Authority

A designated PSS or shared registry creates and manages all entities and other participants interact with that authority.
This can be suitable for an individual broker platform or for providers without their own API implementations.

* Good, because a central authority simplifies identification, governance and consistency of the managed entities.
* Good, because providers can participate without hosting the complete set of APIs.
* Bad, because providers and PSSs become dependent on a common central system.
* Bad, because cross-PSS coordination requires agreement on the central authority and its governance.
* Bad, because the central system becomes a critical availability and scalability dependency.
* Bad, because it may require disclosure of data that independent parties would otherwise manage privately.

### Distributed Entity Authority With Event-Driven Synchronisation (Chosen Option)

Each entity has exactly one logical authority, but different entities may be managed by different PSSs or providers.
Copies retain their authoritative identity and modified business representations become new entities.

* Good, because the authority and the endpoint for retrieving the canonical entity are unambiguous.
* Good, because changes are committed at a single authority, avoiding multi-writer conflicts over the same canonical record.
* Good, because providers can maintain one portfolio and expose it to multiple authorised PSSs.
* Good, because brokerage, resale and hosted provider entries follow the same identity rules.
* Good, because local copies enable efficient matchmaking and reduce the need for repeated network requests.
* Good, because the existing Event Management API decision can be reused for all relevant entity changes.
* Bad, because providers hosting authoritative entities must implement suitable retrieval and event publication interfaces.
* Bad, because stable authoritative URLs, access rights and cross-system references require explicit operational agreements.

A pull-only variant of the chosen option was also considered.
It would simplify provider implementations but would require periodic polling or retrieval on demand and would not reliably inform PSSs of asynchronous changes, newly available offerings or withdrawn entities in a timely manner.
It is therefore not selected as the normal integration model, although targeted retrieval remains necessary for initial synchronisation and recovery.

## Security Considerations

The `href` identifies the claimed authoritative resource but does not authenticate the publisher or grant access to it.
The receiving system shall verify the authority against trusted, accredited systems and enforce the applicable authentication and authorisation rules.
Arbitrary external URLs shall not be dereferenced automatically without validation.
Identifiers shall not be treated as secrets or as a substitute for access control.

Event subscriptions shall be authorised and restricted to relevant entities and events.
The authority shall prevent disclosure of customer information, commercially sensitive offerings and operational data to unrelated subscribers.
Notification recipients shall authenticate event senders and validate the event's relationship to the claimed authority.
Relayed events shall preserve verifiable provenance under the agreed trust model.

Integrity is improved by restricting canonical changes to one authority and distinguishing local copies from newly created entities.
This does not prevent an authorised or compromised authority from publishing incorrect data.
Availability depends on both authoritative API access and the notification mechanism; local copies can mitigate read outages but cannot replace the authority for operations that require current state.
Recovery mechanisms shall be designed to avoid excessive retry traffic and replay abuse.
