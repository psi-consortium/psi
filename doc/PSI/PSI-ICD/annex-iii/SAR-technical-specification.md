## Conventions

**Attribute role** — who sets the value:

| Marker | Meaning |
|---|---|
| `D` | set by the **seller** when publishing the specification |
| `C` | supplied by the **buyer** at order time, within the declared domain |
| `C!` | supplied by the buyer, **mandatory** — the order is incomplete without it |
| `D*` | the seller sets the value **based on another attribute**, as stated in the dependency table, or **at delivery**, once the value is known |

Table: Attribute role markers. {#tbl:spec-role-markers}

Values known only at delivery, such as the observation time or the actual
viewing angles of a sample, are not yet attributes of the model; where the text
refers to them they are marked `D*`. Whether the model should carry them is
[open question 14](#mm-open-questions).

**Cardinality** — an attribute with no stated cardinality is **mandatory**
(exactly one value). `[0..1]` and `[0..*]` mark optional attributes; `[1..*]`
marks a mandatory multi-valued one. An attribute that is mandatory for one
sensor type only is marked `[0..1]` and carries the rule "mandatory when
`sensorType = …`" in its dependency table.

**Domain** — the domain of a `Duration` attribute is orientation, not an
enforceable bound ([Duration ranges](#tax-range-not-constraint)). Domains with
non-integer bounds cannot be stated in a TMF620 catalogue as it stands
([Non-integer range bounds](#tax-non-integer-bounds)).

**The "Source" column** states where the attribute came from: which document,
which vendor's product, or which physical property. Confidence markers:

| Marker | Meaning |
|---|---|
| `FV` | attribute and domain confirmed in a document we read |
| `PV` | attribute confirmed, **domain estimated** from observed market values |
| `NV` | attribute inferred, with no confirmation in a normative document |

Table: Source confidence markers. {#tbl:spec-confidence-markers}

Where confidence differs between enum values, the enum table gives a `Source`
for each code. Attribute-level source entries refer to that table rather than
assigning one marker to the whole domain. A marker applies to the claim it
accompanies: confirmation of a code's meaning does not also verify mappings
or constraints defined by this model. Normalized code spellings are identified
in the source notes.

## Model structure

The model describes **one product specification** in the TM Forum sense: the
full namespace of characteristics of a SAR or optical imaging service, from
which a given offering selects a subset and narrows the domains.

The two sensor types share one model. Where a class holds both shared and
sensor-specific attributes, it is an abstract base class with a `Sar*` and an
`Optical*` subclass, selected by `sensorType`. Where only SAR has specific
attributes, the base class has a `Sar*` subclass only, and optical products
use the base class itself.

### Class inventory

| Class | Kind | Cardinality at root | What it describes |
|---|-|---|--|
| `EoProductSpecification` | main | — | root: classification and identity labels |
| `AccessProfile` | abstract | `1..2` | how the product is obtained |
| `ArchiveAccess` | subtype | — | access to the archive |
| `TaskingAccess` | subtype | — | ordering new acquisitions |
| `TaskingTier` | value type | `1..*` in `TaskingAccess` | one tasking service tier |
| `AcquisitionPattern` | abstract | `1..*` in `TaskingAccess` | acquisition rhythm |
| `SingleAcquisition` | subtype | — | one-off acquisition |
| `StereoAcquisition` | subtype | — | stereo or tri-stereo acquisition of one target |
| `RecurringAcquisition` | subtype | — | recurring acquisitions |
| `ContinuousAcquisition` | subtype | — | standing access over a period |
| `MemberConstraint` | value type | `0..1` in `RecurringAcquisition` | conditions between the acquisitions of a set |
| `SarMemberConstraint` | sensor subtype | — | SAR conditions between members: pass geometry, baselines, phase |
| `OpticalMemberConstraint` | sensor subtype | — | optical conditions between members: view and illumination |
| `RevisitProfile` | group | `1` | how often the target can be revisited |
| `TargetProfile` | group | `1` | what the buyer points at, and within which limits |
| `ServiceArea` | value type | `0..*` in `TargetProfile` | one included or excluded area of the declared reach |
| `TimePeriod` | value type | `0..1` in `TargetProfile` | an absolute time interval |
| `SensorProfile` | abstract | `1` | instrument physics |
| `SarSensorProfile` | sensor subtype | — | radar instrument |
| `OpticalSensorProfile` | sensor subtype | — | optical instrument |
| `SpectralBand` | value type | `0..*` in `OpticalSensorProfile` | one spectral band |
| `AcquisitionProfile` | abstract | `1` | acquisition geometry |
| `SarAcquisitionProfile` | sensor subtype | — | radar acquisition geometry |
| `OpticalAcquisitionProfile` | sensor subtype | — | optical viewing geometry and scene conditions |
| `CoverageGeometry` | abstract | `1` in `AcquisitionProfile` | spatial extent |
| `SwathCoverage` | subtype | — | swath-based coverage |
| `SceneCoverage` | subtype | — | scene-based coverage |
| `Resolution` | value type | `1..*` | resolution, one or more entries per axis (optical: per band set and axis) |
| `ProcessingProfile` | abstract | `1` | what was done to the signal |
| `SarProcessingProfile` | sensor subtype | — | radar processing |
| `OpticalProcessingProfile` | sensor subtype | — | optical processing |
| `StandardConformance` | value type | `0..*` in `ProcessingProfile` | conformance to a standard |
| `QualityProfile` | group | `0..1` | root of the quality block |
| `RadiometricQuality` | abstract subgroup | `1` in `QualityProfile` | radiometric quality |
| `SarRadiometricQuality` | sensor subtype | — | noise floor, ambiguities |
| `OpticalRadiometricQuality` | sensor subtype | — | signal-to-noise, thermal noise |
| `GeometricQuality` | subgroup | `1` in `QualityProfile` | geometric quality |
| `SarGeometricQuality` | sensor subtype | — | side lobes, buyer-supplied control points |
| `InterpretabilityQuality` | subgroup | `0..1` in `QualityProfile` | interpretability |
| `SarInterpretabilityQuality` | sensor subtype | — | information density |
| `QualityQualifier` | value type | `1..3` in `QualityProfile` | basis and aggregation of one group of quality figures |
| `RadiometricFigure` | value type | `2` in `RadiometricQuality` | radiometric value with its sigma multiplier |
| `SnrFigure` | value type | `0..*` in `OpticalRadiometricQuality` | signal-to-noise ratio at a reference |
| `NedtFigure` | value type | `0..*` in `OpticalRadiometricQuality` | noise-equivalent temperature difference at a reference |
| `GeolocationAccuracy` | value type | `1` in `GeometricQuality`, `0..1` in `SarGeometricQuality` | geolocation accuracy with qualifiers |
| `GcpSet` | value type | `0..1` in `SarGeometricQuality` | buyer-supplied control points |
| `DeliveryProfile` | group | `1` | how the product reaches the buyer |
| `AssetLayer` | value type | `1..*` in `DeliveryProfile` | one raster layer |
| `FileFormatSpec` | value type | `1..*` in `DeliveryProfile` | one pairing of file format and metadata standard |
| `CompositeProfile` | group | `0..1` | parameters of a product combining several captures: temporal composite or mosaic |
| `LicensingProfile` | group | `1` | legal terms |
| `SceneReference` | value type | `0..*` in `ArchiveAccess` | pointer to an archive scene |

Table: Class inventory. {#tbl:spec-class-inventory}

### Subtype selectors

Four attributes select a subclass and **thereby** settle which attributes apply:

| Attribute | Class | Values → subtype |
|---|---|---|
| `sensorType` | `SensorProfile`, `AcquisitionProfile`, `ProcessingProfile`, `RadiometricQuality`, `InterpretabilityQuality`, `MemberConstraint`, `GeometricQuality` | `SAR` → `Sar*` · `OPTICAL` → `Optical*`. `GeometricQuality` and `InterpretabilityQuality` have a `SAR` subtype only; optical products use the base classes |
| `accessMode` | `AccessProfile` | `ARCHIVE` → `ArchiveAccess` · `TASKING` → `TaskingAccess` |
| `patternType` | `AcquisitionPattern` | `SINGLE` → `SingleAcquisition` · `STEREO` → `StereoAcquisition` · `RECURRING` → `RecurringAcquisition` · `CONTINUOUS` → `ContinuousAcquisition` |
| `collectionStrategy` | `CoverageGeometry` | `SPOTLIGHT`, `SLIDING_SPOTLIGHT`, `FRAME` → `SceneCoverage` · `STRIPMAP`, `PARALLEL_STRIPMAP`, `SCANSAR`, `TOPSAR`, `PUSHBROOM`, `CONICAL_SCAN`, `WHISKBROOM` → `SwathCoverage` |

Table: Subtype selectors. {#tbl:spec-subtype-selectors}

`productType` is **not** a subtype selector. It is a classifier: it makes some
attributes inapplicable, but the attribute sets for different values overlap
heavily, so it creates no subclasses.

## Root class: EoProductSpecification

The root of the model. Carries the product classification and the labels by
which a buyer finds it in a catalogue.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-----------|------|----------|---|----------|
| `sensorType` | enum | `SAR` \| `OPTICAL` | `D` | Sensor family. **Subtype selector** for the sensor-specific classes |
| `productType` | enum | see [ProductType](#spec-producttype) | `D · C` | **Main classifier.** For SAR it encodes three things at once: whether phase is preserved, the geometry the pixels sit in, and whether terrain relief was accounted for |
| `constellation` | String `[0..1]` | open domain | `D` | Name of the constellation the product comes from. |
| `platform` | String `[0..*]` | open domain | `D` | Spacecraft the product comes from; empty means any spacecraft of the constellation. |
| `instrument` | String `[0..*]` | open domain | `D` | Instruments the product comes from. |
| `resolutionClass` | enum `[0..1]` | `F` \| `H` \| `M` | `D` | ESA resolution class for `GRD` products, setting the degree of multi-looking applied. Distinguishes `IW_GRDH` from `IW_GRDM` |
| `copernicusCMClass` | enum `[0..1]` | `VHR1` \| `VHR2` | `D` | Copernicus Contributing Mission class |
| `systematicProduction` | Boolean | `true` \| `false` | `D` | Whether the product is generated for **every** acquisition or only on demand |
| `dataType` | enum `[0..1]` | `RAW` \| `COMPLEX` \| `AMPLITUDE` \| `PHASE_HISTORY` \| `GEOPHYSICAL` | `D*` | Class of data in the file |
| `processingLevel` | enum | `L0` \| `L1A` \| `L1B` \| `L1C` \| `L2` \| `L3` | `D*` | Normalized processing level; sensor-specific meanings and assignments defined below |
| `geophysicalVariable` | enum `[0..1]` | see [GeophysicalVariable](#spec-remaining-enumerations) | `D` | Which geophysical variable the product carries — an L2 ocean wind field as much as an L3 backscatter composite |
| `resolution` | `Resolution` `[1..*]` | see `Resolution` | `D` | Resolution, one or more entries per axis (optical: per band set and axis) |

Table: EoProductSpecification attributes. {#tbl:spec-eoproductspecification-attributes}

**Dependencies and provenance**

| Attribute | Depends on | Source |
|---|---|---|
| `sensorType` | selects `Sar*` or `Optical*` subclasses | `FV` OGC 10-157r4, element `eo:sensorType` |
| `constellation` / `platform` / `instrument` | `platform` and `instrument` name members of `constellation` | `FV` STAC common metadata `constellation`, `platform`, `instruments` |
| `productType` | SAR: sets `dataType`, `processingLevel` and `geometryProjection`, and narrows `terrainHandling`. Optical: sets the analytic radiometry and normalized `processingLevel`, and restricts geometry/terrain to permitted combinations — [mapping](#spec-producttype-dependent-fields) | SAR: `FV` STAC `product:type`; values collected from ESA, ICEYE, Capella, ASF. Optical: per-value sources in [ProductType](#spec-producttype); `NV` normalized processing mappings |
| `resolutionClass` | applicable **only** when `productType = GRD` | `FV` Sentinel-1 SAR Technical Guide, Level-1 Product Formatting |
| `copernicusCMClass` | — | `NV` ICEYE, row *ESA Copernicus Contributing Mission Class*. **ESA does not publish the class thresholds** — a label quoted from the vendor |
| `systematicProduction` | — | `FV` SentiWiki: S1 `GRD` produced systematically, `SLC` only for selected modes and areas |
| `dataType` | mandatory when `sensorType = SAR`; follows from `productType` — [mapping](#spec-producttype-dependent-fields) | `FV` follows from product physics |
| `processingLevel` | follows from `productType` for both sensor types — [mapping](#spec-producttype-dependent-fields) | `NV` normalized assignments constructed by this model. SAR equivalents of `L1A`/`L1B`/`L1C` are our own construction; optical assignments follow the EOSDIS definitions, except `VISUAL_ORTHO`, whose `L1B` is the closest fit |
| `geophysicalVariable` | SAR: present exactly when `dataType = GEOPHYSICAL`, at `L2` and `L3` alike. Optical: not applicable to the currently defined image product types. Derived optical variables are deferred to a future extension | `PV` SAR values collected from market products; `NV` optical scope restriction |
| `resolution` | — | `NV` structure of this model; sources of the figures under `Resolution` |

Table: EoProductSpecification dependencies and provenance. {#tbl:spec-eoproductspecification-dependencies}

## Product access

### AccessProfile *(abstract)*

Cardinality `1..2` at the root: a product sold **both** from the archive **and**
through tasking has two instances, one of each subtype.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|--|-|---|
| `accessMode` | enum | `ARCHIVE` \| `TASKING` | `D · C` | Subtype selector |

Table: AccessProfile attributes. {#tbl:spec-accessprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `accessMode` | selects the subtype; every attribute of both subtypes depends on it structurally | `FV` the distinction is present in all vendors reviewed |

Table: AccessProfile dependencies and provenance. {#tbl:spec-accessprofile-dependencies}

### ArchiveAccess {#spec-archiveaccess}

Access to scenes that **already exist**.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------------------------|-------------------|-----------------|----|------------|
| `orderingMode` | enum `[1..*]` | `BY_SCENE` \| `BY_CONSTRAINT` | `D` | How the buyer **names** what they want: by pointing at named scenes, or by stating an area and a period |
| `standingAccess` | Boolean | `true` \| `false` | `D` | Whether a standing claim on an area is possible, receiving new scenes as they arrive instead of ordering each time |
| `catalogueInterface` | enum `[1..*]` | `STAC_API` \| `OGC_CSW` \| `OGC_API_RECORDS` \| `VENDOR_API` \| `WEB_UI_ONLY` | `D` | How to search the archive **before** purchase; decides whether discovery can be automated |
| `archiveDepthFrom` | Date | date | `D` | How far back the vendor's archive reaches |
| `includesHistoricalArchive` | Boolean | `true` \| `false` | `D` | Whether **this product** grants access to that full depth, or only to scenes created after purchase |
| `archiveUpdateLatency` | `ServiceCommitment` | 1 h – 30 d | `D` | From the **end of sensing** until the scene is **discoverable and orderable** in the archive. Downlink and processing lie inside the interval; the buyer's own download does not |
| `deliveryLatency` | `ServiceCommitment` | 1 h – 14 d | `D · C` | From order placement to file delivery |
| `sourceSceneRef` | `SceneReference` `[0..*]` | open domain | `C!` | Identification of specific source scenes |

Table: ArchiveAccess attributes. {#tbl:spec-archiveaccess-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `orderingMode` | `BY_SCENE` makes `sourceSceneRef` mandatory and `timeOfInterest` inapplicable; `BY_CONSTRAINT` is the reverse. The same axis appears in `TaskingAccess`, over a different domain | `FV` patterns present at ESA, ICEYE and Capella |
| `standingAccess` | independent of `orderingMode`: how a request is phrased and whether access is one-off or standing are two different axes. When `true`, a business rule excludes `exclusivity = PERMANENT` on the tasking side | `FV` subscription models of commercial vendors |
| `catalogueInterface` | distinct from `metadataStandard`: this concerns **search before** purchase, that concerns **metadata of the delivered file** | `FV` CEOS OpenSearch Best Practice; OpenCosmos (STAC API) |
| `archiveDepthFrom` | does **not** imply `includesHistoricalArchive = true` — see below | `FV` ESA: S1 archive from 2014-10-03 |
| `includesHistoricalArchive` | independent of `archiveDepthFrom` | `FV` subscription models of commercial vendors |
| `archiveUpdateLatency` | — | `FV` ESA publishes archive ingestion latency |
| `deliveryLatency` | on the tasking side the equivalent sits in `TaskingTier`, because it differs per tier | `FV` all vendors |
| `sourceSceneRef` | mandatory under `BY_SCENE`, inapplicable under `BY_CONSTRAINT`; when a requested area is given as well, it must lie inside the referenced scene's footprint | `FV` STAC identity pattern |

Table: ArchiveAccess dependencies and provenance. {#tbl:spec-archiveaccess-dependencies}

> [!IMPORTANT]
> **`archiveDepthFrom` versus `includesHistoricalArchive`.** These are not the
> same thing. The first states **how deep the vendor's archive goes**; the second
> states **whether this particular product grants access to that depth**. A
> subscription product may serve only scenes created after the subscription
> starts, even though the archive itself reaches back to 2014. Without the second
> field, a buyer seeing `2014-10-03` would reasonably assume they are buying
> access to all of it.

### TaskingAccess {#spec-taskingaccess}

Ordering **new** acquisitions.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-----------|-------|--------|--|------------|
| `orderingMode` | enum `[1..2]` | `BY_CONSTRAINT` \| `BY_OPPORTUNITY` | `D` | How the buyer **names** the acquisition: by stating constraints, or by picking a candidate pass |
| `maxSchedulingHorizon` | `Duration` | days to a year | `D` | How far ahead a **commitment** can be placed |
| `feasibilityHorizon` | `Duration` | up to three months | `D` | How far ahead candidate passes can be **searched for**. Must not be shorter than the above |
| `exclusivity` | enum | `NONE` \| `DELAYED` \| `PERMANENT` | `D · C` | Whether acquired data enters the public archive |
| `holdbackPeriod` | `Duration` `[0..1]` | 0 – 24 months | `D · C` | Publication deferral period |
| `taskingTier` | `TaskingTier` `[1..*]` | see `TaskingTier` | `D` | The tasking service tiers on offer, one entry per tier |

Table: TaskingAccess attributes. {#tbl:spec-taskingaccess-attributes}

| Attribute | Depends on | Source |
|-----------|---------------|--------------|
| `orderingMode` | `BY_OPPORTUNITY` means the buyer first receives candidate passes and orders one of them - carried in PSID by Check POQ, with the chosen pass referenced from `productOfferingQualificationItem` on the order item. **Narrower domain than on the archive side**: `BY_SCENE` would mean ordering a scene that does not exist yet | `FV` STAPI (Opportunity); Capella and OpenCosmos both expose pass search before ordering |
| `maxSchedulingHorizon` | must be ≥ the `minLeadTime` of **every** service tier | `FV` Capella: rolling one-week window; OpenCosmos: 14 days |
| `feasibilityHorizon` | must not be shorter than `maxSchedulingHorizon` | `NV` domain estimated |
| `exclusivity` | `DELAYED` makes `holdbackPeriod` mandatory; `PERMANENT` combined with `CONTINUOUS` is contradictory | `FV` Capella documents optional exclusivity |
| `holdbackPeriod` | mandatory **only** under `exclusivity = DELAYED` | `FV` Capella: 30 days and 1 year |
| `taskingTier` | — | `NV` structure of this model; sources of the tier fields under `TaskingTier` |

Table: TaskingAccess dependencies and provenance. {#tbl:spec-taskingaccess-dependencies}

### TaskingTier *(value type)*

One tasking service tier. Cardinality `1..*` — a product typically offers several.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|-|-|--|
| `tierName` | String | open domain | `D` | The vendor's name for the tier, as the buyer sees it |
| `priority` | enum | see [TaskingPriority](#spec-taskingpriority) | `D · C` | Precedence when capacity is short |
| `minLeadTime` | `Duration` | 1 h – 7 d | `D` | How much notice an order **at this tier** requires |
| `fulfilmentTime` | `ServiceCommitment` | 1 – 30 d | `D` | Within what time from window opening the image will be **acquired** |
| `deliveryLatency` | `ServiceCommitment` | 1 h – 14 d | `D` | From acquisition to file delivery |
| `collectionSuccessRate` | Percent | 0 – 100 | `D` | Share of orders actually fulfilled at this tier |
| `passLimit` | Integer `[0..1]` | 1 – 100 | `D` | Daily acquisition cap assigned to this tier |

Table: TaskingTier attributes. {#tbl:spec-taskingtier-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `tierName` | — | `FV` ICEYE ("Commercial 3h"), Capella ("1-Day"), OpenCosmos (13 named tiers) |
| `priority` | — | `FV` ICEYE: `COMMERCIAL`/`BACKGROUND`; Capella: five levels |
| `minLeadTime` | must be ≤ `minAcquisitionWindowWidth` in `AcquisitionPattern` and ≤ `maxSchedulingHorizon` | `FV` ICEYE Table 3-2: 12 h for `COMMERCIAL`, 24 h for `BACKGROUND` - that is, **per priority**, not per product. This is the evidence that moved the field here |
| `fulfilmentTime` | distinct from `deliveryLatency`: one governs when the satellite images, the other when the file arrives | `FV` Capella: 1-Day / 3-Day / 7-Day tiers |
| `deliveryLatency` | as above | `FV` ICEYE: 3 h / 8 h for `COMMERCIAL`, 24 h for `BACKGROUND` |
| `collectionSuccessRate` | a fleet statistic, **not a guarantee** for an individual order | `PV` ICEYE reports > 90% for `COMMERCIAL`; the 0–100 domain is taken without narrowing |
| `passLimit` | the only density limiter in the model; `ContinuousAcquisition` has **none of its own** | `FV` OpenCosmos: `pass_limits` in the contract-priorities endpoint response |

Table: TaskingTier dependencies and provenance. {#tbl:spec-taskingtier-dependencies}

## Acquisition patterns

### AcquisitionPattern *(abstract)*

Cardinality `1..*` in `TaskingAccess`.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|-|--|-|--|
| `patternType` | enum | `SINGLE` \| `STEREO` \| `RECURRING` \| `CONTINUOUS` | `D · C` | Subtype selector |
| `minAcquisitionWindowWidth` | `Duration` | 6 h – 7 d | `D` | Minimum acquisition window width |

Table: AcquisitionPattern attributes. {#tbl:spec-acquisitionpattern-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `patternType` | selects the subtype | `FV` OpenCosmos: manual / automated / **recurrent** / **systematic** modes |
| `minAcquisitionWindowWidth` | must be ≥ `minLeadTime`; under `RECURRING` it applies to **each iteration separately** | `FV` Capella: `Window Open` / `Window Close` |

Table: AcquisitionPattern dependencies and provenance. {#tbl:spec-acquisitionpattern-dependencies}

> [!NOTE]
> A window that is too narrow gives the scheduler nowhere to find a pass — hence
> a minimum declared by the vendor.

### SingleAcquisition

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `retaskOnFailure` | Boolean | `true` \| `false` | `D · C` | Whether a failed acquisition is retried |

Table: SingleAcquisition attributes. {#tbl:spec-singleacquisition-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `retaskOnFailure` | applicable **only** under `patternType = SINGLE`; under `RECURRING` the role is played by `iterationFailurePolicy` | `FV` Capella, ICEYE |

Table: SingleAcquisition dependencies and provenance. {#tbl:spec-singleacquisition-dependencies}

### StereoAcquisition

Two or three images of one target from different viewpoints, for elevation
models and 3D extraction.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------|---------|---------|---|---------|
| `viewpointCount` | Integer | 2 – 3 | `D · C` | Number of viewpoints: 2 = stereo, 3 = tri-stereo |
| `passMode` | enum | `SINGLE_PASS` \| `MULTI_PASS` | `D` | Whether all viewpoints are imaged in one pass or over several |
| `convergenceAngle` | `AngleRange` | 5 – 60° | `D · C` | Angle between the lines of sight of the viewpoints |
| `passSeparationMax` | `Duration` `[0..1]` | 1 d – 60 d | `D · C` | Longest permitted time between the passes |

Table: StereoAcquisition attributes. {#tbl:spec-stereoacquisition-attributes}


| Attribute | Depends on | Source |
|---|---|---|
| `viewpointCount` | — | `FV` Planet `n_stereo_pov` and stereo orders confirm 2 and 3. This is the model scope, not a universal stereo limit |
| `passMode` | `MULTI_PASS` allows `passSeparationMax`; this dependency is a local rule | `FV` mode concepts in UP42 `AcquisitionMode`, normalized here to separate codes; applicability to particular optical collections remains unverified |
| `convergenceAngle` | Full angle between the lines of sight. For three viewpoints, use the two extreme views. For symmetric geometry at equal height only, B/H = 2 · tan(angle / 2) | `PV` Planet gives half angles of 15° and 27.5°; 5–60° is an estimated model domain. `NV` extreme-pair convention and B/H rule in this review |
| `passSeparationMax` | only under `passMode = MULTI_PASS` | `NV` constructed constraint; neither an optical order parameter nor the 1–60 d domain was confirmed in the reviewed sources |

Table: StereoAcquisition dependencies and provenance. {#tbl:spec-stereoacquisition-dependencies}

### RecurringAcquisition

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|--|-|-|
| `cadenceMin` | `Duration` | 1 d – 12 months | `D · C!` | Shortest permitted interval between iterations |
| `cadenceMax` | `Duration` | 1 d – 12 months | `D` | Longest permitted interval |
| `repetitionCountMin` | Integer | 2 – 365 | `D · C!` | Smallest number of repetitions |
| `repetitionCountMax` | Integer | 2 – 365 | `D` | Largest number of repetitions |
| `iterationFailurePolicy` | enum | `RETRY_IN_SLOT` \| `ROLL_TO_NEXT` \| `SKIP` | `D` | What happens when one iteration fails |
| `memberConstraint` | `MemberConstraint` `[0..1]` | — | `D · C` | Conditions between the acquisitions of the set ([MemberConstraint](#spec-memberconstraint)) |

Table: RecurringAcquisition attributes. {#tbl:spec-recurringacquisition-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `cadenceMin` | **must not be shorter than `revisitTimeMax`** from `RevisitProfile` at the target's latitude. A technique's own interval requirement — an interferometric repeat cycle — is expressed by an offering narrowing `cadenceMin` and `cadenceMax`, not by a second field. The smallest gap within a set is always a consecutive one, so this field bounds it and `MemberConstraint` carries no temporal minimum | `PV` OpenCosmos: weekly … yearly frequencies. Domain estimated |
| `cadenceMax` | ≥ `cadenceMin` | `PV` as above |
| `repetitionCountMin` / `Max` | — | `PV` OpenCosmos: maximum child-request count. Domain estimated |
| `iterationFailurePolicy` | mandatory under `RECURRING`. An acquisition outside a `memberConstraint` bound counts as a failed iteration. `SKIP` is excluded under `pairingScheme = CONSECUTIVE`, where a skipped member would create a new consecutive pair with a doubled gap | `NV` **constructed from first principles** — no vendor documents this, and the difference matters to the buyer |
| `memberConstraint` | optional; absent means the set is constrained only by rhythm and count | `FV` the interferometric case is documented; the construction is this model's |

Table: RecurringAcquisition dependencies and provenance. {#tbl:spec-recurringacquisition-dependencies}

**Meaning of `iterationFailurePolicy` values:**

| Value | What happens | What the buyer gets |
|---|---|---|
| `RETRY_IN_SLOT` | retried within the same slot | declared number of images, rhythm preserved |
| `ROLL_TO_NEXT` | the iteration moves to the next slot | declared number of images, **rhythm shifted** |
| `SKIP` | the iteration is lost | **fewer images**, rhythm preserved |

Table: Meaning of iterationFailurePolicy values. {#tbl:spec-iteration-failure-policy}

### ContinuousAcquisition

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|--|--|-|---|
| `coveragePeriodMin` | `Duration` | 7 d – 12 months | `D · C!` | Shortest period for which standing access can be bought |
| `coveragePeriodMax` | `Duration` | 7 d – 60 months | `D` | Longest such period |

Table: ContinuousAcquisition attributes. {#tbl:spec-continuousacquisition-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `coveragePeriodMin` / `Max` | acquisition density is limited by `passLimit` in `TaskingTier`, not by this class | `PV` OpenCosmos: systematic tasking with a mandatory window. Domain estimated |

Table: ContinuousAcquisition dependencies and provenance. {#tbl:spec-continuousacquisition-dependencies}

> [!NOTE]
> The seller declares the **permitted range** of the period; the buyer supplies
> a concrete value at order time — for example "standing access to this area for
> 6 months". The same shape as `holdbackPeriod`.

### MemberConstraint *(value type)* {#spec-memberconstraint}

Cardinality `0..1` in `RecurringAcquisition`.

Conditions that hold **between** the acquisitions of the set — a pair or a
longer stack — rather than within any one of them.

Two kinds of condition. **Equality conditions** (`sameTrack`, and for SAR
`samePassDirection`, `sameLookSide`) hold across the whole set whatever the
pairing. **Pair-wise bounds** (`temporalBaselineMax`; for SAR
`perpendicularBaselineMin` / `Max`, `burstSyncTolerance`,
`dopplerCentroidDifferenceMax`; for optical `convergenceAngleMax`,
`sunDirectionSeparationMax`) hold between the pairs named by `pairingScheme`. An
acquisition outside a bound counts as a **failed iteration** under
`iterationFailurePolicy`.

The base class holds what both sensor types share; `SarMemberConstraint` and
`OpticalMemberConstraint` add the sensor-specific conditions.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|--------------|-----|---------|--|----------|
| `pairingScheme` | enum `[0..1]` | `CONSECUTIVE` \| `COMMON_REFERENCE` \| `ALL_PAIRS` | `D · C` | Which pairs the pair-wise bounds hold between |
| `sameTrack` | Boolean `[0..1]` | `true` \| `false` | `D · C` | All acquisitions from the same orbital track |
| `temporalBaselineMax` | `Duration` `[0..1]` | 1 d – 1 y | `D · C` | Largest permitted time between the paired acquisitions |
| `commonCoverageFractionMin` | Decimal `[0..1]` | 0 – 1 | `D · C` | Smallest fraction of the requested area covered by **every** member of the set at once |

Table: MemberConstraint attributes. {#tbl:spec-memberconstraint-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `pairingScheme` | mandatory when any pair-wise bound is present. Under `COMMON_REFERENCE` the seller selects the reference, normally to minimise baseline spread rather than taking the first of the series. For a set of two all three values name the same pair. `CONSECUTIVE` excludes `iterationFailurePolicy = SKIP` | `NV` **constructed** — no vendor documents which pairs a bound applies to |
| `sameTrack` | the condition `repeatCycle` and `orbitTubeDiameter` describe from the constellation side, stated here from the order side. Holds across the whole set, independent of `pairingScheme`. Optical: meaningful for systematic missions with a fixed ground track (path/row, relative orbit); agile satellites do not set it | `FV` same sources as those two attributes |
| `temporalBaselineMax` | not allowed under `CONSECUTIVE`, where it would restate `cadenceMax`. Under `COMMON_REFERENCE` it bounds the distance in time from the reference, under `ALL_PAIRS` the span of the stack. No minimum: the smallest gap is always a consecutive one, which `cadenceMin` bounds | `NV` **constructed** |
| `commonCoverageFractionMin` | the set counterpart of `minCoverageFraction`, which bounds each pass on its own. Independent of `pairingScheme` — a property of the whole set, not of its pairs | `NV` **constructed** |

Table: MemberConstraint dependencies and provenance. {#tbl:spec-memberconstraint-dependencies}

#### SarMemberConstraint

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---------------|-------|----|--|------------|
| `samePassDirection` | Boolean `[0..1]` | `true` \| `false` | `D · C` | All ascending, or all descending |
| `sameLookSide` | Boolean `[0..1]` | `true` \| `false` | `D · C` | All looking the same way |
| `perpendicularBaselineMin` | Decimal · m `[0..1]` | 0 – 5000 | `D · C` | Smallest permitted perpendicular baseline |
| `perpendicularBaselineMax` | Decimal · m `[0..1]` | 0 – 5000 | `D · C` | Largest permitted perpendicular baseline |
| `burstSyncTolerance` | Decimal · ms `[0..1]` | 0 – 100 | `D` | Largest permitted burst synchronisation error, burst modes (`TOPSAR`, `SCANSAR`) |
| `dopplerCentroidDifferenceMax` | Decimal · Hz `[0..1]` | 0 – 10 000 | `D` | Largest permitted difference in Doppler centroid between the paired acquisitions, non-burst modes |

Table: SarMemberConstraint attributes. {#tbl:spec-sarmemberconstraint-attributes}

| Attribute | Depends on | Source |
|--------------|-------------|-------------|
| `samePassDirection` / `sameLookSide` | hold across the whole set, independent of `pairingScheme` | `PV` standard interferometric practice; **no vendor documents them as orderable** |
| `perpendicularBaselineMin` | allowed only for a set of two, `repetitionCountMax = 2`; not above `perpendicularBaselineMax`. The height of ambiguity is inversely proportional to the baseline, so a pair meant for height retrieval needs a lower bound as well as an upper one | `NV` **constructed** from interferometric physics |
| `perpendicularBaselineMax` | bounded in practice by `orbitTubeDiameter`; not below `perpendicularBaselineMin` | `PV` **domain estimated** from the critical-baseline limit, not from a price list |
| `burstSyncTolerance` | burst modes only, `collectionStrategy ∈ {TOPSAR, SCANSAR}`; requires `dataType ∈ {COMPLEX, PHASE_HISTORY}` | `PV` `SAR-L1-L3`. **Exact vendor figures not verified in this work** |
| `dopplerCentroidDifferenceMax` | only outside the burst modes, and only under `dataType ∈ {COMPLEX, PHASE_HISTORY}`. A different squint shifts the azimuth (Doppler) spectrum; once the spectra stop overlapping the pair does not interfere. Related to `squintAngleMax` through platform velocity and wavelength | `NV` **constructed** from SAR physics |

Table: SarMemberConstraint dependencies and provenance. {#tbl:spec-sarmemberconstraint-dependencies}

#### OpticalMemberConstraint

For change detection: members must look alike, so that relief displacement and
shadows do not appear as changes.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|--------------|--------|---|---|------------|
| `convergenceAngleMax` | Decimal · ° `[0..1]` | 0 – 60 | `D · C` | Largest permitted angle between the lines of sight of two members |
| `sunDirectionSeparationMax` | Decimal · ° `[0..1]` | 0 – 90 | `D · C` | Largest permitted angle between the sun directions of two members |

Table: OpticalMemberConstraint attributes. {#tbl:spec-opticalmemberconstraint-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `convergenceAngleMax` | Angle between the viewing direction vectors of two members; computed from their off-nadir angles and viewing azimuths. Pairing and change-detection applicability are local rules | `NV` constructed constraint and 0–60° domain; Planet viewing metadata provides inputs, without confirming an orderable pairwise bound |
| `sunDirectionSeparationMax` | Angle between the solar direction vectors of two members, using sun elevation and azimuth; pairing and applicability are local rules | `NV` constructed constraint and 0–90° domain; Planet sun geometry confirms scene metadata only |

Table: OpticalMemberConstraint dependencies and provenance. {#tbl:spec-opticalmemberconstraint-dependencies}

**Meaning of `pairingScheme` values:**

| Value | Pair-wise bounds hold between |
|---|---|
| `CONSECUTIVE` | each member and the next |
| `COMMON_REFERENCE` | each member and one reference acquisition, selected by the seller |
| `ALL_PAIRS` | every pair in the set |

Table: Meaning of pairingScheme values. {#tbl:spec-pairing-scheme-values}

> [!NOTE]
> 150 m between consecutive members, against one reference, or between every
> pair are three different commitments, because orbital drift accumulates along
> a long series.

> [!NOTE]
> **Why no new pattern subtype.** An interferometric pair is a
> `RecurringAcquisition` with `repetitionCount` of two and a cadence equal to the
> repeat cycle, plus these conditions; a stack is the same with a larger count
> and a `pairingScheme`. The temporal dimension of a constraint on a
> set was already `cadenceMin` / `cadenceMax` and the quantitative one already
> `repetitionCountMin` / `Max`; this class adds the geometric dimension, plus
> the one temporal bound the cadence cannot say, to the existing class.

## Revisit and target

### RevisitProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-------------|--------|----|---|------------|
| `revisitTimeMin` | `Duration` | 1 h – 30 d | `D` | Shortest interval between observations of the same place |
| `revisitTimeMax` | `Duration` | 1 h – 30 d | `D` | Longest interval |
| `revisitReferenceLatitude` | Decimal · ° | 0 – 90 | `D` | **The latitude at which the stated figures hold** |
| `repeatCycle` | `Duration` `[0..1]` | 1 – 60 d | `D` | After how many days the satellite returns to **exactly the same track** |
| `orbitTubeDiameter` | Decimal · m `[0..1]` | 10 – 1000 | `D` | SAR only: diameter of the tube within which the orbital track is maintained |

Table: RevisitProfile attributes. {#tbl:spec-revisitprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `revisitTimeMin` / `Max` | narrowing `offNadirAngle` or `incidenceAngle` in an offering **lengthens** actual revisit; constrains `cadenceMin` | `FV` all vendors |
| `revisitReferenceLatitude` | without it, revisit figures are uninterpretable | `FV` polar-orbit physics: revisit grows towards the equator |
| `repeatCycle` | required when `interferometricUse = true`. **Distinct from revisit** | `FV` ESA: S1 has a 12-day cycle |
| `orbitTubeDiameter` | SAR only; required when `interferometricUse = true`. Constrains orbital separation between repeat acquisitions for interferometry | `FV` ESA: *"orbital tube of a **diameter** of 120 m (RMS)"*; `NV` restriction to SAR in this model |

Table: RevisitProfile dependencies and provenance. {#tbl:spec-revisitprofile-dependencies}

> [!IMPORTANT]
> **Revisit is not the repeat cycle.** A constellation can have six-hour revisit
> and still be unusable for interferometry if it does not control its orbital
> track. Conversely, a mission on a twelve-day cycle can be excellent
> interferometrically while having poor revisit.

### TargetProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-----------|--------|-----|----|------------|
| `serviceArea` | `ServiceArea` `[0..*]` | — | `D` | Where the product may be ordered **at all**, and why the limit is drawn where it is |
| `timeOfInterest` | `TimePeriod` `[0..1]` | — | `C!` | The stretch of time the request is about: acquisition window under tasking, archive search window under `BY_CONSTRAINT` |
| `targetGeometryType` | enum `[1..*]` | `POINT` \| `POLYGON` \| `CORRIDOR` | `D` | Which geometries the product accepts |
| `targetAreaMin` | Decimal · km² | 1 – 25,000 | `D` | Smallest orderable area |
| `targetAreaMax` | Decimal · km² | 1 – 250,000 | `D` | Largest area in a single order |
| `clippingSupported` | Boolean | `true` \| `false` | `D` | Whether the delivered extent can be narrowed to the requested area |
| `minCoverageFraction` | Decimal | 0 – 1 | `D · C` | The smallest fraction of the requested area for which the seller will offer a pass. The buyer narrows it on the order |

Table: TargetProfile attributes. {#tbl:spec-targetprofile-attributes}

> [!IMPORTANT]
> **The requested area is not in this table.** `TargetProfile` declares the
> *limits* on what may be asked for; the polygon itself travels as
> `Product.place` with `role = requestedAoi` on the inquiry, the qualification
> item, the order item and the inventory record.
> Carrying it as a characteristic as well would be a second copy of one truth.
> `serviceArea` is the exception because a `ProductSpecification` has no place
> slot at all; `timeOfInterest` is a characteristic for the mirror-image reason,
> there being no first-class slot for an interval.

| Attribute | Depends on | Source |
|--|---|--|
| `serviceArea` | the requested area must lie inside some `INCLUDED` entry and outside every `EXCLUDED` one. It stays in the specification rather than on the offering's `place`, because `ProductOffering.place` in PSID620 is a bare `PlaceRef` with no geometry, and because `restrictionBasis` is a **rule, not a place** | `FV` PSID620 OAS, checked in the schema |
| `timeOfInterest` | inapplicable when `BY_SCENE` is the only ordering mode - the scene reference already fixes the time. **Not the same thing as `requestedStartDate`/`requestedEndDate`** on an order item: that is the commitment period, this is the imaging interval | `FV` STAPI `datetime`; `archiveDepthFrom` did **not** play this role |
| `targetGeometryType` | sets the permitted form of the requested area | `FV` Capella: `POINT` and `POLYGON_AOI`; corridor mode at infrastructure-focused vendors |
| `targetAreaMin` | **the only place the model expresses an order minimum** — TMF620 v5.0 has no `minimumQuantity` field | `FV` TMF620 OAS v5.0.0, checked in the schema |
| `targetAreaMax` | — | `PV` domain estimated |
| `clippingSupported` | `false` → the buyer always receives the full acquisition footprint | `FV` ESA and commercial vendors offer clipping |
| `minCoverageFraction` | the buyer may only narrow it | `NV` construct of this model |

Table: TargetProfile dependencies and provenance. {#tbl:spec-targetprofile-dependencies}

**The two meanings of the requested area** (`place[role=requestedAoi]`), which
is why `TargetProfile` has to say which ordering modes it accepts:

| Context | Meaning | Validation |
|---|---|---|
| `orderingMode = BY_SCENE` | a **cut-out** from the referenced scene | must lie inside that scene's footprint; inapplicable when `clippingSupported = false` |
| `BY_CONSTRAINT` and `BY_OPPORTUNITY` | a **target** — an area to cover or photograph | no containment requirement |

Table: Meaning of the requested area by ordering mode. {#tbl:spec-requested-area}

In every mode it must lie inside the declared `serviceArea`, which is a
limit the seller sets and the ordering mode does not affect.

> [!NOTE]
> **Four kinds of area.** `serviceArea` is the seller's declaration and lives in
> the specification; `requestedAoi`, `acquisitionFootprint` and `deliveredExtent`
> are facts about one transaction and travel as `RelatedPlaceRefOrValue.role` —
> the last two in the product inventory. See section 13 of the main document.

## Sensor and acquisition

### SensorProfile *(abstract)*

Instrument physics: what is fixed by the instrument and not chosen per pass.
The base class carries no attributes; `sensorType` selects the subclass.

### SarSensorProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|--|--|-|---|
| `frequencyBand` | enum | `X` \| `C` \| `S` \| `L` \| `P` | `D` | Radar frequency band |
| `centerFrequency` | Decimal · GHz | 0.4 – 12.0 | `D` | Centre frequency |
| `bandwidth` | Decimal · GHz | 0.01 – 1.5 | `D` | Transmitted signal bandwidth |
| `polarization` | enum `[1..4]` | `HH` \| `VV` \| `HV` \| `VH` | `D · C` | Transmit and receive polarisation combinations. In a specification and an offering the list is the **domain**; in an order it is the **set of channels acquired together** on every image, not a choice among alternatives |
| `polarizationMode` | enum | `SINGLE` \| `DUAL` \| `TWIN` \| `QUAD` | `D* · C` | Polarimetric mode |

Table: SarSensorProfile attributes. {#tbl:spec-sarsensorprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `frequencyBand` | sets penetration depth: `X` — surface, `L` — through tree canopy | `FV` IEEE Std 521 radar band designations; physics: wavelength versus scatterer size |
| `centerFrequency` | must lie within `frequencyBand` | `FV` all vendors |
| `bandwidth` | **sets resolution in the `range` direction** — wider band, better resolution | `FV` physics: range resolution = c / (2 · B) |
| `polarization` | only the combinations enumerated in OGC `sar.xsd` are permitted; cardinality must agree with `polarizationMode`. Fixed for a series: a per-pass order item does not set it | `FV` OGC 10-157r4, schema `omeo/1.0/sar.xsd` |
| `polarizationMode` | the seller sets it consistently with the cardinality of `polarization`: 1 → `SINGLE`, 2 → `DUAL` or `TWIN`, 4 → `QUAD` | `FV` OGC `sar.xsd`: values `S`, `D`, **`T`**, `Q` |

Table: SarSensorProfile dependencies and provenance. {#tbl:spec-sarsensorprofile-dependencies}

> [!NOTE]
> **`DUAL` versus `TWIN`.** Both mean two channels, but `DUAL` records them
> **simultaneously** while `TWIN` records them **alternately, pulse by pulse**.
> The difference matters for polarimetry and channel co-registration.

### OpticalSensorProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-------------|--------|--------|---|--------|
| `quantisationBits` | Integer | 8 – 16 | `D` | Bits per sample **at the sensor** |
| `nightImaging` | Boolean `[0..1]` | `true` \| `false` | `D` | Whether the instrument images at night (thermal or low-light) |
| `bandCount` | Integer `[0..1]` | 1 – 500 | `D` | Number of bands, for hyperspectral instruments |
| `spectralSamplingInterval` | Decimal · nm `[0..1]` | 1 – 20 | `D` | Spacing of band centres, for hyperspectral instruments |
| `spectralBand` | `SpectralBand` `[0..*]` | see [SpectralBand](#spec-spectralband) | `D` | One entry per band |

Table: OpticalSensorProfile attributes. {#tbl:spec-opticalsensorprofile-attributes}

For optical products, the band description identifies the delivered spectral
content. Panchromatic output uses a panchromatic `SpectralBand`
(`commonName = PAN`); it does not require a separate `ProductType` code.
An instrument's ability to acquire a panchromatic band does not mean that band
is delivered in every product. Pansharpening is declared separately in
`OpticalProcessingProfile`.

| Attribute | Depends on | Source |
|---|---|---|
| `quantisationBits` | sensor acquisition depth, distinct from delivered `bitsPerSample` | `NV` 8–16 sensor bits unverified; mosaic file depths do not establish sensor quantisation |
| `nightImaging` | Boolean representation and product applicability are local | `FV` capability in SkySat and CEOS nighttime lights PFS, §2.11–2.15, PDF pp. 15–16 |
| `bandCount` / `spectralSamplingInterval` | instrument count and spacing; do not confuse with delivered band count or FWHM | `PV` 1–500 bands and 1–20 nm: Tanager states approximately 426 bands at approximately 5 nm spacing; the domain endpoints are not documented limits |
| `spectralBand` | mandatory unless `bandCount` and `spectralSamplingInterval` are given; this fallback is a local rule and does not by itself meet CEOS per-band wavelength requirements | `FV` repeated band metadata in catalog bands and CEOS SR PFS, §1.10, PDF p. 10; `NV` fallback representation rule |

Table: OpticalSensorProfile dependencies and provenance. {#tbl:spec-opticalsensorprofile-dependencies}

### SpectralBand *(value type)* {#spec-spectralband}

| Attribute | Type · cardinality | Domain | Role | Meaning |
|------------|-------|--------|--|-----------|
| `bandName` | String | open domain | `D` | The provider's band name; referenced by `Resolution.band` and the quality figures |
| `commonName` | enum `[0..1]` | see [BandCommonName](#spec-remaining-enumerations) | `D` | Standard name of the band (`BLUE`, `RED`, `NIR` …) |
| `centreWavelength` | Decimal · nm | 380 – 14 000 | `D` | Centre wavelength |
| `fwhm` | Decimal · nm | 1 – 2000 | `D` | Full width at half maximum of the band |
| `spectralResponseRef` | String `[0..*]` | URI | `D` | References to the response function for this band and applicable sensor generation |
| `scale` | Decimal `[0..1]` | — | `D` | Multiplier from stored value to `radiometricQuantity` |
| `offset` | Decimal `[0..1]` | — | `D` | Offset from stored value to `radiometricQuantity` |

Table: SpectralBand attributes. {#tbl:spec-spectralband-attributes}

Wavelengths and widths supplied in micrometres are converted to nanometres.

| Attribute | Depends on | Source |
|---|---|---|
| `bandName` | provider-specific identifier | `FV` open identifiers such as B01/B02 in catalog bands |
| `commonName` | Optional; omit when no STAC common name matches. Use `bandName` and wavelength metadata to describe such bands, including hyperspectral bands | `FV` [STAC `eo:common_name`](https://github.com/stac-extensions/eo); codes are the STAC names in upper case |
| `centreWavelength` / `fwhm` | — | `PV` domains: Tanager extends to approximately 380 nm; PlanetScope gives band-width examples. CEOS SR PFS, §1.10, PDF p. 10, confirms the attributes, not the complete numeric domains |
| `spectralResponseRef` | omit if the response is included directly in metadata or no URI is disclosed; standards may still require response information | `FV` response information or access in CEOS SR PFS, §1.10, PDF p. 10, and CEOS aquatic reflectance PFS, §1.11, PDF p. 10; `NV` URI representation and multiplicity |
| `scale` / `offset` | value = stored value × `scale` + `offset`. Fixed product values are declared here; scene-varying values are `D*`, set at delivery | `FV` numeric scale and offset in the STAC snapshot and CEOS ST PFS, annex, PDF p. 21; `NV` product-versus-scene representation rule |

Table: SpectralBand dependencies and provenance. {#tbl:spec-spectralband-dependencies}

### AcquisitionProfile *(abstract)*

Acquisition geometry. The base class holds what both sensor types share;
`sensorType` selects the subclass.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------|--------|--------|-----|---------|
| `collectionStrategy` | enum | see [CollectionStrategy](#spec-collectionstrategy) | `D · C` | How the image is collected; subtype selector for `CoverageGeometry` |
| `incidenceAngle` | `AngleRange` | 0 – 60° | `D · C` | Angle of the wave against vertical **on the ground** |
| `offNadirAngle` | `AngleRange` | 0 – 60° | `D · C` | Angle between nadir and the line of sight, measured **at the satellite**. For SAR this is the look angle |
| `orbitDirection` | enum `[1..*]` | `ASCENDING` \| `DESCENDING` | `D · C` | Pass direction |

Table: AcquisitionProfile attributes. {#tbl:spec-acquisitionprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `collectionStrategy` | selects the `CoverageGeometry` subtype; codes restricted by `sensorType`. For optical products, also states how the instrument builds up the image | per-value confidence and sources: [CollectionStrategy](#spec-collectionstrategy). `NV` optical subtype mapping is constructed by this model |
| `incidenceAngle` | narrowing it in an offering lengthens revisit; `qualityValidIncidence` declares the sub-range in which quality figures hold | `FV` ESA, ICEYE |
| `offNadirAngle` | **not convertible** to `incidenceAngle` without a geometric model including orbital altitude. Replaces the SAR `lookAngle`, which is the same angle. Optical: `qualityValidOffNadir` declares the sub-range in which quality figures hold | `FV` STAC `view:off_nadir`; Capella uses look angle; ESA and ICEYE use incidence angle |
| `orbitDirection` | matters for multi-temporal stacks — scenes from opposite directions have different shadow geometry | `FV` STAC `sat:orbit_state` |

Table: AcquisitionProfile dependencies and provenance. {#tbl:spec-acquisitionprofile-dependencies}

### SarAcquisitionProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|--|--|-|--|
| `incidenceAngleVariation` | Decimal · ° | 0 – 25 | `D` | Difference between the far-range and the near-range incidence angle **within a single image**; for a steerable sensor, the maximum over the orderable range |
| `observationDirection` | enum `[1..*]` | `LEFT` \| `RIGHT` | `D · C` | Side of the ground track, relative to the flight direction, towards which the antenna points |
| `squintAngleMax` | Decimal · ° `[0..1]` | 0 – 45 | `D` | How far the beam can be steered along track |
| `illuminationTime` | `Duration` | no declared bound | `D` | How long the radar keeps one point inside its beam |

Table: SarAcquisitionProfile attributes. {#tbl:spec-saracquisitionprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `incidenceAngleVariation` | Distinct from the orderable range — this is variation **across a single image**; for a steerable sensor it depends on the angle chosen | `FV` OGC `incidenceAngleVariation` |
| `observationDirection` | together with `orbitDirection` determines whether the scene is illuminated from the east or the west, and hence the direction of shadow and layover. Acquisition geometry rather than instrument physics; the ordering chain chooses both per pass | `FV` OGC `antennaLookDirection`; STAC `sar:observation_direction` |
| `squintAngleMax` | — | `FV` spotlight modes require beam steering |
| `illuminationTime` | **the source of azimuth resolution** — the longer a point is illuminated, the longer the synthetic aperture. No ceiling is declared: observed values run from about 0.8 s for a Sentinel-1 IW burst, through 2–3 s in stripmap, to 10–25 s in spotlight and dwell modes. Sub-second values need `MILLISECOND` ([Duration](#spec-duration)) | `FV` SAR physics; figures `PV` observed, not vendor-declared |

Table: SarAcquisitionProfile dependencies and provenance. {#tbl:spec-saracquisitionprofile-dependencies}

### OpticalAcquisitionProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|--|--|-|--|
| `viewingAzimuth` | `AngleRange` `[0..1]` | 0 – 360° | `D · C` | Direction from the ground point towards the satellite, clockwise from true north |
| `sunElevation` | `AngleRange` | −90 – 90° | `D · C` | Elevation of the sun above the horizon at the ground point |
| `sunAzimuth` | `AngleRange` `[0..1]` | 0 – 360° | `D · C` | Direction from the ground point towards the sun, clockwise from true north |
| `cloudCoverMax` | Percent | 0 – 100 | `D · C` | Largest acceptable **observed** cloud cover over the requested area |

Table: OpticalAcquisitionProfile attributes. {#tbl:spec-opticalacquisitionprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `viewingAzimuth` | together with `offNadirAngle` fixes the line of sight | `FV` STAC `view:azimuth` |
| `sunElevation` | negative values for night imaging (`nightImaging = true`); sets shadow length and illumination | `FV` STAC `view:sun_elevation` |
| `sunAzimuth` | morning versus afternoon, and shadow direction | `FV` STAC `view:sun_azimuth` |
| `cloudCoverMax` | an acceptance threshold: an acquisition above it is not delivered. Measured over the requested area, not over the whole scene. The observed value of a sample is `D*`, set at delivery | `FV` STAC `eo:cloud_cover`; acceptance thresholds offered by commercial vendors |

Table: OpticalAcquisitionProfile dependencies and provenance. {#tbl:spec-opticalacquisitionprofile-dependencies}

## Coverage geometry and resolution

### CoverageGeometry *(abstract)*

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `footprintAreaNominal` | Decimal · km² | — | `D` | Nominal **acquisition** area |

Table: CoverageGeometry attributes. {#tbl:spec-coveragegeometry-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `footprintAreaNominal` | describes the acquisition, **not the delivered extent**; with `clippingSupported = true` the delivered extent follows from the requested area | `PV` derivable from coverage dimensions; domain estimated |

Table: CoverageGeometry dependencies and provenance. {#tbl:spec-coveragegeometry-dependencies}

### SwathCoverage

When `collectionStrategy ∈ {STRIPMAP, PARALLEL_STRIPMAP, SCANSAR, TOPSAR, PUSHBROOM, CONICAL_SCAN, WHISKBROOM}`.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `swathWidth` | Decimal · km | 1 – 3000 | `D` | Swath width across track |
| `subSwathCount` | Integer `[0..1]` | 1 – 6 | `D` | Number of sub-swaths making up the swath |
| `stripLengthMin` | Decimal · km | 1 – 1000 | `D · C` | Shortest orderable strip |
| `stripLengthMax` | Decimal · km | 1 – 1000 | `D` | Longest orderable strip |

Table: SwathCoverage attributes. {#tbl:spec-swathcoverage-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `swathWidth` | SAR: a wider swath means worse resolution at the same transmit power | `PV` ESA: IW 250 km, EW 400 km. **Domain estimated** from observed products |
| `subSwathCount` | mandatory when `sensorType = SAR`; not used for optical. > 1 means a multi-beam mode; raises `incidenceAngleVariation` | `FV` ESA: IW has 3 sub-swaths, EW has 5 |
| `stripLengthMin` / `Max` | — | `PV` **domain estimated**; vendors do not publish limits |

Table: SwathCoverage dependencies and provenance. {#tbl:spec-swathcoverage-dependencies}

### SceneCoverage

When `collectionStrategy ∈ {SPOTLIGHT, SLIDING_SPOTLIGHT, FRAME}`.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `sceneWidth` | Decimal · km | 2 – 300 | `D` | Scene width, set by the SAR beam or optical frame footprint |
| `sceneLengthMin` | Decimal · km | 2 – 300 | `D · C` | Shortest orderable scene length |
| `sceneLengthMax` | Decimal · km | 2 – 300 | `D` | Longest orderable length |

Table: SceneCoverage attributes. {#tbl:spec-scenecoverage-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `sceneWidth` | — | `PV` Capella, ICEYE: scenes of 5–10 km. Domain estimated |
| `sceneLengthMin` / `Max` | under `SPOTLIGHT` an offering sets `valueFrom = valueTo`, thereby expressing a fixed length | `FV` Capella: `Scene Length` 5 km for Spot, 50 km for Site |

Table: SceneCoverage dependencies and provenance. {#tbl:spec-scenecoverage-dependencies}

### Resolution *(value type)*

Cardinality `1..*` — **one or more entries per axis**. Where the figure differs
by beam, each beam has its own entry at its own `referenceAngle`; the angle
identifies the beam, so no beam field is needed. For optical products there is
one or more entries per band set and axis, and the figures are the **native
ground sampling distance**: not the delivered pixel spacing
(`pixelSpacingX` / `Y`) and not an enhanced product. How sharp the image is
appears in the interpretability figures.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------|------|------------|--|----------|
| `band` | String `[0..*]` | `SpectralBand.bandName` | `D` | Optical: which bands the declaration concerns |
| `axis` | enum | `RANGE` \| `AZIMUTH` \| `ALONG_TRACK` \| `ACROSS_TRACK` | `D` | Which axis the declaration concerns |
| `valueMin` | Decimal · m | 0.05 – 100 | `D` | Best attainable resolution on this axis |
| `valueMax` | Decimal · m | 0.05 – 100 | `D` | Worst |
| `plane` | enum `[0..1]` | `SLANT` \| `GROUND` | `D` | In which plane it was measured |
| `referenceAngle` | `AngleRange` `[0..1]` | 0 – 60° | `D` | Angle, or angular range, at which the figure holds — incidence angle for SAR, off-nadir angle for optical |
| `averagedOverOrbits` | Boolean `[0..1]` | `true` \| `false` | `D` | Whether the figure is an **average over the minimum and the maximum orbit** rather than a figure for one geometry |

Table: Resolution attributes. {#tbl:spec-resolution-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `band` | mandatory when `sensorType = OPTICAL`; names entries of `SpectralBand` | `FV` per-band GSD in optical product descriptions; STAC `gsd` per band |
| `axis` | SAR: `RANGE` \| `AZIMUTH`; range resolution follows from `bandwidth`, azimuth from `illuminationTime`. Optical: `ALONG_TRACK` \| `ACROSS_TRACK` | `FV` STAC: separate `sar:resolution_range` and `_azimuth` fields |
| `valueMin` / `Max` | where `referenceAngle` is a range, the figures at its two ends | `FV` all vendors publish ranges |
| `plane` | mandatory when `sensorType = SAR`; not used for optical, whose figures are always in the ground plane. `SLANT` is always numerically better than `GROUND` by a factor of 1/sin(incidence angle) — exactly two at 30° | `FV` ICEYE: "Focusing Plane" |
| `referenceAngle` | SAR: mandatory when `plane = GROUND`, which is uninterpretable without it. Optical: mandatory; an off-nadir range within `offNadirAngle`. In both cases `min ≤ max`. A `SLANT` figure does not depend on the angle. ESA states a **different swath position per axis**, so the two axes carry different angles | `FV` ICEYE uses 30°; S1 Product Definition §7: WV per beam, SLC over an angle range |
| `averagedOverOrbits` | mandatory when `sensorType = SAR`. Independent of `referenceAngle` — position and statistical treatment are two statements | `FV` S1 Product Definition §7 |

Table: Resolution dependencies and provenance. {#tbl:spec-resolution-dependencies}

> [!NOTE]
> **The ESA rule that requires both of the last two fields:** *"The resolutions
> in the tables correspond to an average over the minimum and maximum orbits, and
> to the following swath range positions: **near range**, for azimuth resolution;
> **mid range**, for ground range resolution."* That is two independent
> statements — where in the scene, written as the incidence angle at that
> position in `referenceAngle`, and what it was averaged over, written as
> `averagedOverOrbits`.

## Processing

### ProcessingProfile *(abstract)*

What was done to the signal. The base class holds what both sensor types share;
`sensorType` selects the subclass.

**Grid sampling and geometry**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|------------------------------|---------|---------------------|---|-----------------|
| `pixelSamplingInterpretation` | enum `[0..1]` | `AREA` \| `POINT` | `D` | Cell-region sampling (`AREA`) or a sample at the cell centre (`POINT`); see STAC `raster:sampling` |
| `resamplingMethod` | enum `[0..1]` | `NEAREST` \| `BILINEAR` \| `CUBIC` \| `OTHER` | `D · C` | How values were resampled onto the output grid |
| `geometryProjection` | enum | `SLANT_RANGE` \| `GROUND_RANGE_SENSOR` \| `SENSOR_GEOMETRY` \| `MAP_PROJECTED` | `D* · C` | Which geometry the pixels are laid out in |
| `terrainHandling` | enum | see [TerrainHandling](#spec-terrainhandling) | `D · C` | How terrain relief was handled |
| `elevationModel` | enum | `NONE` \| `SRTM_30` \| `SRTM_90` \| `COP_DEM_GLO_30` \| `COP_DEM_GLO_90` \| `ASTER_GDEM` \| `NATIONAL` \| `CUSTOMER_SUPPLIED` \| `OTHER` | `D · C` | Which elevation model was used |
| `mapProjectionFamily` | enum | `UTM_WGS84` \| `POLAR_STEREOGRAPHIC` \| `GEOGRAPHIC_WGS84` \| `NATIONAL_GRID` \| `OTHER` | `D · C` | Projection family |
| `epsgCode` | Integer | EPSG code | `D · C` | Precise coordinate reference system |

Table: ProcessingProfile attributes: sampling and geometry. {#tbl:spec-processingprofile-sampling}

**Pixel values**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `pixelDataType` | enum | `UINT8` \| `UINT16` \| `INT16` \| `FLOAT32` \| `CINT16` \| `CFLOAT32` | `D` | Numeric encoding of the pixel |
| `bitsPerSample` | Integer | 8 – 32 | `D` | Bits per sample |
| `noDataValue` | Decimal `[0..1]` | — | `D` | Fill value for pixels without data |

Table: ProcessingProfile attributes: pixel values. {#tbl:spec-processingprofile-pixel-values}

**Fitness and conformance**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|------------|-----------|--------|--|-------|
| `ardFamily` | enum | `NRB` \| `POL` \| `ORB` \| `GSLC` \| `INSAR` \| `CB` \| `SR` \| `ST` \| `AR` \| `NLSR` \| `SBT` \| `NONE` | `D` | Conformance to a CEOS ARD family; optical family definitions [below](#spec-optical-ard-families) |
| `ardConformanceLevel` | enum | `THRESHOLD` \| `GOAL` \| `NONE` | `D` | Conformance level |
| `ardSpecVersion` | String | e.g. `1.3.1` | `D` | CEOS ARD specification version |
| `standardConformance` | `StandardConformance` `[0..*]` | see [StandardConformance](#spec-standardconformance) | `D` | Conformance to other standards |

Table: ProcessingProfile attributes: fitness and conformance. {#tbl:spec-processingprofile-conformance}

**Dependencies and provenance**

| Attribute | Depends on | Source |
|---------------------------|-----------------------------|------------------------|
| `pixelSamplingInterpretation` | — | `FV` GeoTIFF `PixelIsArea` / `PixelIsPoint`; STAC `raster:sampling` |
| `resamplingMethod` | mandatory when `sensorType = OPTICAL`. `NEAREST` keeps the original values | `FV` STAC `raster` extension practice; ASF HyP3, Sentinel-2 processing |
| `geometryProjection` | SAR: `SLANT_RANGE`, `GROUND_RANGE_SENSOR`, `MAP_PROJECTED`; set according to `productType`, which fixes the geometry for `SSC`, `SLC`, `CPHD`, `SGC`, `MGD`, `GRD`, `GEC`, `GTC` and `RTC` (`RAW`, `OCN`, `COMPOSITE`: not fixed by product type). Optical: `SENSOR_GEOMETRY`, `MAP_PROJECTED`; `*_ORTHO` requires `MAP_PROJECTED`, while non-ortho types permit sensor geometry or projection to a reference height, paired with the appropriate `terrainHandling` — [mapping](#spec-producttype-dependent-fields). `MAP_PROJECTED` makes `mapProjectionFamily` and `epsgCode` mandatory | `FV` ESA, ICEYE, Capella, ASF product geometry definitions; `NV` normalized optical product-type mapping |
| `terrainHandling` | `DEM_*` makes `elevationModel` mandatory. Optical: `NONE`, `ELLIPSOID_SCENE_HEIGHT` (projected to one base height, e.g. "ortho ready"), `DEM_GEOMETRIC` (orthorectified), `DEM_RADIOMETRIC` (plus topographic illumination correction). SAR: **not determined by `productType` alone** — vendors use one label for different handling: ICEYE `GRD` is `ELLIPSOID_FLAT`, Sentinel-1 `GRD` is `ELLIPSOID_AZIMUTH_VARYING`; the values permitted for each type are fixed — [mapping](#spec-producttype-dependent-fields) | `FV` ESA, ICEYE, Capella, ASF |
| `elevationModel` | optical: also used for atmospheric correction and terrain masks. **Accuracy in mountains depends on this, not on the declared `geolocationAccuracy`** | `FV` ASF RTC: Copernicus GLO-30. `NV` other named codes identify public elevation models (SRTM 1/3 arcseconds: NASA/USGS; Copernicus DEM GLO-90: ESA; ASTER GDEM: NASA/METI), use in vendor products not checked. `NATIONAL`, `CUSTOMER_SUPPLIED`, `NONE`, `OTHER`: model codes |
| `mapProjectionFamily` / `epsgCode` | mandatory under `MAP_PROJECTED` | `mapProjectionFamily`: `NV` model construct. `epsgCode`: `FV` STAC `proj:code` |
| `pixelDataType` | `CINT16` and `CFLOAT32` only under `dataType = COMPLEX` | `FV` STAC `data_type` |
| `bitsPerSample` | — | `FV` STAC `raster:bits_per_sample`; ICEYE: 16 |
| `noDataValue` | absent means validity is given by a mask layer only | `FV` STAC `nodata` |
| `ardFamily` | `≠ NONE` makes `ardConformanceLevel` and `ardSpecVersion` mandatory and forces the presence of layers | `FV` CEOS-ARD SAR PFS v1.3.1 |
| `ardConformanceLevel` | determines which `assetLayer` roles must carry `presence = ALWAYS` | `FV` CEOS-ARD |
| `ardSpecVersion` | mandatory when conformance is claimed — versions 1.2 and 1.3.1 are different claims | `FV` CEOS-ARD |
| `standardConformance` | every element requires `version` | `FV` Capella declares SICD 1.2.1 |

Table: ProcessingProfile dependencies and provenance. {#tbl:spec-processingprofile-dependencies}

### SarProcessingProfile

**Multi-looking**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-----------|---------|----|------|----------|
| `looksRange` | Integer | 1 – 30 | `D · C` | Looks averaged in the range direction |
| `looksAzimuthMin` | Integer | 1 – 30 | `D · C` | Smallest number of looks averaged in azimuth. Equal to `looksAzimuthMax` when the number is fixed |
| `looksAzimuthMax` | Integer | 1 – 30 | `D` | Largest number of looks averaged in azimuth. Above `looksAzimuthMin` when the number is chosen **adaptively** |
| `enl` | Decimal | 1 – 500 | `D` | Equivalent number of looks — the **actual** smoothing |
| `lookOverlapRange` | Decimal `[0..1]` | 0 – 0.9 | `D` | Look overlap in range |
| `lookOverlapAzimuth` | Decimal `[0..1]` | 0 – 0.9 | `D` | Look overlap in azimuth |
| `lookBandwidthRange` | Decimal · Hz `[0..1]` | — | `D` | Bandwidth of a single look in range |
| `lookBandwidthAzimuth` | Decimal · Hz `[0..1]` | — | `D` | Bandwidth of a single look in azimuth |

Table: SarProcessingProfile attributes: multi-looking. {#tbl:spec-processingprofile-multilooking}

**Spectral weighting**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---------------|-------|--------|--|--------|
| `weightingFunctionRange` | enum | `UNIFORM` \| `HAMMING` \| `HANN` \| `TAYLOR` \| `KAISER` \| `OTHER` | `D` | Spectral weighting function in range |
| `weightingFunctionAzimuth` | enum | as above | `D` | Separately for azimuth |
| `weightingCoefficientRange` | Decimal `[0..1]` | 0.3 – 1.0 | `D` | Function parameter in range |
| `weightingCoefficientAzimuth` | Decimal `[0..1]` | 0.3 – 1.0 | `D` | Function parameter in azimuth |

Table: SarProcessingProfile attributes: spectral weighting. {#tbl:spec-processingprofile-weighting}

**Grid sampling, pixel values and fitness**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------------|-------|-------|--|--------|
| `pixelSpacingRange` | Decimal · m | 0.1 – 100 | `D · C` | Pixel grid spacing in range |
| `pixelSpacingAzimuth` | Decimal · m | 0.1 – 100 | `D · C` | Grid spacing in azimuth |
| `radiometricCalibrationApplied` | Boolean | `true` \| `false` | `D` | Whether calibration was **applied to the pixels** or supplied as look-up tables |
| `backscatterConvention` | enum `[1..*]` | `DN` \| `beta0` \| `sigma0` \| `gamma0` | `D · C` | What the values are referenced to |
| `pixelScale` | enum | `POWER` \| `AMPLITUDE` \| `DECIBEL` | `D · C` | In which representation the values arrive |
| `speckleFilter` | enum | `NONE` \| `LEE` \| `REFINED_LEE` \| `GAMMA_MAP` \| `OTHER` | `D · C` | Whether a smoothing filter was applied |
| `interferometricUse` | Boolean | `true` \| `false` | `D` | Whether the product is fit for interferometry |

Table: SarProcessingProfile attributes: sampling, pixel values and fitness. {#tbl:spec-sarprocessingprofile-pixel-values}

**Dependencies and provenance**

| Attribute | Depends on | Source |
|----------------------------|-----------------------|-----------------------------|
| `looksRange` / `looksAzimuthMin` / `looksAzimuthMax` | under `dataType = COMPLEX` all three, and `enl`, must be 1; under `AMPLITUDE` `looksRange` and `looksAzimuthMin` ≥ 1 | `FV` STAC `sar:looks_range` / `_azimuth` |
| `looksAzimuthMin` / `looksAzimuthMax` | `looksAzimuthMin ≤ looksAzimuthMax`; a range when the number of looks is selected per image | `FV` Capella: *"number of looks is adaptively selected"*, with ranges such as 9 to 10 |
| `enl` | always **smaller** than `looksRange` × the azimuth looks, because adjacent looks are correlated | `FV` STAC `sar:looks_equivalent_number`; ESA |
| `lookOverlap*` | affects `enl` | `FV` ESA: 0.250 × 0.250 for GRD HR |
| `lookBandwidth*` | — | `FV` ESA publishes per beam |
| `weightingFunction*` | **conditions the validity of `peakSideLobeRatio*` and `integratedSideLobeRatio*`** | `FV` ICEYE: `window_function_range` / `_azimuth`; ESA: Hamming |
| `weightingCoefficient*` | Hamming 0.75 and Hamming 0.52 are **different windows** with different PSLR | `FV` ESA: `Range/Azimuth Hamming Weighting Coefficient`, varying 0.52–0.75 |
| `pixelSpacing*` | **not the same as resolution** — resolution says what can be told apart, spacing says how densely it was sampled | `FV` ASF HyP3 lets the buyer pick 10/20/30 m; STAC `sar:pixel_spacing_*` |
| `radiometricCalibrationApplied` | `false` requires the `calibration-lut` role in `assetLayer` | `FV` ESA GRD ships look-up tables; ICEYE calibrates 7 of 9 modes |
| `backscatterConvention` | `DN` means no physical calibration | `FV` STAC expresses this through the asset role |
| `pixelScale` | **mandatory under `dataType = COMPLEX`**. Orthogonal to `backscatterConvention` — six combinations from the same data | `FV` ASF HyP3 (`scale`), ICEYE |
| `speckleFilter` | mutually exclusive with phase preservation — filtering destroys phase relationships | `FV` ICEYE, ASF |
| `interferometricUse` | requires `dataType ∈ {COMPLEX, PHASE_HISTORY}` **and** `repeatCycle` **and** `orbitTubeDiameter` | `FV` InSAR physics |

Table: SarProcessingProfile dependencies and provenance. {#tbl:spec-sarprocessingprofile-dependencies}

> [!IMPORTANT]
> **`pixelScale` is the only field in the model whose absence fails silently.**
> The same backscatter value may arrive as linear power, amplitude (square root)
> or decibels (logarithm). A recipient treating amplitude as power gets a result
> that is **apparently correct and wrong by an order of magnitude**. Every other
> omission shows up as missing data.

### OpticalProcessingProfile

**Grid sampling and pixel values**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-----------|-------|------------|--|--------|
| `pixelSpacingX` | Decimal · m | 0.1 – 1000 | `D · C` | Pixel grid spacing in x |
| `pixelSpacingY` | Decimal · m | 0.1 – 1000 | `D · C` | Pixel grid spacing in y |
| `radiometricQuantity` | enum `[1..*]` | `DN` \| `TOA_RADIANCE` \| `TOA_REFLECTANCE` \| `SURFACE_REFLECTANCE` \| `BRIGHTNESS_TEMPERATURE` \| `SURFACE_TEMPERATURE` \| `VISUAL` | `D · C` | What the pixel values represent |

Table: OpticalProcessingProfile attributes: sampling and pixel values. {#tbl:spec-opticalprocessingprofile-pixel-values}

**Radiometric corrections**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---------------|-------|--------|--|--------|
| `atmosphericCorrectionMethod` | String `[0..1]` | open domain, e.g. `6SV2.1`, `ISOFIT v2.9.5` | `D` | Which correction was applied, where disclosed |
| `brdfCorrection` | enum | `NONE` \| `APPLIED` \| `UNSPECIFIED` | `D` | Whether BRDF correction was applied; `UNSPECIFIED` means the provider has not disclosed whether it was applied |
| `brdfOutputConvention` | String `[0..1]` | open domain, e.g. `NBAR` | `D` | Disclosed BRDF-adjusted output convention |
| `cloudMask` | String `[0..1]` | open domain, e.g. `UDM2` | `D` | Delivered cloud-mask product identifier |
| `cloudMaskAlgorithm` | String `[0..1]` | open domain | `D` | Underlying cloud-mask algorithm, where disclosed |

Table: OpticalProcessingProfile attributes: radiometric corrections. {#tbl:spec-opticalprocessingprofile-corrections}

**Spatial enhancement**

| Attribute | Type · cardinality | Domain | Role | Meaning |
|------------|--------|---------|---|--------|
| `pansharpeningApplied` | Boolean | `true` \| `false` | `D · C` | Whether multispectral bands were sharpened with the panchromatic band |
| `resolutionEnhancement` | enum | `NONE` \| `UPSAMPLED` \| `SUPER_RESOLUTION` | `D · C` | Whether the product is delivered finer than the native ground sampling distance |

Table: OpticalProcessingProfile attributes: spatial enhancement. {#tbl:spec-opticalprocessingprofile-enhancement}

**Dependencies and provenance**

| Attribute | Depends on | Source |
|---------------|------------------|-------|
| `pixelSpacingX` / `Y` | delivered grid spacing, distinct from native `Resolution`; source values in CRS units require conversion to metres | `PV` 0.1–1000 m: Process API resx/resy; SkySat gives 0.5 m, mosaics 4.77 m at the Equator. Endpoints unverified |
| `radiometricQuantity` | Physical quantities use `SpectralBand.scale` and `offset` where needed. `DN` has no declared physical calibration; `VISUAL` denotes display-oriented values | `FV` documented quantities in SkySat, PlanetScope, CEOS nighttime lights PFS, §2.14, PDF p. 16, and CEOS ST PFS, PDF p. 21; `NV` normalized codes and VISUAL mapping |
| `atmosphericCorrectionMethod` | Optional; omission means unspecified, not uncorrected. The delivered quantity is recorded in `radiometricQuantity` | `FV` open identifiers: PlanetScope 6SV2.1, Tanager ISOFIT v2.9.5; `NV` representation rule |
| `brdfCorrection` | Mandatory; use `UNSPECIFIED` when the correction state is undisclosed. `NONE` explicitly means no correction was applied. Applied correction requires reflectance output; this applicability rule is local. Cross-scene balancing is `CompositeProfile.radiometricBalancing` | `FV` operation states: Pelican omits correction and ARPS supplies adjusted reflectance; `NV` normalized codes and applicability rule |
| `brdfOutputConvention` | only when `brdfCorrection = APPLIED`; NBAR describes the output convention, not a correction algorithm | `FV` NBAR in ARPS; `NV` separate optional-field representation and dependency |
| `cloudMask` | identifies the mask product; delivery is described through `assetLayer`. Omission means unspecified and does not establish mask absence | `FV` UDM2 / Cloud 2.0 in PSScene and Pelican; ARPS supplies a QA layer without a named algorithm; `NV` representation rule |
| `cloudMaskAlgorithm` | do not infer an algorithm from a mask product identifier; omit when undisclosed | `NV` optional open-string proposal; no algorithm names verified in the reviewed sources |
| `pansharpeningApplied` | true requires panchromatic and multispectral source imagery; the delivered product need not include the panchromatic band | `FV` operation in SkySat and Pelican; `NV` Boolean representation and applicability rule |
| `resolutionEnhancement` | NONE means no resolution enhancement; UPSAMPLED means finer sampling through resampling, SUPER_RESOLUTION means reconstruction of finer imagery | `FV` operation concepts in SkySat native imagery, Process API upsampling, SkySat super resolution and Visual SuperRes; `NV` normalized enum packaging |

Table: OpticalProcessingProfile dependencies and provenance. {#tbl:spec-opticalprocessingprofile-dependencies}

### StandardConformance *(value type)* {#spec-standardconformance}

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `standard` | enum | `SICD` \| `SIDD` \| `CPHD` \| `STAC` \| `OGC_EO` \| `CEOS_ARD` | `D` | Which standard the product conforms to |
| `version` | String | e.g. `1.2.1` | `D` | Version of that standard |

Table: StandardConformance attributes. {#tbl:spec-standardconformance-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `standard` | `SICD`, `SIDD` and `CPHD` are **NGA** standards, not OGC | `FV` NGA; Capella declares SICD |
| `version` | **mandatory** — `SICD` without a version does not say whether 1.1, 1.2 or 1.3 is meant | `FV` Capella: `NGA.STND.0024-1_1.2.1` |

Table: StandardConformance dependencies and provenance. {#tbl:spec-standardconformance-dependencies}

## Quality

### QualityProfile

Root of the quality block, cardinality `0..1`.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|------------|---------|--------|---|--------|
| `qualityQualifier` | `QualityQualifier` `[1..3]` | see [QualityQualifier](#spec-qualityqualifier) | `D` | **Where the quality figures come from and how a single figure was arrived at, per group of figures** — one entry `ALL` for the whole block, or one entry per group |
| `qualityValidIncidence` | `AngleRange` `[0..1]` | 5 – 60° | `D` | **The incidence range in which all quality figures hold** (SAR) |
| `qualityValidOffNadir` | `AngleRange` `[0..1]` | 0 – 60° | `D` | **The off-nadir range in which all quality figures hold** (optical) |

Table: QualityProfile attributes. {#tbl:spec-qualityprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `qualityQualifier` | `ALL` excludes other entries; otherwise each group (`RADIOMETRIC`, `GEOMETRIC`, `INTERPRETABILITY`) appears at most once. A vendor may publish a measured geolocation accuracy and a theoretical noise floor for the same product, so one posture for the whole block is too coarse, while one per attribute would mean twenty-six | `FV` basis: ESA states its published values are theoretical, most vendors state nothing; `PV` aggregation: no vendor declares it; `NV` the split by group is **constructed** |
| `qualityValidIncidence` | mandatory when `sensorType = SAR`. A subset of `incidenceAngle`; choosing an angle outside it raises a warning | `FV` ICEYE: *Performant Incidence Range* versus *Time Dominant*; Capella: standard / extended / custom |
| `qualityValidOffNadir` | mandatory when `sensorType = OPTICAL`. A subset of `offNadirAngle`; choosing an angle outside it raises a warning | `PV` optical vendors state quality figures for a limited off-nadir range |

Table: QualityProfile dependencies and provenance. {#tbl:spec-qualityprofile-dependencies}

### RadiometricQuality *(abstract)*

| Attribute | Type · cardinality | Domain | Role | Meaning |
|------------|----------|--------|--|--------|
| `radiometricAccuracyAbs` | `RadiometricFigure` | 0.1 – 3.0 dB (SAR), 1 – 10 % (optical) | `D` | Deviation from truth, **excluding** speckle |
| `radiometricAccuracyRel` | `RadiometricFigure` | 0.05 – 1.0 dB (SAR), 0.5 – 5 % (optical) | `D` | Repeatability between passes |

Table: RadiometricQuality attributes. {#tbl:spec-radiometricquality-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `radiometricAccuracyAbs` | requires `sigmaMultiplier` | `FV` ESA: 1 dB @ 3σ |
| `radiometricAccuracyRel` | **an order of magnitude better** than absolute — a buyer building a time series looks only at this one | `FV` ESA: 0.1 dB |

Table: RadiometricQuality dependencies and provenance. {#tbl:spec-radiometricquality-dependencies}

### SarRadiometricQuality

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-----------------|--------|-----|--|--------|
| `neszMin` | Decimal · dB | −35 – −5 | `D` | Best (most negative) noise floor across the swath |
| `neszMax` | Decimal · dB | −35 – −5 | `D` | Worst |
| `radiometricResolution` | Decimal · dB `[0..1]` | 0.5 – 5.0 | `D` | Uncertainty arising **from** speckle |
| `azimuthAmbiguityRatio` | Decimal · dB `[0..1]` | −40 – −15 | `D` | Azimuth ambiguities |
| `rangeAmbiguityRatio` | Decimal · dB `[0..1]` | −40 – −15 | `D` | Range ambiguities |
| `distributedTargetAmbiguityRatio` | Decimal · dB `[0..1]` | −40 – −15 | `D` | DTAR — distributed target |
| `pointTargetAmbiguityRatio` | Decimal · dB `[0..1]` | −40 – −15 | `D` | PTAR — point target |

Table: SarRadiometricQuality attributes. {#tbl:spec-sarradiometricquality-attributes}

| Attribute | Depends on | Source |
|---------------|------------|-------------|
| `neszMin` / `Max` | determines which surfaces drown in noise | `FV` ESA, ICEYE |
| `radiometricResolution` | distinct from accuracy, which **excludes** speckle | `FV` ESA Product Definition |
| `azimuthAmbiguityRatio` / `rangeAmbiguityRatio` | **directional** convention | `FV` ICEYE |
| `distributedTargetAmbiguityRatio` / `pointTargetAmbiguityRatio` | **target-type** convention — not alternative names for the previous pair | `FV` ESA: DTAR −22.3 dB, PTAR −32.2 dB |

Table: SarRadiometricQuality dependencies and provenance. {#tbl:spec-sarradiometricquality-dependencies}

> [!NOTE]
> **Four ambiguity fields, not two plus a convention field.** The 10 dB gap
> between DTAR and PTAR shows these are different quantities. A vendor fills in
> whichever they publish; a `convention` field would force the buyer to know both
> conventions in order to read the number.

### OpticalRadiometricQuality

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `snr` | `SnrFigure` `[0..*]` | see [SnrFigure](#spec-snrfigure) | `D` | Signal-to-noise ratio, one entry per band set |
| `nedt` | `NedtFigure` `[0..*]` | see [NedtFigure](#spec-nedtfigure) | `D` | Noise-equivalent temperature difference, one entry per thermal band set |

Table: OpticalRadiometricQuality attributes. {#tbl:spec-opticalradiometricquality-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `snr` | optional figure; when supplied, state its reference radiance | `NV` figure structure, domain and reference requirement are model proposals in this repository review; SkySat and Tanager discuss SNR without numerical figures |
| `nedt` | optional; thermal bands only (`commonName` is `LWIR`, `LWIR11` or `LWIR12`, or `centreWavelength` in 8 – 14 µm); when supplied, state its reference temperature | `NV` figure structure, domains and thermal/reference dependencies are model proposals in this repository review |

Table: OpticalRadiometricQuality dependencies and provenance. {#tbl:spec-opticalradiometricquality-dependencies}

### SnrFigure *(value type)* {#spec-snrfigure}

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------|--------|------------|--|--------|
| `band` | String `[1..*]` | `SpectralBand.bandName` | `D` | Which bands the figure holds for |
| `snr` | Decimal | 10 – 1000 | `D` | Signal-to-noise ratio |
| `referenceRadiance` | Decimal · W m^-2 sr^-1 µm^-1 | > 0 | `D` | Radiance at which the figure holds |

Table: SnrFigure attributes. {#tbl:spec-snrfigure-attributes}

<!-- sources: band, snr, referenceRadiance -->

**Dependencies and provenance:** `NV` for all fields, domains, band grouping
and the requirement to state `referenceRadiance` whenever an optional SNR
figure is supplied. No numerical optical SNR figure with reference conditions
was found in the reviewed repository. The 10–1000 interval is retained as an
unverified model proposal. Reconstruction PSNR is a different metric.

### NedtFigure *(value type)* {#spec-nedtfigure}

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-----------|-------|------------|--|--------|
| `band` | String `[1..*]` | `SpectralBand.bandName` | `D` | Which thermal bands the figure holds for |
| `nedt` | Decimal · K | 0.01 – 1 | `D` | Noise-equivalent temperature difference |
| `referenceTemperature` | Decimal · K | 200 – 350 | `D` | Scene temperature at which the figure holds |

Table: NedtFigure attributes. {#tbl:spec-nedtfigure-attributes}

<!-- sources: band, nedt, referenceTemperature -->

**Source:** `NV` for all fields, domains, band grouping and the requirement
to state `referenceTemperature` whenever an optional NEdT figure is supplied.
The reviewed repository did not establish these figures or reference conditions;
0.01–1 K and 200–350 K remain unverified model proposals.

### GeometricQuality

Optical products use this class as it is; SAR products use `SarGeometricQuality`.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------------|-----------|----|--|-------|
| `geolocationAccuracy` | `GeolocationAccuracy` | 0.01 – 30 m | `D` | Pixel position accuracy without control points |
| `channelCoRegistrationAccuracy` | Decimal · pixel `[0..1]` | 0.01 – 1.0 | `D` | Offset between polarisation channels |

Table: GeometricQuality attributes. {#tbl:spec-geometricquality-attributes}

| Attribute | Depends on | Source |
|--------------|-------------|-------------|
| `geolocationAccuracy` | where the figure came from is stated for the geometric group as a whole, in `qualityQualifier` | `FV` ESA: ALE 7 m (NRT); ICEYE reports RMSE |
| `channelCoRegistrationAccuracy` | SAR: meaningful **only** when `polarizationMode ≠ SINGLE`. Optical: the offset between spectral bands | `FV` a precondition of polarimetry and of band ratios |

Table: GeometricQuality dependencies and provenance. {#tbl:spec-geometricquality-dependencies}

### SarGeometricQuality

Buyer-supplied control points are a SAR construct: no established practice for their automatic use was found for optical products.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|-------------------------------|--------------------|-----------------|----|--------|
| `peakSideLobeRatioRange` | Decimal · dB `[0..1]` | −35 – −10 | `D` | PSLR in range |
| `peakSideLobeRatioAzimuth` | Decimal · dB `[0..1]` | −35 – −10 | `D` | PSLR in azimuth |
| `integratedSideLobeRatioRange` | Decimal · dB `[0..1]` | −30 – −5 | `D` | ISLR in range |
| `integratedSideLobeRatioAzimuth` | Decimal · dB `[0..1]` | −30 – −5 | `D` | ISLR in azimuth |
| `gcpSupported` | Boolean | `true` \| `false` | `D` | Whether the product accepts buyer-supplied control points |
| `gcpFormatAccepted` | enum `[0..*]` | `CSV` \| `SHAPEFILE` \| `GEOJSON` \| `VENDOR_TEMPLATE` | `D` | Accepted control-point file formats |
| `gcpTypeAccepted` | enum `[0..*]` | `CORNER_REFLECTOR` \| `TRANSPONDER` \| `SURVEYED_FEATURE` | `D` | Which kinds of control point the seller accepts |
| `gcpMinCount` | Integer `[0..1]` | 3 – 100 | `D` | Minimum number of points |
| `gcpMaxCount` | Integer `[0..1]` | 3 – 100 | `D` | Maximum number of points |
| `gcpAccuracyRequired` | Decimal · m `[0..1]` | 0.01 – 5.0 | `D` | Required accuracy of the buyer's points |
| `geolocationAccuracyWithGcp` | `GeolocationAccuracy` `[0..1]` | 0.01 – 30 m | `D` | Accuracy **after** applying the points |
| `gcpSet` | `GcpSet` `[0..1]` | open domain | `C` | The submitted control points |

Table: SarGeometricQuality attributes. {#tbl:spec-sargeometricquality-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `peakSideLobeRatio*` | holds **only** for the `weightingFunction*` declared in the same direction | `FV` ESA: Range PSLR < −21.2 dB for IW; ICEYE: −20 dB with Taylor |
| `integratedSideLobeRatio*` | as above | `FV` ESA |
| `gcpSupported` | `true` unlocks the remaining GCP fields | `FV` commercial vendors |
| `gcpFormatAccepted`, `gcpMinCount`, `gcpMaxCount`, `gcpAccuracyRequired` | all condition the validity of `geolocationAccuracyWithGcp` | `FV` commercial vendors |
| `gcpTypeAccepted` | `gcpSet.pointType` must be a subset of it. In radar geometry the kind matters as much as the accuracy: a corner reflector or a transponder is a bright point with a known phase centre, while a surveyed natural feature may be faint or displaced by layover | `NV` **no vendor publishes it** |
| `geolocationAccuracyWithGcp` | holds **only** when the submitted points meet those conditions | `FV` commercial vendors |
| `gcpSet` | the only buyer input in this class | `FV` open-domain input pattern |

Table: SarGeometricQuality dependencies and provenance. {#tbl:spec-sargeometricquality-dependencies}

### InterpretabilityQuality

Optical products use this class directly; SAR products use `SarInterpretabilityQuality`.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `niirs` | Decimal `[0..1]` | 1 – 9 | `D` | How much an analyst can extract from the image |
| `niirsScale` | enum `[0..1]` | `VISIBLE` \| `IR` \| `MS` \| `RADAR` | `D` | Which NIIRS scale the figure is stated on |

Table: InterpretabilityQuality attributes. {#tbl:spec-interpretabilityquality-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `niirs` | National Imagery Interpretability Rating Scale; higher is better. Replaces the SAR `rniirs`, stated as `niirsScale = RADAR` | `FV` ICEYE: 5.5 for Spot, 7.2 for Dwell Precise |
| `niirsScale` | mandatory when `niirs` is given. The scales differ, so figures on different scales are not comparable | `NV` NIIRS is published as separate visible, infrared, multispectral and radar scales |

Table: InterpretabilityQuality dependencies and provenance. {#tbl:spec-interpretabilityquality-dependencies}

### SarInterpretabilityQuality

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------|---------|-----|-------|---------|
| `informationDensity` | Decimal · bit/m² `[0..1]` | 1 – 2000 | `D` | How much information a unit of area carries |

Table: SarInterpretabilityQuality attributes. {#tbl:spec-sarinterpretabilityquality-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `informationDensity` | ICEYE reports **the same quantity** under the name RGIQE | `FV` ICEYE performance tables |

Table: SarInterpretabilityQuality dependencies and provenance. {#tbl:spec-sarinterpretabilityquality-dependencies}

## Delivery

### DeliveryProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|----------|---------|---------|---|---------|
| `fileFormat` | **`FileFormatSpec`** `[1..*]` | see [FileFormatSpec](#spec-fileformatspec) | `D · C` | The format pairings the product is delivered in - container plus the metadata that comes with it |
| `assetLayer` | `AssetLayer` `[1..*]` | see [AssetLayer](#spec-assetlayer) | `D · C` | Raster layers in the package |
| `volumeMinGB` | Decimal · GB | 0.05 – 60 | `D` | Smallest typical delivery volume |
| `volumeMaxGB` | Decimal · GB | 0.05 – 60 | `D` | Largest |
| `maxBandFileSize` | Decimal · GB | 0.001 – 60 | `D` | **Hard ceiling on a single band file.** A different quantity from the two above, which bound the whole package |
| `deliveryChannel` | enum `[1..*]` | `S3` \| `HTTPS` \| `SFTP` \| `API` \| `OGC_SERVICE` \| `PHYSICAL_MEDIA` | `D · C` | How the buyer receives the data |
| `ogcService` | enum `[0..*]` | `WMS` \| `WMTS` \| `WCS` \| `WFS` | `D` | Which OGC services, when the channel is `OGC_SERVICE` |
| `multiSceneDelivery` | enum `[1..*]` | `SEPARATE` \| `MOSAIC` | `D · C` | Whether *n* scenes arrive separately or as one mosaic |

Table: DeliveryProfile attributes. {#tbl:spec-deliveryprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `fileFormat` | `NITF` is an NGA standard, not OGC. A **pairing** rather than two parallel lists, because a vendor running a current and a legacy set has two pairings, and two lists imply combinations that do not exist | `FV` all vendors; ICEYE runs COG with STAC alongside GeoTIFF with proprietary XML |
| `maxBandFileSize` | decides whether the recipient must handle BigTIFF | `FV` Sentinel-1 guarantees no GeoTIFF band in a product slice exceeds 2 GB |
| `assetLayer` | an order must contain every `ALWAYS` role; adding `ON_REQUEST` roles invalidates `volume*` | `FV` STAC `item_assets` at collection level |
| `volumeMinGB` / `MaxGB` | **the range applies to the full acquisition**, not to a cut-out | `FV` ICEYE, ESA |
| `deliveryChannel` | narrowed by `securityClassification`; `OGC_SERVICE` alone without `WCS` makes pixel values inaccessible | `FV` all vendors |
| `ogcService` | **WMS and WMTS return a picture, WCS returns values** | `FV` OGC service standards |
| `multiSceneDelivery` | `MOSAIC` requires scenes from a permitted time window | `FV` commercial vendors |

Table: DeliveryProfile dependencies and provenance. {#tbl:spec-deliveryprofile-dependencies}

### AssetLayer *(value type)* {#spec-assetlayer}

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|---|---|---|---|
| `role` | enum | see [AssetRole](#spec-assetrole) | `D` | What the layer contains |
| `presence` | enum | `ALWAYS` \| `ON_REQUEST` | `D` | Whether the layer is always in the package or the buyer selects it |

Table: AssetLayer attributes. {#tbl:spec-assetlayer-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `role` | roles required by CEOS ARD must carry `presence = ALWAYS` — see [mapping](#spec-ceos-ard-roles) | `FV` STAC SAR Extension, *Best Practices, Asset Roles* |
| `presence` | `ON_REQUEST` means the buyer selects the layer at order time | `PV` ASF HyP3 lets the buyer choose the DEM, incidence-angle map, scattering-area map and layover/shadow mask. **Unverified for ICEYE and Capella** |

Table: AssetLayer dependencies and provenance. {#tbl:spec-assetlayer-dependencies}

## Composite and licensing

### CompositeProfile

Present whenever the output **combines several captures**: temporal composites (`L3`) and single-date mosaics.

| Attribute | Type · cardinality | Domain | Role | Meaning |
|---|-|---|-|-|
| `temporalAggregation` | enum | `SINGLE_DATE` \| `DAILY` \| `WEEKLY` \| `TEN_DAY` \| `MONTHLY` \| `SEASONAL` \| `ANNUAL` \| `CUSTOM` | `D · C` | Temporal aggregation period |
| `aggregationPeriod` | `Duration` `[0..1]` | 1 d – 5 years | `D · C` | Exact period under `CUSTOM` |
| `gridReferenceSystem` | enum | `MGRS` \| `UTM` \| `GEOGRAPHIC` \| `EASE_GRID_2` \| `OTHER` | `D · C` | Grid the variables are mapped onto |
| `gridSpacing` | Decimal · m | 10 – 25,000 | `D · C` | Grid cell size |
| `compositingMethod` | enum `[0..1]` | `MEDIAN` \| `MEAN` \| `OTHER` | `D` | How the value of a cell is chosen from the source observations |
| `normalizedIncidenceAngle` | Decimal · ° `[0..1]` | 5 – 60 | `D` | Reference angle all contributing acquisitions were normalised to |
| `gapFillingMethod` | enum | `NONE` \| `TEMPORAL_INTERPOLATION` \| `SPATIAL_INTERPOLATION` \| `NEAREST_VALID` \| `OTHER` | `D` | How cells without observations were filled |
| `minSourceAcquisitions` | Integer `[0..1]` | 1 – 365 | `D` | SAR only: declared minimum number of source acquisitions contributing to each composite cell |
| `radiometricBalancing` | enum `[0..1]` | `NONE` \| `HISTOGRAM_MATCHING` \| `RELATIVE_NORMALISATION` | `D` | Colour balancing across seamlines |

Table: CompositeProfile attributes. {#tbl:spec-compositeprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `temporalAggregation` | `SINGLE_DATE` is a mosaic of captures from one date; the other values are temporal composites. The class is present whenever captures are combined, not only at `L3` | `FV` NASA EOSDIS: L3A as periodic summaries; single-date mosaics from commercial optical vendors |
| `aggregationPeriod` | mandatory under `CUSTOM` | `FV` derived |
| `compositingMethod` | mandatory when `sensorType = OPTICAL`; this mandatory status is a local rule | `PV` MEDIAN in CLMS LST, MEAN in MODIS MYD21A2; normalized codes and OTHER catch-all, which accommodates Planet input-order overlays |
| `gridReferenceSystem` / `gridSpacing` | NASA's definition of L3 rests on a uniform grid | `FV` NASA EOSDIS |
| `normalizedIncidenceAngle` | only when `geophysicalVariable = BACKSCATTER`; other variables are not normalised to an angle. Optional even then: terrain-flattened `gamma^0` (`backscatterConvention = gamma0` with `terrainHandling = DEM_RADIOMETRIC`) is generally composited without a further normalisation. A backscatter composite with neither shows striping along orbit tracks | `FV` scattering physics |
| `gapFillingMethod` | — | `NV` **no source** — a construct of this model |
| `minSourceAcquisitions` | mandatory when `sensorType = SAR`; inapplicable to optical products | `NV` declared minimum, 1–365 domain and SAR-only applicability remain model rules; observation-count layers do not establish a guaranteed minimum |
| `radiometricBalancing` | mandatory when `sensorType = OPTICAL`; this mandatory status is a local rule. NONE means no cross-scene balancing and does not identify analytic products. Single-scene view/sun normalization is `brdfCorrection` | `PV` complete enum: Planet mosaics document radiometric/tonal balancing and normalized SR mosaics use common reference targets; HISTOGRAM_MATCHING remains unverified |

Table: CompositeProfile dependencies and provenance. {#tbl:spec-compositeprofile-dependencies}

### LicensingProfile

| Attribute | Type · cardinality | Domain | Role | Meaning |
|------------|-----|---------|---|-----------|
| `licenceModel` | enum | `OPEN_DATA` \| `SINGLE_USER` \| `MULTI_USER` \| `ENTERPRISE` \| `RESELL_PERMITTED` | `D` | Which rights the buyer receives |
| `eulaTemplate` | enum | `STANDARD` \| `GOVERNMENT` \| `MULTI` \| `CUSTOM` | `D` | Which document the buyer signs |
| `permittedPurpose` | enum `[1..*]` | `COMMERCIAL` \| `NON_COMMERCIAL` \| `RESEARCH` \| `HUMANITARIAN` | `D` | For what purpose the data may be used |
| `eligibleBuyerClass` | enum `[1..*]` | `ANY` \| `GOVERNMENT_ONLY` \| `ACCREDITED_ONLY` | `D` | Who may buy |
| `exportControl` | enum `[1..*]` | `NONE` \| `ITAR` \| `EAR` \| `EU_DUAL_USE` | `D` | Which export-control regime applies |
| `securityClassification` | enum | `UNCLASSIFIED` \| `CONTROLLED` \| `CLASSIFIED` | `D` | Classification assigned by a state authority |

Table: LicensingProfile attributes. {#tbl:spec-licensingprofile-attributes}

| Attribute | Depends on | Source |
|---|---|---|
| `licenceModel` | — | `FV` STAC `license` (SPDX in 1.1); vendor practice |
| `eulaTemplate` | **the name of the document, not its content** — distinct from `licenceModel`, which describes the rights | `FV` vendor practice |
| `permittedPurpose` | — | `FV` ESA and commercial vendor licences |
| `eligibleBuyerClass` | `CLASSIFIED` excludes `ANY` | `FV` vendor licences |
| `exportControl` | — | `FV` ITAR, EAR, EU dual-use regulation |
| `securityClassification` | **narrows `deliveryChannel`** — the only place where the legal layer constrains the technical one | `FV` OGC `eo:securityConstraints` |

Table: LicensingProfile dependencies and provenance. {#tbl:spec-licensingprofile-dependencies}

## Simple value types

### TimePeriod {#spec-timeperiod}

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `startDateTime` | DateTime `[0..1]` | — | Beginning of the interval. Absent means unbounded in the past |
| `endDateTime` | DateTime `[0..1]` | — | End of the interval. Absent means unbounded in the future |

Table: TimePeriod attributes. {#tbl:spec-timeperiod-attributes}

Used by `timeOfInterest`.

<!-- sources: startDateTime, endDateTime -->

**Source:** `FV` TMF `TimePeriod`, read in PSID620 and PSID622 - the field
description says outright *"a deadline (endDateTime only), a startDateTime only,
or both"*, so **an open interval is supported natively**.

> [!NOTE]
> **Why a pair rather than an ISO 8601 interval string.** STAC, STAPI and OGC
> API Features require `2026-10-01T00:00:00Z/..`. Letting that into the inside
> of PSI would give one quantity **two encodings within one standard** - which
> is where two copies of one truth drift apart. The conversion lives at the
> STAC/STAPI adapter only, which is where another party's format is adopted
> anyway.

### ServiceArea

| Attribute | Type | Domain | Meaning |
|------------------|-------|----------------------------------------------|---------|
| `area` | **GeoJSON** | schema `https://geojson.org/schema/GeoJSON.json` | The geometry this entry covers |
| `coverageType` | enum | `INCLUDED` \| `EXCLUDED` | Whether the geometry is served or withheld |
| `restrictionBasis` | enum | `ORBITAL` \| `COMMERCIAL` \| `REGULATORY` | Why the limit is drawn where it is |
| `note` | String `[0..1]` | open domain | Names the instrument of the restriction, where there is one |

Table: ServiceArea attributes. {#tbl:spec-servicearea-attributes}

<!-- sources: area, coverageType, restrictionBasis, note -->

**Source:** `NV` a construct of this model, forced by PSID620
(`ProductOffering.place` is a bare `PlaceRef`) and by the absence of a Place API
in PSI.

> [!NOTE]
> **What `restrictionBasis` is for.** The three kinds of limit **behave
> differently**: an orbital one is physics and will not move, a commercial one
> is a decision the seller can revisit, a regulatory one can change **without
> either party acting**. A buyer planning a three-year campaign needs that
> difference; the geometry alone will not tell them.
>
> Written as inclusions and exclusions rather than one polygon, because a
> worldwide product with two embargoes is two exclusions - cutting the holes by
> hand loses **why** the hole is there.

### FileFormatSpec *(value type)* {#spec-fileformatspec}

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `format` | enum | `COG` \| `GEOTIFF` \| `NITF` \| `HDF5` \| `NETCDF` \| `PNG` | Raster container format |
| `metadataFormat` | enum | `STAC` \| `OGC_EO` \| `VENDOR_PROPRIETARY` \| `NONE` | Metadata standard delivered with this format |
| `metadataExtensions` | String `[0..*]` | e.g. `sar`, `sat`, `view`, `proj` | Which extensions of the metadata standard are populated. Allowed only when `metadataFormat = STAC` |
| `deprecated` | Boolean `[0..1]` | — | Whether the vendor maintains this pairing for compatibility only. Absent means current |

Table: FileFormatSpec attributes. {#tbl:spec-fileformatspec-attributes}

Used by `fileFormat` in `DeliveryProfile`.

<!-- sources: format, metadataFormat, metadataExtensions, deprecated -->

**Source:** `NV` a construct of this model, forced by a vendor practice the previous
shape could not express: ICEYE runs COG with STAC JSON as its current set and GeoTIFF
with proprietary XML as legacy. A list of formats beside a single metadata standard
cannot say which goes with which, and a list beside a list implies four combinations
where two exist. `metadataExtensions` belongs to the pairing for the same reason: two
pairings may populate different extensions. Extension list `FV` STAC: `sar` 1.3.2,
`sat`, `proj`, `view`.

> [!NOTE]
> **Why `deprecated` and not `isLegacy`.** "Legacy" is an observation about age; a
> format can be old and fully supported. `deprecated` is an obligation about the
> future - it tells the buyer not to build a new integration on this pairing, which is
> what the buyer acts on. It is also the term a reader already knows from OpenAPI, JSON
> Schema and STAC, and none of the model's other nine boolean fields carries an `is`
> prefix.
>
> **No sunset date.** A deprecation without a date says "sometime", and a buyer signing
> a multi-year agreement would want to know when. No vendor publishes one; the carrier
> for it, should that change, is `validFor`, which the model already has. Inventing a
> field for a declaration nobody makes is the same error as declaring a domain nobody
> stated.

### Duration {#spec-duration}

A **length** of time with no position on the calendar. An absolute interval is
`TimePeriod` ([TimePeriod](#spec-timeperiod)) and the two are never interchanged.

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `amount` | Integer | ≥ 0 | Number of units |
| `unit` | enum | `MILLISECOND` \| `SECOND` \| `MINUTE` \| `HOUR` \| `DAY` \| `WEEK` \| `MONTH` \| `YEAR` | Unit |

Table: Duration attributes. {#tbl:spec-duration-attributes}

<!-- sources: amount, unit -->

**Source:** `NV` a construct of this model — it lets an offering narrow by range,
which an enum of tiers ("fast delivery", "standard") does not allow.

> [!NOTE]
> **Why the list reaches down to `MILLISECOND`.** `amount` is an integer, and
> the shortest real value in this domain is sub-second: a Sentinel-1
> interferometric-wide burst illuminates a point for roughly 0.8 s, so without
> a finer unit `illuminationTime` could not be stated for the mode that
> produces most of the world's free SAR imagery.

### AngleRange

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `min` | Decimal · ° | −90 – 360 | Lower bound |
| `max` | Decimal · ° | −90 – 360 | Upper bound |

Table: AngleRange attributes. {#tbl:spec-anglerange-attributes}

Used by `incidenceAngle`, `offNadirAngle`, `qualityValidIncidence`, `qualityValidOffNadir`, `Resolution.referenceAngle`, `convergenceAngle`, and the optical `viewingAzimuth`, `sunElevation`, `sunAzimuth`.

The domain depends on the use: 0 – 90° for incidence and off-nadir angles,
−90 – 90° for sun elevation, 0 – 360° for azimuths. An azimuth range may cross
north, written with `min > max` (e.g. 315 – 45°).

<!-- sources: min, max -->

**Source:** `NV` a construct of this model. Incidence angle and off-nadir angle are
**not automatically convertible**, hence separate fields of the same type rather
than one field.

### ServiceCommitment

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `duration` | `Duration` | — | How much time |
| `commitmentLevel` | enum | `BEST_EFFORT` \| `TARGET` \| `GUARANTEED` | How strong the commitment is |
| `achievementRate` | Percent `[0..1]` | 0 – 100 | Declared attainment rate |

Table: ServiceCommitment attributes. {#tbl:spec-servicecommitment-attributes}

| `commitmentLevel` value | Meaning |
|---|---|
| `BEST_EFFORT` | no commitment; the figure describes a typical value |
| `TARGET` | the vendor measures and publishes attainment, but with no remedy on failure |
| `GUARANTEED` | a contractual commitment with consequences on breach |

Table: commitmentLevel values. {#tbl:spec-commitmentlevel-values}

`achievementRate` becomes mandatory under `TARGET` and `GUARANTEED`.

<!-- sources: duration, commitmentLevel, achievementRate -->

**Source:** `FV` vendor SLA practice; `{8 h, GUARANTEED, 99%}` and
`{8 h, BEST_EFFORT}` are two different products behind the same number.

### RadiometricFigure

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `value` | Decimal | 0.01 – 5 dB (SAR), 0.1 – 10 % (optical) | The value. Unit fixed by `sensorType`: dB for SAR, % for optical |
| `sigmaMultiplier` | Integer | 1 \| 2 \| 3 | Standard-deviation multiple |

Table: RadiometricFigure attributes. {#tbl:spec-radiometricfigure-attributes}

<!-- sources: value, sigmaMultiplier -->

**Source:** `FV` the ESA Product Definition states 1 dB @ 3σ, the Annual
Performance Report 2025 states 0.317 dB @ 1σ. Converted: 0.317 × 3 ≈ 0.95 dB @ 3σ —
**the figures agree**, and without the multiplier they look like a threefold
difference.

### GeolocationAccuracy

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `value` | Decimal · m | 0.01 – 30 | The value |
| `metric` | enum | `UNDEFINED` \| `CE90` \| `CE95` \| `LE90` \| `RMSE` \| `SIGMA_1` \| `SIGMA_3` | Which statistic it represents |
| `terrainCorrected` | Boolean | `true` \| `false` | Whether it is post terrain correction |
| `ephemerisClass` | enum `[0..1]` | `PREDICTED` \| `RESTITUTED` \| `PRECISE` | For which ephemeris class it holds. Mandatory when `sensorType = SAR` |

Table: GeolocationAccuracy attributes. {#tbl:spec-geolocationaccuracy-attributes}

<!-- sources: value, metric, terrainCorrected, ephemerisClass -->

**Source:** `FV` ESA marks its declaration `(NRT)`, i.e. for predicted ephemeris;
ICEYE reports RMSE after terrain correction; Capella (2020) publishes a figure
**with no statistic** — hence `UNDEFINED`. Where the figure came from is stated
for the geometric group as a whole, in `qualityQualifier` ([QualityQualifier](#spec-qualityqualifier)).
Optical products do not state `ephemerisClass`: their geolocation is dominated by
attitude knowledge, and the value states the result. Rational polynomial
coefficients are a delivered layer (`assetLayer` role `rpc`), not a qualifier
of the figure.

> [!NOTE]
> **The basis of the geometric group and `ephemerisClass = PREDICTED` are two
> different things.** The first says where the figure came from; the second says
> for which input data it holds. A **measured** value for a **predicted** orbit
> is the most common case in performance reports.

### SceneReference

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `catalogueRef` | URI | open | Which catalogue |
| `collectionId` | String | open | Which collection within it |
| `itemId` | String | open | Which item within that collection |

Table: SceneReference attributes. {#tbl:spec-scenereference-attributes}

<!-- sources: catalogueRef, collectionId, itemId -->

**Source:** `FV` the STAC identity pattern. A bare scene identifier is ambiguous
across catalogues.

### GcpSet

| Attribute | Type | Domain | Meaning |
|---|---|---|---|
| `reference` | URI | open | Pointer to the uploaded file |
| `format` | enum | `CSV` \| `SHAPEFILE` \| `GEOJSON` \| `VENDOR_TEMPLATE` | File format |
| `pointType` | enum `[1..*]` | `CORNER_REFLECTOR` \| `TRANSPONDER` \| `SURVEYED_FEATURE` | Which kinds of point the set contains |
| `epsgCode` | Integer | EPSG code | Coordinate system of the points |
| `pointCount` | Integer | 3 – 100 | How many points |
| `declaredAccuracy` | Decimal · m | 0.01 – 5.0 | Declared accuracy of the point measurements |

Table: GcpSet attributes. {#tbl:spec-gcpset-attributes}

Used by `gcpSet` in `SarGeometricQuality`. All fields carry role `C!` — the buyer supplies them. Validation includes
that every `pointType` is one of the `gcpTypeAccepted` values.

<!-- sources: reference, format, pointType, epsgCode, pointCount, declaredAccuracy -->

**Source:** `FV` commercial vendors offering geolocation improvement from
customer control points; `pointType` `NV` — no vendor publishes it.

### QualityQualifier *(value type)* {#spec-qualityqualifier}

| Attribute | Type | Domain | Meaning |
|------------|------|-----------|-----------|
| `scope` | enum | `ALL` \| `RADIOMETRIC` \| `GEOMETRIC` \| `INTERPRETABILITY` | Which group of quality figures the entry describes |
| `basis` | enum | `THEORETICAL` \| `MEASURED` \| `GUARANTEED` \| `NOT_STATED` | Where the figures of the group come from |
| `aggregation` | enum | `WORST_CASE` \| `TYPICAL` \| `RANGE` \| `MINIMUM_ACROSS_FLEET` \| `NOT_STATED` | How a single figure was arrived at where performance varies across sub-swaths, angles or satellites |

Table: QualityQualifier attributes. {#tbl:spec-qualityqualifier-attributes}

Used by `qualityQualifier` in `QualityProfile`, cardinality `1..3`. `ALL` excludes
other entries; otherwise each group appears at most once.

`NOT_STATED` records that the vendor published figures without saying what kind
they are — the same distinction `GeolocationMetric.UNDEFINED` draws — and is
distinct from omitting the entry. `MINIMUM_ACROSS_FLEET` exists because a
constellation's figures may hold for its best satellite or for all of them.

<!-- sources: scope, basis, aggregation -->

**Source:** `FV` basis — ESA states its published values are theoretical; most
vendors state nothing. `PV` aggregation — no vendor declares it; the field makes
the silence visible. `NV` the split by group is a construct of this model.

## Enumerations

### ProductType {#spec-producttype}

For `sensorType = SAR`, use the following codes.

| Code | Expansion | `dataType` | phase preserved | `processingLevel` |
|---|---|---|---|---|
| `RAW` | Raw / unfocused | `RAW` | — | `L0` |
| `SSC` | Single-look Slant-range Complex | `COMPLEX` | `true` | `L1A` |
| `SGC` | Single-look Ground projected Complex | `COMPLEX` | `true` | `L1A` |
| `SLC` | Single Look Complex | `COMPLEX` | `true` | `L1A` |
| `CPHD` | Compensated Phase History Data | `PHASE_HISTORY` | `true` | `L1A` |
| `MGD` | Multilooked Ground-range Detected | `AMPLITUDE` | `false` | `L1B` |
| `GRD` | Ground Range Detected | `AMPLITUDE` | `false` | `L1B` |
| `GEC` | Geocoded Ellipsoid Corrected | `AMPLITUDE` | `false` | `L1C` |
| `GTC` | Geocoded Terrain Corrected | `AMPLITUDE` | `false` | `L1C` |
| `RTC` | Radiometrically Terrain Corrected | `AMPLITUDE` | `false` | `L1C` |
| `OCN` | Ocean — geophysical variables | `GEOPHYSICAL` | `false` | `L2` |
| `COMPOSITE` | Gridded temporal composite | `GEOPHYSICAL` | `false` | `L3` |

Table: SAR ProductType codes. {#tbl:spec-producttype-codes}

**Source:** `FV` STAC `product:type`; values collected from ESA, ICEYE, Capella
and ASF. The `processingLevel` assignment is `NV` — see the note on
`processingLevel`.

For `sensorType = OPTICAL`, use the following codes. `SR` means surface
reflectance. `_ORTHO` identifies orthorectified output; the absence of that
suffix identifies non-orthorectified output. Panchromatic is represented by
the delivered bands, not by a code suffix.

| Code | `radiometricQuantity` | Orthorectified | `processingLevel` | Source |
|-------|----------|------|---------|--------|
| `DN` | `DN` | no | `L1A` | `FV` [Planet SkySat](https://docs.planet.com/data/imagery/skysat/): Basic L1A Panchromatic is uncalibrated and non-orthorectified |
| `DN_ORTHO` | `DN` | yes | `L1A` | `FV` [Planet SkySat](https://docs.planet.com/data/imagery/skysat/): Ortho Pansharpened is uncalibrated and orthorectified |
| `TOAR` | `TOA_RADIANCE` | no | `L1B` | `FV` [Planet SkySat](https://docs.planet.com/data/imagery/skysat/): Basic Analytic and Basic Panchromatic provide TOA radiance without orthorectification |
| `TOAR_ORTHO` | `TOA_RADIANCE` | yes | `L1B` | `FV` [Planet SkySat](https://docs.planet.com/data/imagery/skysat/): Ortho Analytic and Ortho Panchromatic provide orthorectified TOA radiance |
| `SR` | `SURFACE_REFLECTANCE` | no | `L2` | `FV` [Planet Tanager](https://docs.planet.com/data/imagery/tanager/): Basic surface-reflectance scenes |
| `SR_ORTHO` | `SURFACE_REFLECTANCE` | yes | `L2` | `FV` [Planet Tanager](https://docs.planet.com/data/imagery/tanager/): Ortho surface-reflectance scenes |
| `VISUAL_ORTHO` | `VISUAL` | yes | `L1B` | `FV` [Planet SkySat](https://docs.planet.com/data/imagery/skysat/): Ortho Visual provides color-corrected RGB imagery |

Table: Optical ProductType codes. {#tbl:spec-optical-producttype-codes}

Each product code requires the `radiometricQuantity` and `processingLevel`
listed in the table. The orthorectification column determines the permitted
`geometryProjection` and `terrainHandling` combinations in the
[optical geometry mapping](#tbl:spec-optical-producttype-geometry).

`FV` sources document the product categories, radiometry and
orthorectification. `NV` the product codes and processing-level assignments
are defined by this model; provider processing-level labels may differ.

`VISUAL_ORTHO` is an RGB visual product, not panchromatic output.
`SpectralBand.scale` and `offset` are not a physical calibration for its values.
`NV` this enum value and its
product-type mapping are local modeling conventions, informed by Planet's
documented visual processing.

Geometry and permitted terrain handling are specified in the
[optical mapping](#tbl:spec-optical-producttype-geometry).

### CollectionStrategy {#spec-collectionstrategy}

Image collection strategy. **Subtype selector for `CoverageGeometry`.**

| Code | How the sensor collects | Subtype | Characteristic | Source |
|-------------------|--------------|---------------|--------------|------------------|
| `STRIPMAP` | beam fixed relative to the platform, sweeps a swath | `SwathCoverage` | resolution constant along the strip | `FV` SAR vendor documentation reviewed (ESA, ICEYE, Capella) |
| `PARALLEL_STRIPMAP` | several strips in parallel | `SwathCoverage` | wider coverage at the same resolution | `FV` SAR vendor documentation reviewed (ESA, ICEYE, Capella) |
| `SCANSAR` | beam hops between sub-swaths | `SwathCoverage` | wide coverage at the cost of azimuth resolution | `FV` SAR vendor documentation reviewed (ESA, ICEYE, Capella) |
| `TOPSAR` | beam steers along track within a burst | `SwathCoverage` | like ScanSAR but without scalloping | `FV` SAR vendor documentation reviewed (ESA, ICEYE, Capella) |
| `SPOTLIGHT` | beam tracks a single point | `SceneCoverage` | best azimuth resolution, small extent | `FV` SAR vendor documentation reviewed (ESA, ICEYE, Capella) |
| `SLIDING_SPOTLIGHT` | beam tracks a point while advancing | `SceneCoverage` | a compromise between spotlight and stripmap | `FV` SAR vendor documentation reviewed (ESA, ICEYE, Capella) |
| `PUSHBROOM` | optical detector line acquires successive lines along track | `SwathCoverage` | continuous strip | `FV` Planet API `sensitivity_mode` explicitly includes pushbroom; also described for Sentinel-2 MSI |
| `FRAME` | optical area detector captures a two-dimensional frame | `SceneCoverage` | bounded frame footprint | `FV` SkySat documentation describes frame acquisition; `FRAME` is our normalized code |
| `CONICAL_SCAN` | optical scanner sweeps the line of sight around a cone | `SwathCoverage` | successive scans form a swath | `FV` Copernicus Sentinel-3 documentation describes SLSTR as conical-scanning; `CONICAL_SCAN` is our normalized code |
| `WHISKBROOM` | optical scanner sweeps across track as the platform advances | `SwathCoverage` | successive scan lines form a swath | `NV` based on general knowledge; no source confirming a specific instrument has been read |

Table: CollectionStrategy codes. {#tbl:spec-collectionstrategy-codes}

For `sensorType = SAR`, only the six radar codes above apply. For
`sensorType = OPTICAL`, use `PUSHBROOM`, `FRAME`, `CONICAL_SCAN` or `WHISKBROOM`.
For optical products the collection strategy follows from the instrument;
there is no separate imaging-principle attribute on `OpticalSensorProfile`.
The code records how the image was collected, not the shape of what is
delivered: cutting a delivered scene from a scanned strip does not change its
collection strategy.

**Source scope:** the per-code markers above cover the collection principles
and their meanings. `NV` the optical mapping to `CoverageGeometry` subtypes is
constructed by this model, rather than confirmed by those instrument
descriptions.
For SAR, the notion of a
*swath* does not exist in scene modes, and the notion of a *scene with fixed
dimensions* does not exist in swath modes — hence the split into subtypes.

### ProcessingLevel

| Code | Meaning |
|---|---|
| `L0` | raw, unfocused data |
| `L1A` | complex data, radar geometry |
| `L1B` | detected data, sensor ground geometry |
| `L1C` | geocoded data |
| `L2` | geophysical variables |
| `L3` | composite on a uniform space-time grid |

Table: ProcessingLevel codes. {#tbl:spec-processinglevel-codes}

The meanings above are the SAR ones. Optical products follow the NASA EOSDIS
definitions directly; the exact product-type assignments are in
[ProductType](#spec-producttype).

| Code | Optical meaning in this model |
|---|---|
| `L1A` | Digital numbers, not converted to instrument units (`DN`, `DN_ORTHO`) |
| `L1B` | Converted to instrument units: TOA radiance (`TOAR`, `TOAR_ORTHO`); visual imagery (`VISUAL_ORTHO`) as the closest fit |
| `L2` | Derived geophysical variable: surface reflectance (`SR`, `SR_ORTHO`) |

Table: Optical processing-level meanings. {#tbl:spec-optical-processinglevel-codes}

`L1C` is not used for optical; orthorectification is carried by the `_ORTHO`
suffix at every level. The current optical product types use neither `L0` nor `L3`. A non-ortho
product projected to a reference height retains its assigned `L1A`, `L1B` or
`L2` level; map projection alone does not make it an ortho product. Likewise,
combining captures does not automatically change an optical type to `L3`.

**Source:** `NV` NASA EOSDIS. The SAR equivalents of `L1A`/`L1B`/`L1C` are **our
own construction** — ESA collapses them into a single `L1`.
`FV` the optical meanings follow the EOSDIS definitions; `NV` the `L1B`
assignment of `VISUAL_ORTHO` is this model's choice.

### TaskingPriority {#spec-taskingpriority}

| Code | Meaning | Source |
|---|---|---|
| `BACKGROUND` | as-available, **may be pre-empted** | `FV` ICEYE |
| `COMMERCIAL` | FIFO prioritisation, statistical success > 90% | `FV` ICEYE |
| `STANDARD` | base tier | `FV` Capella, OpenCosmos |
| `PRIORITY` | elevated | `FV` Capella, OpenCosmos |
| `URGENT` | highest commercial | `FV` Capella |
| `EMERGENCY` | humanitarian / crisis | `FV` OpenCosmos (`HUMANITARIAN`, level 5) |

Table: TaskingPriority codes. {#tbl:spec-taskingpriority-codes}

> [!NOTE]
> The set is a **union of different vendors' values**, not an abstract scale.
> Mapping onto a numeric scale would require equivalence assumptions that the
> documentation does not support.

### TerrainHandling {#spec-terrainhandling}

| Code | What was done with relief | Example |
|---|---|---|
| `NONE` | nothing — radar geometry | all SLC products |
| `ELLIPSOID_FLAT` | projection onto the ellipsoid, no height | ICEYE GRD |
| `ELLIPSOID_SCENE_HEIGHT` | projection at a single averaged scene height | Capella GEC; optical "ortho ready" products |
| `ELLIPSOID_AZIMUTH_VARYING` | height varies along track, constant across | Sentinel-1 GRD |
| `DEM_GEOMETRIC` | orthorectification with an elevation model | Capella GEO; optical orthorectified products |
| `DEM_RADIOMETRIC` | geometric **and** radiometric slope correction; for optical, topographic illumination correction | ASF RTC, OPERA RTC-S1 |

Table: TerrainHandling codes. {#tbl:spec-terrainhandling-codes}

Optical products use `NONE`, `ELLIPSOID_SCENE_HEIGHT`, `DEM_GEOMETRIC` and
`DEM_RADIOMETRIC`.

**Source:** `FV` ESA, ICEYE, Capella, ASF. The values permitted for each
`productType` are in [`productType` → dependent fields](#spec-producttype-dependent-fields).

### AssetRole {#spec-assetrole}

| Code | What the layer contains |
|---|---|
| `amplitude` | detected image in ground geometry |
| `magnitude` | complex image with amplitude and phase |
| `beta0` | backscatter referenced to the slant plane |
| `sigma0` | backscatter referenced to the ground surface |
| `gamma0` | backscatter referenced to the plane perpendicular to the line of sight |
| `local-incidence-angle` | local incidence angle map |
| `ellipsoid-incidence-angle` | ellipsoid incidence angle map |
| `gamma-to-sigma-ratio` | gamma-to-sigma ratio map |
| `scattering-area` | scattering area map |
| `noise-power` | noise power map |
| `covmat` | normalised polarimetric covariance matrix |
| `prd` | polarimetric decomposition |
| `mask` | quality, layover and shadow mask |
| `calibration-lut` | calibration look-up tables |

Table: AssetRole codes: SAR. {#tbl:spec-assetrole-codes}

| Code | What the layer contains |
|---|---|
| `data` | image with no more specific role, such as digital numbers (`DN`, `DN_ORTHO`) |
| `reflectance` | image in reflectance |
| `radiance` | image in radiance |
| `temperature` | image in temperature |
| `visual` | image for viewing (true colour, enhanced) |
| `data-mask` | no-data mask |
| `cloud` | cloud mask |
| `cloud-shadow` | cloud shadow mask |
| `haze` | haze mask |
| `snow-ice` | snow and ice mask |
| `water-mask` | water mask |
| `floating-vegetation` | floating vegetation mask |
| `saturation` | saturation mask, **per band** |
| `terrain-shadow` | terrain shadow mask (slopes facing away from the sun) |
| `terrain-occlusion` | terrain occlusion mask (ground hidden from the sensor) |
| `sun-glint` | sun glint mask |
| `defective-pixel` | defective pixel mask, **per band** |
| `sun-azimuth` | sun azimuth angle per pixel or grid cell |
| `sun-elevation` | sun elevation angle per pixel or grid cell |
| `moon-azimuth` | moon azimuth angle per pixel or grid cell |
| `moon-elevation` | moon elevation angle per pixel or grid cell |
| `azimuth` | viewing azimuth angle per pixel or grid cell, **per band** where the detector layout makes it differ |
| `incidence-angle` | viewing incidence angle per pixel or grid cell, **per band** where the detector layout makes it differ |
| `rpc` | rational polynomial coefficients |
| `date` | selection composites: acquisition date of the observation chosen for each pixel |
| `source-scene` | selection composites: index of the source scene chosen for each pixel, with a lookup table of scene IDs |
| `observation-count` | composites: number of valid observations per pixel |

Table: AssetRole codes: optical. {#tbl:spec-assetrole-optical-codes}

Masks may come on a different grid than the image.

**Source:** `FV` STAC SAR Extension, *Best Practices, Asset Roles*; extended with
the roles CEOS ARD requires. Optical: `FV` STAC asset roles from the
[common list](https://github.com/radiantearth/stac-spec/blob/master/best-practices.md)
(`data`, `visual`, `date`, `data-mask`, `snow-ice`, `water-mask`), the
[EO extension](https://github.com/stac-extensions/eo) (`reflectance`, `temperature`,
`saturation`, `cloud`, `cloud-shadow`) and the
[View extension](https://github.com/stac-extensions/view) (the angle and terrain roles).
`sun-glint` and `floating-vegetation` are not STAC roles; they name layers from CEOS-ARD
Aquatic Reflectance, §2.9 and §2.15. The remaining roles are local names for documented layers:
`radiance` and `rpc` from [Planet SkySat](https://docs.planet.com/data/imagery/skysat/),
`haze` from [Planet UDM2](https://docs.planet.com/data/imagery/udm/), `defective-pixel`
from [Sentinel-2 L1C](https://sentiwiki.copernicus.eu/web/s2-processing), `source-scene`
and `observation-count` from the
[Sentinel-2 Global Mosaic](https://usermanual.readthedocs.io/en/stable/pages/ProductGuide.html).
The list is not exhaustive.

### Remaining enumerations {#spec-remaining-enumerations}

| Enumeration | Values |
|---|---|
| `SensorType` | `SAR` \| `OPTICAL` |
| `DataType` | `RAW` \| `COMPLEX` \| `AMPLITUDE` \| `PHASE_HISTORY` \| `GEOPHYSICAL` |
| `AccessMode` | `ARCHIVE` \| `TASKING` |
| `OrderingMode` | `BY_SCENE` \| `BY_CONSTRAINT` \| `BY_OPPORTUNITY` *(domain narrowed per access subtype - see [ArchiveAccess](#spec-archiveaccess) and [TaskingAccess](#spec-taskingaccess))* |
| `CoverageType` | `INCLUDED` \| `EXCLUDED` |
| `RestrictionBasis` | `ORBITAL` \| `COMMERCIAL` \| `REGULATORY` |
| `CatalogueInterface` | `STAC_API` \| `OGC_CSW` \| `OGC_API_RECORDS` \| `VENDOR_API` \| `WEB_UI_ONLY` |
| `AcquisitionPatternType` | `SINGLE` \| `STEREO` \| `RECURRING` \| `CONTINUOUS` |
| `StereoPassMode` | `SINGLE_PASS` \| `MULTI_PASS` |
| `IterationFailurePolicy` | `RETRY_IN_SLOT` \| `ROLL_TO_NEXT` \| `SKIP` |
| `PairingScheme` | `CONSECUTIVE` \| `COMMON_REFERENCE` \| `ALL_PAIRS` |
| `Exclusivity` | `NONE` \| `DELAYED` \| `PERMANENT` |
| `TargetGeometryType` | `POINT` \| `POLYGON` \| `CORRIDOR` |
| `FrequencyBand` | `X` \| `C` \| `S` \| `L` \| `P` |
| `Polarization` | `HH` \| `VV` \| `HV` \| `VH` |
| `PolarizationMode` | `SINGLE` \| `DUAL` \| `TWIN` \| `QUAD` |
| `ObservationDirection` | `LEFT` \| `RIGHT` |
| `OrbitDirection` | `ASCENDING` \| `DESCENDING` |
| `ResolutionAxis` | `RANGE` \| `AZIMUTH` \| `ALONG_TRACK` \| `ACROSS_TRACK` |
| `ResolutionPlane` | `SLANT` \| `GROUND` |
| `WeightingFunction` | `UNIFORM` \| `HAMMING` \| `HANN` \| `TAYLOR` \| `KAISER` \| `OTHER` |
| `GeometryProjection` | `SLANT_RANGE` \| `GROUND_RANGE_SENSOR` \| `SENSOR_GEOMETRY` \| `MAP_PROJECTED` |
| `ElevationModel` | `NONE` \| `SRTM_30` \| `SRTM_90` \| `COP_DEM_GLO_30` \| `COP_DEM_GLO_90` \| `ASTER_GDEM` \| `NATIONAL` \| `CUSTOMER_SUPPLIED` \| `OTHER` |
| `MapProjectionFamily` | `UTM_WGS84` \| `POLAR_STEREOGRAPHIC` \| `GEOGRAPHIC_WGS84` \| `NATIONAL_GRID` \| `OTHER` |
| `BackscatterRef` | `DN` \| `beta0` \| `sigma0` \| `gamma0` |
| `PixelScale` | `POWER` \| `AMPLITUDE` \| `DECIBEL` |
| `PixelDataType` | `UINT8` \| `UINT16` \| `INT16` \| `FLOAT32` \| `CINT16` \| `CFLOAT32` |
| `SpeckleFilter` | `NONE` \| `LEE` \| `REFINED_LEE` \| `GAMMA_MAP` \| `OTHER` |
| `ArdFamily` | `NRB` \| `POL` \| `ORB` \| `GSLC` \| `INSAR` \| `CB` \| `SR` \| `ST` \| `AR` \| `NLSR` \| `SBT` \| `NONE` |
| `ArdConformanceLevel` | `THRESHOLD` \| `GOAL` \| `NONE` |
| `ConformanceStandard` | `SICD` \| `SIDD` \| `CPHD` \| `STAC` \| `OGC_EO` \| `CEOS_ARD` |
| `GeolocationMetric` | `UNDEFINED` \| `CE90` \| `CE95` \| `LE90` \| `RMSE` \| `SIGMA_1` \| `SIGMA_3` |
| `EphemerisClass` | `PREDICTED` \| `RESTITUTED` \| `PRECISE` |
| `QualityScope` | `ALL` \| `RADIOMETRIC` \| `GEOMETRIC` \| `INTERPRETABILITY` |
| `QualityBasis` | `THEORETICAL` \| `MEASURED` \| `GUARANTEED` \| `NOT_STATED` |
| `QualityAggregation` | `WORST_CASE` \| `TYPICAL` \| `RANGE` \| `MINIMUM_ACROSS_FLEET` \| `NOT_STATED` |
| `GcpFileFormat` | `CSV` \| `SHAPEFILE` \| `GEOJSON` \| `VENDOR_TEMPLATE` |
| `GcpType` | `CORNER_REFLECTOR` \| `TRANSPONDER` \| `SURVEYED_FEATURE` |
| `AssetPresence` | `ALWAYS` \| `ON_REQUEST` |
| `FileFormat` | `COG` \| `GEOTIFF` \| `NITF` \| `HDF5` \| `NETCDF` \| `PNG` |
| `MetadataStandard` | `STAC` \| `OGC_EO` \| `VENDOR_PROPRIETARY` \| `NONE` |
| `DeliveryChannel` | `S3` \| `HTTPS` \| `SFTP` \| `API` \| `OGC_SERVICE` \| `PHYSICAL_MEDIA` |
| `OgcService` | `WMS` \| `WMTS` \| `WCS` \| `WFS` |
| `MultiSceneDelivery` | `SEPARATE` \| `MOSAIC` |
| `TemporalAggregation` | `SINGLE_DATE` \| `DAILY` \| `WEEKLY` \| `TEN_DAY` \| `MONTHLY` \| `SEASONAL` \| `ANNUAL` \| `CUSTOM` |
| `GridReferenceSystem` | `MGRS` \| `UTM` \| `GEOGRAPHIC` \| `EASE_GRID_2` \| `OTHER` |
| `GeophysicalVariable` | `BACKSCATTER` \| `COHERENCE` \| `SOIL_MOISTURE` \| `WIND_SPEED` \| `WAVE_HEIGHT` \| `RADIAL_VELOCITY` \| `OTHER` *(SAR vocabulary; derived optical variables deferred)* |
| `GapFillingMethod` | `NONE` \| `TEMPORAL_INTERPOLATION` \| `SPATIAL_INTERPOLATION` \| `NEAREST_VALID` \| `OTHER` |
| `CommitmentLevel` | `BEST_EFFORT` \| `TARGET` \| `GUARANTEED` |
| `TimeUnit` | `MILLISECOND` \| `SECOND` \| `MINUTE` \| `HOUR` \| `DAY` \| `WEEK` \| `MONTH` \| `YEAR` |
| `ResolutionClass` | `F` \| `H` \| `M` |
| `CopernicusCMClass` | `VHR1` \| `VHR2` |
| `LicenceModel` | `OPEN_DATA` \| `SINGLE_USER` \| `MULTI_USER` \| `ENTERPRISE` \| `RESELL_PERMITTED` |
| `EulaTemplate` | `STANDARD` \| `GOVERNMENT` \| `MULTI` \| `CUSTOM` |
| `PermittedPurpose` | `COMMERCIAL` \| `NON_COMMERCIAL` \| `RESEARCH` \| `HUMANITARIAN` |
| `EligibleBuyerClass` | `ANY` \| `GOVERNMENT_ONLY` \| `ACCREDITED_ONLY` |
| `ExportControl` | `NONE` \| `ITAR` \| `EAR` \| `EU_DUAL_USE` |
| `SecurityClassification` | `UNCLASSIFIED` \| `CONTROLLED` \| `CLASSIFIED` |
| `BandCommonName` | `PAN` \| `COASTAL` \| `BLUE` \| `GREEN` \| `GREEN05` \| `YELLOW` \| `RED` \| `REDEDGE` \| `REDEDGE071` \| `REDEDGE075` \| `REDEDGE078` \| `NIR` \| `NIR08` \| `NIR09` \| `CIRRUS` \| `SWIR16` \| `SWIR22` \| `LWIR` \| `LWIR11` \| `LWIR12` |
| `PixelSamplingInterpretation` | `AREA` \| `POINT` |
| `ResamplingMethod` | `NEAREST` \| `BILINEAR` \| `CUBIC` \| `OTHER` |
| `RadiometricQuantity` | `DN` \| `TOA_RADIANCE` \| `TOA_REFLECTANCE` \| `SURFACE_REFLECTANCE` \| `BRIGHTNESS_TEMPERATURE` \| `SURFACE_TEMPERATURE` \| `VISUAL` |
| `BrdfCorrection` | `NONE` \| `APPLIED` \| `UNSPECIFIED` |
| `ResolutionEnhancement` | `NONE` \| `UPSAMPLED` \| `SUPER_RESOLUTION` |
| `NiirsScale` | `VISIBLE` \| `IR` \| `MS` \| `RADAR` |
| `CompositingMethod` | `MEDIAN` \| `MEAN` \| `OTHER` |
| `RadiometricBalancing` | `NONE` \| `HISTOGRAM_MATCHING` \| `RELATIVE_NORMALISATION` |

Table: Remaining enumerations. {#tbl:spec-remaining-enumerations}

## Mapping tables

### `productType` → dependent fields {#spec-producttype-dependent-fields}

For SAR, the seller sets `dataType` and `processingLevel` **according to the
SAR ProductType table**.
The “phase preserved” column is informational - it is **not a model field**,
because it would follow entirely from `dataType`. The model does not compute
`dataType` or `processingLevel` either; the validation layer checks that what
the seller set is consistent with the table.

The tables are in [ProductType](#spec-producttype). For optical products, the
seller sets `processingLevel` according to the optical table and declares the
corresponding analytic radiometry and a permitted geometry/terrain pair below.
`dataType` remains SAR-only.

**SAR geometry and terrain by product type**. `productType` determines
`geometryProjection` completely; it determines `terrainHandling` only within a
set, because vendors use one label for different handling — ICEYE `GRD` is
`ELLIPSOID_FLAT`, Sentinel-1 `GRD` is `ELLIPSOID_AZIMUTH_VARYING`.

| `productType` | `geometryProjection` | permitted `terrainHandling` |
|---|---|---|
| `SSC`, `SLC`, `CPHD` | `SLANT_RANGE` | `NONE` |
| `SGC`, `MGD`, `GRD` | `GROUND_RANGE_SENSOR` | `ELLIPSOID_FLAT` \| `ELLIPSOID_SCENE_HEIGHT` \| `ELLIPSOID_AZIMUTH_VARYING` |
| `GEC` | `MAP_PROJECTED` | `ELLIPSOID_FLAT` \| `ELLIPSOID_SCENE_HEIGHT` \| `ELLIPSOID_AZIMUTH_VARYING` |
| `GTC` | `MAP_PROJECTED` | `DEM_GEOMETRIC` |
| `RTC` | `MAP_PROJECTED` | `DEM_RADIOMETRIC` |
| `RAW`, `OCN`, `COMPOSITE` | not fixed by product type | not fixed by product type |

Table: Permitted geometry and terrain handling by productType. {#tbl:spec-producttype-geometry}

`GEC` and `GTC` share a geometry and differ in terrain handling; `SGC` and
`GEC` share an ellipsoid and differ in geometry.

**Source:** `FV` ESA, ICEYE, Capella, ASF product definitions.

**Optical geometry and terrain by product type.** The product type restricts
the permitted pairs below; it does not encode every terrain-handling detail.
The provider declares both attributes, and validation checks the pair rather
than treating the two columns as independent choices.

| `productType` | `geometryProjection` | permitted `terrainHandling` |
|---|---|---|
| `DN`, `TOAR`, `SR` | `SENSOR_GEOMETRY` | `NONE` |
| `DN`, `TOAR`, `SR` | `MAP_PROJECTED` | `ELLIPSOID_SCENE_HEIGHT` |
| `DN_ORTHO`, `TOAR_ORTHO`, `SR_ORTHO`, `VISUAL_ORTHO` | `MAP_PROJECTED` | `DEM_GEOMETRIC` \| `DEM_RADIOMETRIC` |

Table: Permitted optical geometry and terrain handling by ProductType. {#tbl:spec-optical-producttype-geometry}

`SENSOR_GEOMETRY` preserves the sensor image geometry. Projection onto one
reference height makes a product map-projected but does not correct terrain
relief, so it remains non-ortho. `DEM_GEOMETRIC` corrects terrain displacement;
`DEM_RADIOMETRIC` additionally corrects topographic illumination. Their
difference is declared in `terrainHandling`, not in another product code.

`MAP_PROJECTED` requires both `mapProjectionFamily` and `epsgCode`.
For either `DEM_*` value, supply `elevationModel`. A non-ortho product can also use an elevation
model for atmospheric correction without changing its geometric treatment.

**Source:** `NV` permitted optical pairs are constructed constraints of this
model, as are the normalized optical processing-level assignments. The
per-value evidence for product categories is recorded separately in
[ProductType](#spec-producttype).

**Attributes inapplicable by processing level** (SAR):

| Level | Inapplicable | Why |
|---|---|---|
| `L0` | `terrainHandling`, `elevationModel`, `mapProjectionFamily`, `epsgCode`, `looks*`, `enl`, `weightingFunction*`, `Resolution` | the image does not exist yet |
| `L1A` | — | full set |
| `L1B` | — | full set |
| `L1C` | — | full set |
| `L2` | `looks*`, `enl`, `weightingFunction*`, `backscatterConvention` | a geophysical variable, not a backscatter image |
| `L3` | `looks*`, `enl`, `weightingFunction*`, `illuminationTime`, single acquisition date | a composite of many acquisitions; requires `CompositeProfile` |

Table: Attributes inapplicable by processing level. {#tbl:spec-inapplicable-by-level}

For the current optical product types, attribute applicability is governed by
radiometric quantity, geometry and applied processing, rather than processing
level. See the [OpticalProcessingProfile dependencies](#tbl:spec-opticalprocessingprofile-dependencies)
and [optical geometry mapping](#tbl:spec-optical-producttype-geometry).
Optical `L2` surface-reflectance products retain image attributes such as
bands, resolution, pixel spacing and image quality. A non-orthorectified
product may still use an elevation model for atmospheric correction.

**Source:** `NV` optical applicability rules are constraints of this model.

### Optical CEOS ARD families {#spec-optical-ard-families}

| Code | Family |
|---|---|
| `SR` | Surface Reflectance |
| `ST` | Surface Temperature |
| `AR` | Aquatic Reflectance |
| `NLSR` | Nighttime Lights Surface Radiance |
| `SBT` | Surface Brightness Temperature |

Table: Optical ArdFamily values. {#tbl:spec-optical-ard-families}

**Source:** `FV` CEOS-ARD PFS SR v5.0.2, ST v5.0.1, AR v2.0.1, NLSR v1.0.1 and
SBT v1.0.0.

An ARD family declares conformance to the applicable CEOS specification;
it is not inferred from `productType` or `radiometricQuantity`. In particular,
`SR` and `SR_ORTHO` do not automatically imply `ardFamily = SR`.
Use `NONE` when no conformance is claimed. The vocabulary includes families
beyond the current optical product types.

### CEOS ARD → required roles {#spec-ceos-ard-roles}

For SAR families, this table determines which `assetLayer` roles must carry `presence = ALWAYS`
for the declared `ardFamily` and `ardConformanceLevel`.
**It comes from the CEOS specification, not from the vendor.**

| `ardFamily` | At `THRESHOLD` | Additionally at `GOAL` |
|---|---|---|
| `NRB` | `gamma0`, `local-incidence-angle`, `mask` | `scattering-area`, `gamma-to-sigma-ratio`, `ellipsoid-incidence-angle` |
| `POL` | `covmat` or `prd`, `local-incidence-angle`, `mask` | `ellipsoid-incidence-angle` |
| `ORB` | `sigma0`, `mask` | `local-incidence-angle` |
| `GSLC` | `magnitude`, `local-incidence-angle` | `ellipsoid-incidence-angle` |
| `INSAR` | *specification in preparation* | — |
| `CB` | *specification in preparation* | — |

Table: Asset roles required by CEOS ARD. {#tbl:spec-ceos-ard-roles}

**Source:** `PV` CEOS-ARD SAR PFS v1.3.1 for `NRB`; the remaining families
**require verification at source before implementation**.

### Subtype selectors → applicability

| Selector | Value | Class that appears |
|-----------|--------------|---------------|
| `accessMode` | `ARCHIVE` | `ArchiveAccess` |
| `accessMode` | `TASKING` | `TaskingAccess` + `TaskingTier [1..*]` + `AcquisitionPattern [1..*]` |
| `patternType` | `SINGLE` | `SingleAcquisition` |
| `patternType` | `RECURRING` | `RecurringAcquisition` |
| `patternType` | `CONTINUOUS` | `ContinuousAcquisition` |
| `collectionStrategy` | `SPOTLIGHT`, `SLIDING_SPOTLIGHT`, `FRAME` | `SceneCoverage` |
| `collectionStrategy` | `STRIPMAP`, `PARALLEL_STRIPMAP`, `SCANSAR`, `TOPSAR`, `PUSHBROOM`, `CONICAL_SCAN`, `WHISKBROOM` | `SwathCoverage` |
| `sensorType` | `SAR` | `SarSensorProfile`, `SarAcquisitionProfile`, `SarProcessingProfile`, `SarRadiometricQuality`, `SarGeometricQuality`, `SarInterpretabilityQuality`, `SarMemberConstraint` |
| `sensorType` | `OPTICAL` | `OpticalSensorProfile`, `OpticalAcquisitionProfile`, `OpticalProcessingProfile`, `OpticalRadiometricQuality`, `OpticalMemberConstraint`; `GeometricQuality` and `InterpretabilityQuality` themselves |
| `patternType` | `STEREO` | `StereoAcquisition` |
| — | output combines several captures | `CompositeProfile` |

Table: Applicability by subtype selector. {#tbl:spec-selector-applicability}

### Sensor-specific attributes in shared classes {#spec-sensor-specific-attributes}

Attributes of classes shared by SAR and optical that are not used, or not
mandatory, for both sensor types. Attributes not listed apply to both alike.

| Class | Attribute | SAR | Optical |
|-----------|--------------|-----------|----|
| root | `dataType` | mandatory | — |
| root | `geophysicalVariable` | exactly when `dataType = GEOPHYSICAL` | — |
| `RevisitProfile` | `orbitTubeDiameter` | optional; mandatory when `interferometricUse = true` | — |
| `SwathCoverage` | `subSwathCount` | mandatory | — |
| `Resolution` | `band` | — | mandatory |
| `Resolution` | `plane` | mandatory | — |
| `Resolution` | `referenceAngle` | mandatory when `plane = GROUND` | mandatory |
| `Resolution` | `averagedOverOrbits` | mandatory | optional |
| `ProcessingProfile` | `resamplingMethod` | optional | mandatory |
| `QualityProfile` | `qualityValidIncidence` | mandatory | — |
| `QualityProfile` | `qualityValidOffNadir` | — | mandatory |
| `GeometricQuality` | `channelCoRegistrationAccuracy` | only when `polarizationMode ≠ SINGLE` | optional |
| `GeolocationAccuracy` | `ephemerisClass` | mandatory | optional |
| `CompositeProfile` | `minSourceAcquisitions` | mandatory | — |
| `CompositeProfile` | `normalizedIncidenceAngle` | optional; only when `geophysicalVariable = BACKSCATTER` | — |
| `CompositeProfile` | `compositingMethod` | optional | mandatory |
| `CompositeProfile` | `radiometricBalancing` | optional | mandatory |

Table: Sensor-specific attributes in shared classes. {#tbl:spec-sensor-specific-attributes}

**Source:** the dependency tables of the classes listed.
