@include [common meta information like version docdate etc..](../common/common_metadata.md)

=begin metadata
title: "PSI Interface Control Document - Annex-III"
subtitle: "PSI-ICD-Annex-III"
reference: "PSI-ICD-Annex-III"
---
dcr_overrides:
 - dcr:
   from: '2026-08-01'
   to: '2026-12-11'
   version: 'MS13 [2.1.0]'
   author: 'Dominik Ogrodnik'
   message: 'Initial version (activity A102010 EO Domain Modeling & Matchmaking Criteria): EO attribute and taxonomy baseline, EO matchmaking axes and scoring guidance, SAR model notes and UML model, based on draft v0.11 of 2026-11-12. Delivered for stakeholder review.'
=end

# Document Meta Information

## Document Signature Table

|           | Name              | Function                       | Company         |
| --------- | ----------------- | ------------------------------ | --------------- |
| Author    | Dominik Ogrodnik  | Project Team                   | Amartus         |
| Author    | Christian Grubert | Project Team                   | CGI             |
| Author    | Hendrik Oppenberg | Technical Officer              | CGI             |
| Approval  | Victoria McCarthy | Project Manager                | SES             |
| Approval  | Wolfgang Robben   | Project Manager                | CGI             |
| Checked   | Pepijn Witte      | Quality Assurance Manager      | CGI             |

Table: Signature Table. {#tbl:signature_table}

@include [Document Change Record](../common/document-change-record.md)

## Documents

### Reference Documents

| Acronym | Reference | Title                                    | Version                  |
|---------|-----------|------------------------------------------|--------------------------|
| PSI-DL  | PSI-DL    | PSI CGI Document List                    | current MS (doc version) |
| PSI-ICD | PSI-ICD   | PSI Interface Control Document           | see before               |
| PSI-TAD | PSI-TAD   | PSI Terms, Abbreviations and Definitions | see before               |
| PSI-TOD | PSI-TOD   | PSI Tasks and Operations Dictionary      | see before               |

Table: Reference Documents. {#tbl:reference-documents}

# Introduction

@include [common introduction](../common/intro_description.md)

## Scope of Document

This document defines how SAR and optical EO products are described in a PSI product
catalogue. It is the input to build PSI product data sheet templates and to define candidate
matchmaking axes. It has four parts:

1. **EO Attribute and Taxonomy Baseline:** which product types are represented and how the set
   is extended, and what the core metadata fields mean.
2. **EO Matchmaking Axes and Scoring Guidance:** how a buyer's needs are compared with
   offerings.
3. **SAR Data Model:** the structure of the model and why it came out that way.
4. **SAR Technical Specification:** every class and attribute with its type, domain, rules and
   source. Where the other parts disagree with it, the specification applies.

The following sections heavily refer to terms, abbreviations and definitions defined in the [PSI-TAD].

@include [generated document warning](../common/generated_document.md)

@include [development_state](../common/development_state.md)

@include [Release Notes](../common/release_notes.md)


## Abbreviations

| | | |
|---|---|---|
| **AOI** | Area of Interest | the area a buyer asks to have imaged |
| **ALE** | Absolute Location Error | a geolocation accuracy figure |
| **ARD** | Analysis Ready Data | CEOS family of pre-processed product definitions |
| **CEOS** | Committee on Earth Observation Satellites | publisher of ARD and of the OpenSearch Best Practice |
| **CE90 / LE90** | Circular / Linear Error at 90 % | geolocation statistics; see also RMSE |
| **ENL** | Equivalent Number of Looks | [Resolution](#sec:tax-resolution) |
| **EO** | Earth Observation | |
| **ESA** | European Space Agency | operator of Sentinel-1 |
| **GCP** | Ground Control Point | a surveyed point the buyer supplies to improve geolocation |
| **GeoJSON** | — | the geometry format geometries are bound to |
| **IEEE** | Institute of Electrical and Electronics Engineers | source of the radar band letters |
| **ISLR / PSLR** | Integrated / Peak Sidelobe Ratio | image quality figures: how much energy a bright target spills into its neighbours |
| **MEF** | MEF Forum | source of the LSO Sonata schema convention this baseline follows |
| **NASA EOSDIS** | NASA Earth Observing System Data and Information System | source of the processing-level scale |
| **NESZ** | Noise Equivalent Sigma Zero | the backscatter level at which signal equals instrument noise — the floor of what can be measured |
| **NGA** | National Geospatial-Intelligence Agency (United States) | publisher of the SICD / SIDD / CPHD formats |
| **OAS** | OpenAPI Specification | the machine-readable form of a TM Forum API |
| **OGC** | Open Geospatial Consortium | publisher of the EO metadata and service standards cited here |
| **PRF** | Pulse Repetition Frequency | an instrument parameter, deliberately out of scope ([What is deliberately excluded](#sec:tax-excluded)) |
| **PSI** | the consortium and standard this baseline feeds | its interface definitions are numbered PSID\*\*\* |
| **RMSE** | Root Mean Square Error | |
| **SAR** | Synthetic Aperture Radar | |
| **SICD / SIDD / CPHD** | Sensor Independent Complex Data / Derived Data / Compensated Phase History Data | NGA formats, present here as conformance values |
| **STAC** | SpatioTemporal Asset Catalog | catalogue specification, an OGC Community Standard since October 2025 |
| **TMF** | TM Forum | TMF620, TMF622 and so on are its Open API specifications |
| **URN** | Uniform Resource Name | the identifier form used for `$id` in the schema |
| **VHR** | Very High Resolution | a Copernicus Contributing Mission class, [Cross-vendor resolution class](#sec:tax-cross-vendor-resolution-class) |

Table: Abbreviations. {#tbl:tax-abbreviations}

Product type codes (`GRD`, `SLC`, `SSC` and the rest) are expanded in [Product types](#tax-product-types); processing
levels in [Processing levels](#tax-processing-levels).


## Units

| Quantity | Unit | Attributes |
|---|---|---|
| Length, ground | metre | resolution, pixel spacing, geolocation accuracy, grid spacing, orbit tube diameter, perpendicular baseline |
| Length, large | kilometre | swath width, strip length, scene dimensions |
| Wavelength | **nanometre** | centre wavelength, FWHM, spectral sampling interval. Values published in micrometres are converted |
| Area | square kilometre | target area, nominal footprint |
| Angle | degree | incidence, off-nadir, squint, reference and normalised angles, viewing and sun azimuth, sun elevation, convergence and sun-direction separation, latitude |
| Frequency | **gigahertz** | centre frequency, bandwidth |
| Frequency, narrow | hertz | look bandwidth, Doppler centroid difference |
| Power ratio | decibel | NESZ, SAR radiometric accuracy and resolution, ambiguity ratios, PSLR, ISLR |
| Spectral radiance | W m^-2 sr^-1 µm^-1 | SNR reference radiance |
| Temperature | kelvin | NEdT and its reference temperature |
| Data volume | gigabyte | delivery volume |
| Duration | amount + unit | **every length of time**, as `{amount, unit}` with unit from `MILLISECOND` to `YEAR` |
| Proportion | percent | achievement rate, collection success rate, cloud cover, optical radiometric accuracy |
| Count | integer | looks, sub-swaths, bands, quantisation bits, repetitions, viewpoints, control points, pass limit |
| Pixel offset | pixel | channel and band co-registration accuracy |

Table: Units. {#tbl:tax-units}

> [!IMPORTANT]
> **`Duration` and `TimePeriod` are different things and are never interchanged.**
> `Duration` is a *length* of time with no position on the calendar — a lead time, a latency,
> a repeat cycle. `TimePeriod` is an *absolute* interval with a start and an end, and the only
> attribute carrying one is `timeOfInterest`. Both ends of a `TimePeriod` are optional, so an
> open-ended interval needs no separate encoding.
>
> **Durations are never enumerated as named tiers.** `{amount, unit}` lets an offering narrow
> by range, which an enumeration of "8 hours / 24 hours / 72 hours" does not. `amount` is an
> integer, which is why the unit list reaches down to `MILLISECOND`: the shortest real value
> in this domain, radar dwell, is sub-second.
>
> STAC requires **GHz** for `center_frequency` and `bandwidth`, so 600 MHz is written `0.6`.


# EO Attribute and Taxonomy Baseline

@include [EO-Attribute-Taxonomy-Baseline](annex-iii/EO-Attribute-Taxonomy-Baseline.md)

# EO Matchmaking Axes and Scoring Guidance

@include [EO-Matchmaking-Axes](annex-iii/EO-Matchmaking-Axes.md)

{#page:beginlandscape}

# SAR Data Model

@include [EO product specification UML model: overview](annex-iii/uml/EO-model-UML.puml){#fig:eo-model width=130%}

@include [EO product specification UML model: access and acquisition patterns](annex-iii/uml/EO-model-UML_access.puml){#fig:eo-model-access width=90%}

@include [EO product specification UML model: processing](annex-iii/uml/EO-model-UML_processing.puml){#fig:eo-model-processing width=90%}

@include [EO product specification UML model: quality](annex-iii/uml/EO-model-UML_quality.puml){#fig:eo-model-quality width=130%}

{#page:endlandscape}

@include [SAR-data-model](annex-iii/SAR-data-model.md)

# SAR Technical Specification

@include [SAR-technical-specification](annex-iii/SAR-technical-specification.md)
