=begin

# EO Attribute & Taxonomy Baseline

**Version:** 0.2 · **Date:** 2026-11-25
**Activity:** A102010 — EO Domain Modeling & Matchmaking Criteria
**Status:** delivered for review

---

=end

## Scope and extensibility

### What is covered

Earth observation imaging products of two sensor families, described **from the buyer's point
of view** — that is, the namespace of characteristics a buyer needs in order to decide what to
purchase and how to configure it:

* **Synthetic Aperture Radar** products at processing levels **L0 through L3**;
* **optical** products — panchromatic, multispectral, hyperspectral and thermal — from
  uncalibrated digital numbers to surface reflectance, orthorectified or not, single scenes as
  well as mosaics and temporal composites.

### What is deliberately excluded

| Excluded | Reason |
|---|---|
| Mission, satellite and instrument physics | Antenna dimensions, PRF, transmit power, detector layout and orbital elements describe the vendor's asset, not the purchased product |
todo is that correct? Those are in part included, right?
| Product instance layer | Footprint, acquisition timestamps, orbit number, observed cloud cover, actual sun and viewing angles and processing status belong to the delivered scene, not to its specification |
| Pricing and billing | Unit of measure, price, billing recurrence and cancellation terms belong to the offering |
| Derived optical variables | Vegetation indices, land cover and similar products derived from optical imagery. `geophysicalVariable` carries the SAR vocabulary only; the optical counterpart is deferred |

Table: Attributes deliberately excluded from the baseline. {#tbl:tax-excluded}

### How SAR and optical share one model {#tax-sensor-split}

The attribute `sensorType` — `SAR` or `OPTICAL` — is the **subtype selector** for everything
that differs between the two. Where a group holds both shared and sensor-specific attributes,
it is an abstract class with a `Sar*` and an `Optical*` subtype, in the same pattern already
used for `AccessProfile`, `AcquisitionPattern` and `CoverageGeometry`. Where only SAR has
specific attributes, the group has a `Sar*` subtype only, and optical products use the base
class itself.

| Shared | Split into `Sar*` and `Optical*` | `Sar*` subtype only |
|---|---|---|
| `AccessProfile` and its subtypes · `TaskingTier` · `AcquisitionPattern` · `RevisitProfile` · `TargetProfile` · `CoverageGeometry` · `Resolution` · `QualityProfile` · `DeliveryProfile` · `CompositeProfile` · `LicensingProfile` | `SensorProfile` (wholly disjoint) · `AcquisitionProfile` · `ProcessingProfile` · `RadiometricQuality` · `MemberConstraint` | `GeometricQuality` (side lobes, buyer-supplied control points) · `InterpretabilityQuality` (information density) |

Table: How the attribute groups divide between SAR and optical. {#tbl:tax-sensor-split}

Three of the shared groups carry attributes that hold for one sensor type only, written as
"mandatory when `sensorType = …`" rather than as a further subtype: `Resolution` (the band for
optical; the plane and orbit averaging for SAR), `RevisitProfile` (`orbitTubeDiameter`, SAR
only) and `CompositeProfile` (`minSourceAcquisitions` and `normalizedIncidenceAngle` for SAR,
`compositingMethod` and `radiometricBalancing` for optical). Optical also brings constructs SAR
has no counterpart for: the `SpectralBand` list, the `STEREO` acquisition pattern, and the
`SnrFigure` and `NedtFigure` quality figures.

## Product type taxonomy

### Product types {#tax-product-types}

The primary classifier, with one code list per sensor type. For SAR it encodes three things at
once: whether phase is preserved, which geometry the pixels sit in, and whether terrain relief
was accounted for.

| Code | Expansion | Data class | Phase preserved | Level |
|---|---|---|---|---|
| `RAW` | Raw / unfocused | `RAW` | — | L0 |
| `SSC` | Single-look Slant-range Complex | `COMPLEX` | yes | L1A |
| `SGC` | Single-look Ground projected Complex | `COMPLEX` | yes | L1A |
| `SLC` | Single Look Complex | `COMPLEX` | yes | L1A |
| `CPHD` | Compensated Phase History Data | `PHASE_HISTORY` | yes | L1A |
| `MGD` | Multilooked Ground-range Detected | `AMPLITUDE` | no | L1B |
| `GRD` | Ground Range Detected | `AMPLITUDE` | no | L1B |
| `GEC` | Geocoded Ellipsoid Corrected | `AMPLITUDE` | no | L1C |
| `GTC` | Geocoded Terrain Corrected | `AMPLITUDE` | no | L1C |
| `RTC` | Radiometrically Terrain Corrected | `AMPLITUDE` | no | L1C |
| `OCN` | Ocean — geophysical variables | `GEOPHYSICAL` | no | L2 |
| `COMPOSITE` | Gridded temporal composite | `GEOPHYSICAL` | no | L3 |

Table: SAR product types. {#tbl:tax-product-types}

**Phase is preserved exactly when the data class is `COMPLEX` or `PHASE_HISTORY`.** This is a
physical fact, not a model field — amplitude detection irreversibly discards phase. Without
phase there is no interferometry and no polarimetry.

For optical products the code encodes two things: **what the pixel values represent** and
**whether the image was orthorectified**. `SR` means surface reflectance; the `_ORTHO` suffix
marks orthorectified output.

| Code | What the values represent (`radiometricQuantity`) | Orthorectified | Level |
|---|---|---|---|
| `DN` | digital numbers, no declared physical calibration | no | L1A |
| `TOAR` | top-of-atmosphere radiance | no | L1B |
| `SR` | surface reflectance | no | L2 |
| `DN_ORTHO` | digital numbers | yes | L1C |
| `TOAR_ORTHO` | top-of-atmosphere radiance | yes | L1C |
| `SR_ORTHO` | surface reflectance | yes | L2 |
| `VISUAL_ORTHO` | display colour and brightness — no physical quantity | yes | L1C |

Table: Optical product types. {#tbl:tax-optical-product-types}

**Panchromatic is not a product type.** It is described by the delivered bands — a
panchromatic `SpectralBand` and `spectralCategory = PAN` — and pansharpening is a processing
step (`pansharpeningApplied`), not a code. **Non-orthorectified does not mean sensor geometry**:
a non-ortho product may be projected to one reference height ("ortho ready"); the seller
declares which pair of `geometryProjection` and `terrainHandling` applies, and the product type
only restricts the permitted pairs.

`VISUAL_ORTHO` is an RGB product for viewing. Its values may follow nonlinear colour curves, so
they are **not** a physical quantity, and band `scale` and `offset` must not be read as a
calibration for them.

### Processing levels {#tax-processing-levels}

How far the vendor has taken the data before handing it over. Each step is work the buyer
no longer has to do — and, from L1A onwards, information the buyer can no longer recover.

| Level | What arrives | What can be done with it | Who buys it |
|---|---|---|---|
| `L0` | The radar echoes as downlinked. Not an image — there is nothing to look at | Nothing, until you focus it yourself with a SAR processor | Research groups and integrators running their own processing chain |
| `L1A` | A focused image in the radar's own geometry, one look, **phase preserved** | Interferometry, polarimetry, coherent change detection — everything that needs phase | Anyone measuring ground movement, subsidence or structural change |
| `L1B` | Focused, detected and multi-looked, still in the sensor's ground-range geometry | Amplitude analysis and visual interpretation. **No phase, so no interferometry** | Buyers who will geocode themselves, or who only need backscatter |
| `L1C` | The same image resampled onto a map projection | Opens directly in a GIS and overlays with other layers | Most commercial buyers |
| `L2` | Not an image but a physical quantity derived from backscatter — wind field, wave spectrum, oil extent | Read the numbers. No radar knowledge needed | Maritime, meteorological and environmental users |
| `L3` | Many acquisitions combined onto one fixed grid over a stated period | Area time series, with no per-scene handling at all | Monitoring programmes, land-cover and change services |

Table: SAR processing levels. {#tbl:tax-processing-levels}

**The ladder runs one way.** Detection (L1A → L1B) discards phase irreversibly; geocoding
(L1B → L1C) resamples onto a new grid and the original one is gone. So a higher level buys
convenience and a lower level buys capability — and the lower level is always the larger
file. A buyer who may ever need interferometry must order L1A, whatever they do with it today.

**Why L1 is split three ways here.** ESA publishes a single L1; this baseline splits it,
because the three carry **disjoint attribute sets**, and a single level would leave most of
the namespace meaningless at any given moment. An L1A product has no map projection and no
resampling method; an L1C product has no meaningful look count and no slant-plane
resolution. Keeping them apart is what lets a validator say that a declared combination is
impossible rather than merely unusual.

todo should we make dn L0? It does not get less processed than that, does it?
**Optical products use the same codes under a local convention.** Vendors' own level labels
differ from each other and from this table, so the level here is a normalisation, fixed by the
product type rather than declared freely:

| Level | Optical meaning in this model |
|---|---|
| `L1A` | non-orthorectified digital numbers (`DN`) |
| `L1B` | non-orthorectified top-of-atmosphere radiance (`TOAR`) |
| `L1C` | orthorectified digital numbers, radiance or visual imagery (`DN_ORTHO`, `TOAR_ORTHO`, `VISUAL_ORTHO`) |
| `L2` | surface reflectance (`SR`, `SR_ORTHO`); orthorectification is a separate property |

Table: Optical processing levels. {#tbl:tax-optical-processing-levels}

The current optical product types use neither `L0` nor `L3`. **Combining captures does not by
itself make an optical product `L3`**: a mosaic or temporal composite keeps its product type,
and the combination is described by `CompositeProfile`. For optical products, which attributes
apply is decided by the radiometric quantity, the geometry and the processing applied, not by
the level.

### Collection strategies

How the image is collected. This is a **subtype selector**: some strategies produce a swath,
others a scene, and the notion of swath width does not exist in scene modes.

| Value | Sensor type | Coverage geometry |
|---|---|---|
| `STRIPMAP`, `PARALLEL_STRIPMAP`, `SCANSAR`, `TOPSAR` | SAR | `SwathCoverage` |
| `SPOTLIGHT`, `SLIDING_SPOTLIGHT` | SAR | `SceneCoverage` |
| `PUSHBROOM`, `CONICAL_SCAN`, `WHISKBROOM` | optical | `SwathCoverage` |
| `FRAME` | optical | `SceneCoverage` |

Table: Collection strategies and their coverage geometry. {#tbl:tax-collection-strategies}

todo this is a duplication that should be resolved.
The optical codes also form `imagingPrinciple` on the sensor. The two describe different
things — the instrument, and the coverage of one acquisition — but must hold the same value for
an optical product. Cutting a delivered scene out of a pushbroom strip does not make it `FRAME`.

### Resolution class

SAR only, and only for `productType = GRD`.

**How much resolution was traded away for smoothness.** After focusing, a detected product
can be multi-looked: neighbouring samples are averaged to suppress speckle, the grainy
interference pattern every radar image carries ([Resolution](#tax-resolution)). Averaging makes the image easier to
read and the measurements less noisy, and it costs spatial detail. The resolution class
records how far that was taken.

It matters because `productType` does not record it. Two products can both read
`productType = GRD`, come from the same satellite in the same acquisition mode, and differ by
a factor of four in pixel size. ESA's `IW_GRDH` and `IW_GRDM` are exactly that pair.

| Value | Expansion | Sentinel-1 example | Resolution | Pixel spacing |
|---|---|---|---|---|
| `F` | Full | Stripmap `SM_GRDF` | 9 × 9 m | 3.5 m |
| `H` | High | Interferometric Wide `IW_GRDH` | 20 × 22 m | 10 m |
| `M` | Medium | Interferometric Wide `IW_GRDM` | 88 × 87 m | 40 m |

Table: Resolution classes. {#tbl:tax-resolution-classes}

Two warnings about reading it:

* **The letter is not comparable across acquisition modes.** `IW_GRDH` is 20 m and
  `EW_GRDH` is 50 m — both are "high". The class ranks products within a mode, not between
  modes, and `F` exists only for Stripmap.
* **It is not derivable from pixel spacing.** Two vendors can quote the same 10 m grid having
  averaged different numbers of looks, which means different noise in the result. The class,
  `looksRange` / `looksAzimuthMin` / `looksAzimuthMax` and `enl` are three different statements and the baseline
  carries all three.

### Cross-vendor resolution class

`copernicusCMClass` — `VHR1` or `VHR2`. The only **cross-vendor** resolution vocabulary found
in this work: ICEYE reports the ESA Copernicus Contributing Mission class in its own
performance tables, which maps commercial acquisition modes directly onto Copernicus
categories.

> [!NOTE]
> **Source status: unverified.** ICEYE publishes the assignments; the normative threshold
> definitions were not located in ESA/Copernicus documentation. The field carries a label
> quoted from the vendor, not a verifiable claim.

## Core metadata set

The five fields named in the activity, with their semantics.

### Resolution {#tax-resolution}

**The smallest separation at which two targets can still be told apart.** Not the pixel size —
that is sampling, and the two differ by design.

A single number is not interpretable. The baseline carries resolution as a **list of qualified
entries, at least one per axis** — for optical products, at least one per band set and axis. Where
the SAR figure differs by beam, the product carries one entry per beam, each at that beam's
incidence angle — the angle identifies the beam, so no beam field is needed.

| Field | Type · unit | Domain | Meaning |
|--|-|--|---|
| `band` | String list | `SpectralBand.bandName` | **Optical only, and mandatory there.** Which bands the figure holds for — a panchromatic band and the multispectral bands of the same instrument typically differ by a factor of four |
| `axis` | enum | `RANGE` \| `AZIMUTH` (SAR) · `ALONG_TRACK` \| `ACROSS_TRACK` (optical) | SAR: range resolution follows from bandwidth, azimuth resolution from illumination time — two independent physical mechanisms. Optical: a vendor publishing a single figure states it once per axis |
| `valueMin` / `valueMax` | Decimal · m | 0.05 – 100 | Best and worst attainable on this axis |
| `plane` | enum | `SLANT` \| `GROUND` | **SAR only.** A slant value is always numerically better than the corresponding ground value by 1/sin(incidence angle) — **exactly a factor of two at 30°**. Optical figures are always in the ground plane |
| `referenceAngle` | `AngleRange` · ° | 0 – 60 | The angle, or angular range, at which the figure holds — the **incidence** angle for SAR, the **off-nadir** angle for optical; `min` = `max` (todo this is strange, we should find another way for this, does this even make sense for optical?) for a single angle. Where it is a range, `valueMin` and `valueMax` are the figures at its two ends. **Mandatory for a SAR `GROUND` figure**, which cannot be compared without it — ground range resolution varies as 1/sin θ across the swath, a factor approaching three between 20° and 45°. A `SLANT` figure does not depend on the angle. **Mandatory for every optical figure**, because ground sampling distance grows with the off-nadir angle |
| `averagedOverOrbits` | Boolean | — | **SAR only.** Whether the figure is an average over the minimum and the maximum orbit, as ESA states it for Sentinel-1, rather than a figure for one geometry. Where the figure holds and how it was averaged are two independent statements, hence two fields |

Table: Resolution fields. {#tbl:tax-resolution-fields}

**Optical resolution is the native ground sampling distance** — what the detector sees on the
ground, not the delivered pixel spacing and not an enhanced product. A 50 cm product upsampled
from 70 cm, or reconstructed by super-resolution, still declares 70 cm here; the enhancement is
stated in `resolutionEnhancement`. How sharp the image actually is appears in the
interpretability figures, not here.

**Companion fields**, in `ProcessingProfile`:

| Field | Type · unit | Domain | Meaning |
|--|-|-|---|
| `pixelSpacingRange` / `Azimuth` (SAR) · `pixelSpacingX` / `pixelSpacingY` (optical) | Decimal · m | 0.1 – 100 (SAR) · 0.1 – 1000 (optical) | Grid sampling interval. For SAR usually finer than the resolution — the image is oversampled so that later interpolation does not lose information. For optical it is the delivered grid, which may be coarser than the native figure (aggregated) or finer (upsampled or pansharpened) |
| `resolutionEnhancement` (optical) | enum | `NONE` \| `UPSAMPLED` \| `SUPER_RESOLUTION` | Whether the product is delivered finer than the native ground sampling distance, and by which means |
| `looksRange` | Integer | 1 – 30 | How many independent samples were averaged in range. Smoothness is bought with resolution |
| `looksAzimuthMin` / `Max` | Integer | 1 – 30 | The same in azimuth, as a range: equal where the number is fixed, apart where the seller selects it per image — Capella chooses azimuth looks adaptively and publishes ranges such as 9 to 10 |
| `enl` | Decimal | 1 – 500 | **Equivalent number of looks** — how much smoothing was actually achieved, as against how much was attempted. Explained below |

Table: Resolution companion fields in ProcessingProfile. {#tbl:tax-resolution-companion-fields}

The look counts and `enl` are SAR fields; optical imagery has no speckle and no looks.

**What `enl` is, and why it differs from the look counts.** A radar image is grainy even over
a perfectly uniform field. The grain is **speckle** — not sensor noise but interference
between the many scatterers inside one resolution cell, and it is the reason a single-look
SAR image is hard to read. Averaging several *independent* looks at the same ground reduces
it: with `N` independent looks the graininess falls by a factor of about √`N`.

`looksRange` × the azimuth looks is what the processor **attempted** — how many looks it cut and
averaged. `enl` is what it **achieved**, measured back off the image over an area that should
be uniform, and read as "this image is as smooth as a perfect average of `enl` independent
looks would be".

The two never match, because the looks are cut from **overlapping** parts of the signal
spectrum (the attribute `lookOverlap` says how much). Overlapping looks see partly the same
interference, so each one after the first contributes less than a whole look's worth of
smoothing. A product cut as 5 × 1 looks typically measures around 4. The gap is not an error
in either number: one is a processing setting, the other a property of the delivered image.

This is also why `enl` has to be declared: it cannot simply be computed from the look
counts.

### Spectral bands {#tax-spectral-bands}

todo Do we have to state somewhere which bands we want to be delivered?
**Optical.** The core of the optical sensor description is a list of bands, one `SpectralBand`
per band. The list describes the **delivered** spectral content: an instrument that can acquire
a panchromatic band does not deliver it in every product.

| Field | Type · unit | Domain | Meaning |
|---|---|---|---|
| `bandName` | String | open domain | The provider's name for the band (`B04`, `PAN` …). Referenced by `Resolution.band` and by the per-band quality figures |
| `commonName` | enum, optional | STAC `eo:common_name`: `pan`, `coastal`, `blue`, `green`, `red`, `rededge`, `nir`, `swir16`, `swir22`, `lwir` … (20 values) | A vendor-neutral name, which is what lets a buyer ask for "red and near infrared" without knowing any vendor's numbering. Omitted when none fits, as for most hyperspectral bands |
| `centreWavelength` | Decimal · nm | 380 – 14 000 | Centre of the band |
| `fwhm` | Decimal · nm | 1 – 2000 | Full width at half maximum — how wide the band is |
| `spectralResponseRef` | URI list, optional | — | The tabulated spectral response function. Centre and width suffice for filtering; the full curve is a reference, one per sensor generation where a constellation mixes them |
| `scale` / `offset` | Decimal, optional | — | value = stored value × `scale` + `offset`, giving the `radiometricQuantity`. Declared here when fixed for the product; values that vary per scene travel with the scene |

Table: Spectral band fields. {#tbl:tax-spectral-band-fields}

todo are swir and tir correct here? What about nir and vis?
Around the band list, `OpticalSensorProfile` carries `spectralCategory` (`PAN` \| `MS` \| `HS` \|
`SWIR` \| `TIR` — a filtering convenience, derivable from the bands), `imagingPrinciple`
(`PUSHBROOM` \| `FRAME` \| `CONICAL_SCAN` \| `WHISKBROOM`), `quantisationBits` (at the sensor,
not the delivered `bitsPerSample`) and `nightImaging`. A **hyperspectral** instrument with
hundreds of bands may state `bandCount` and `spectralSamplingInterval` instead of listing every
band — a local fallback that does not by itself meet the CEOS per-band requirements.

What the pixel values of the bands represent is a processing statement, not a sensor one:
`radiometricQuantity` in `OpticalProcessingProfile` — `DN`, `TOA_RADIANCE`, `TOA_REFLECTANCE`,
`SURFACE_REFLECTANCE`, `BRIGHTNESS_TEMPERATURE`, `SURFACE_TEMPERATURE` or `VISUAL`. It is the
optical counterpart of the SAR `backscatterConvention`.

**SAR — the radar equivalent.** SAR is an active, single-frequency instrument. It has no
spectral bands in the optical sense; the corresponding characteristic is the transmitted
frequency and its bandwidth.

| Field | Type · unit | Domain | Meaning |
|---|---|---|---|
| `frequencyBand` | enum | `X` \| `C` \| `S` \| `L` \| `P` | Sets penetration depth: X reaches the surface, L penetrates tree canopy |
| `centerFrequency` | Decimal · GHz | 0.4 – 12.0 | Centre frequency of the transmitted signal |
| `bandwidth` | Decimal · GHz | 0.01 – 1.5 | **Determines range resolution** — resolution equals c divided by twice the bandwidth |
| `polarization` | enum list `[1..4]` | `HH` \| `VV` \| `HV` \| `VH` | Transmit and receive polarisation pairs. In a specification or an offering the list is the **domain** the product supports; in an order it is the **set of channels acquired together** on every image, not a choice among alternatives, and it is fixed for a whole series |
| `polarizationMode` | enum | `SINGLE` \| `DUAL` \| `TWIN` \| `QUAD` | `DUAL` records two channels simultaneously, `TWIN` alternately, pulse by pulse |

Table: Radar frequency and bandwidth fields. {#tbl:tax-frequency-fields}

> [!NOTE]
> **Permitted polarisation combinations are constrained.** The OGC schema `omeo/1.0/sar.xsd`
> enumerates singles (`HH`, `VV`, `HV`, `VH`) and specific pairs (`HH,HV` · `HH,VH` · `HH,VV` ·
> `HV,VH` · `VH,HV` · `VH,VV` · `VV,HV` · `VV,VH`). **There are no triples** — full polarimetry
> is expressed through `polarizationMode = QUAD`. Order within a pair is significant.

### Geolocation accuracy

**How closely a pixel corresponds to its true position on the ground.** A bare number is
meaningless; the baseline carries four fields together, and a fifth statement for the whole
geometric group.

| Field | Type · unit | Domain | Meaning |
|---|---|---|---|
| `value` | Decimal · m | 0.01 – 30 | The figure |
| `metric` | enum | `UNDEFINED` \| `CE90` \| `CE95` \| `LE90` \| `RMSE` \| `SIGMA_1` \| `SIGMA_3` | Which statistic. `UNDEFINED` means the vendor published a number without stating the statistic — distinct from publishing nothing |
| `terrainCorrected` | Boolean | — | Whether stated after terrain correction |
| `ephemerisClass` | enum | `PREDICTED` \| `RESTITUTED` \| `PRECISE` | **For which orbital ephemeris the figure holds.** SAR only, and mandatory there. Optical geolocation is dominated by attitude knowledge rather than by the orbit, and the value states the result |

Table: Geolocation accuracy fields. {#tbl:tax-geolocation-fields}

For optical products `CE90` is the customary statistic ("5 m CE90"). Rational polynomial
coefficients, which let the buyer reproject the image themselves, are a **delivered layer**
(asset role `rpc`), not a qualifier of the figure.

> [!NOTE]
> **Where the figure came from** — a design budget, a measurement or a guarantee — is not a field
> of the figure. It is stated once for the geometric group as a whole, in the `GEOMETRIC` entry
> of `qualityQualifier` ([Where the quality figures come from — one declaration per group](#tax-where-the-quality-figures-come-from-one-declaration-per-group)), and so covers PSLR, ISLR and co-registration as well. That basis
> and `ephemerisClass` are independent axes: a **measured** value for a **predicted** orbit is
> the commonest case in performance reports.

Buyer-supplied ground control points can improve this — **for SAR products**; for optical
products no established practice of using them automatically was found, so the block sits in
`SarGeometricQuality`. The baseline declares what the buyer may
supply (`gcpFormatAccepted`, `gcpTypeAccepted`, `gcpMinCount`, `gcpMaxCount`,
`gcpAccuracyRequired`) and the accuracy that then applies (`geolocationAccuracyWithGcp`). The
improved figure holds **only if** the supplied points meet the declared accuracy — points
measured with a phone would give a worse result than none at all.

**In radar geometry the kind of point matters as much as its accuracy.** `gcpTypeAccepted`
takes `CORNER_REFLECTOR`, `TRANSPONDER` and `SURVEYED_FEATURE`: a corner reflector or a
transponder is a bright point with a known phase centre, while a surveyed natural feature may be
faint in the image or displaced by layover. The submitted set states its own kinds, which must be
among those accepted. No vendor publishes this today; the field exists because the distinction
decides whether the improved figure can hold.

### Acquisition time and acquisition window {#tax-acquisition-time}

Three independent time axes.

| Axis | Field | Meaning |
|---|---|---|
| **When the satellite images** | `fulfilmentTime` in `TaskingTier` | From window opening to acquisition |
| **When the file arrives** | `deliveryLatency` | From order placement (archive) or from acquisition (tasking) |
| **How soon the same place can be imaged again** | `revisitTimeMin` / `Max` in `RevisitProfile` | Interval between successive observations of one point on the ground |

Table: Time axes of an acquisition. {#tbl:tax-time-axes}

Supporting fields. **A duration carries no enforceable range** — the Observed column
below is what real products show, not a rule the catalogue applies; [Where a stated range is not a constraint](#tax-range-not-constraint) says why.

| Field | Type | Observed | Meaning |
|---|-|-|---|
| `illuminationTime` | `Duration` | 0.8 – 25 s | SAR only. How long the radar keeps one point inside its beam — **the source of azimuth resolution**. Explained below |
| `minAcquisitionWindowWidth` | `Duration` | hours to days | The narrowest acquisition window the operator will accept. Explained below |
| `minLeadTime` | `Duration` | hours to days | How much notice an order requires before the window may open. Stated per service level, because it differs between them |
| `timeOfInterest` | `TimePeriod` | — | The stretch of time the request is about. Explained below |
| `maxSchedulingHorizon` | `Duration` | days to a year | How far ahead a **commitment** can be placed |
| `feasibilityHorizon` | `Duration` | up to three months | How far ahead candidate passes can be **searched for**. A different question from the one above, and the one a campaign planner asks |
| `revisitReferenceLatitude` | Decimal · ° | 0 – 90 | **The latitude at which the revisit figures hold.** Without it "daily revisit" is a marketing claim, because revisit grows towards the equator |
| `repeatCycle` | `Duration` | 1 – 60 d | When the satellite returns to *exactly* the same track — a precondition of interferometry, and for optical the interval after which the same viewing geometry recurs. **Not the same as revisit** |
| `orbitTubeDiameter` | Decimal · m | 10 – 1000 | SAR only. Diameter of the tube the orbital track is held within |

Table: Acquisition time supporting fields. {#tbl:tax-time-fields}

**`illuminationTime` — dwell, and where fine azimuth resolution comes from.** A radar
achieves along-track resolution by combining echoes collected while the target stays inside
the beam: the longer the dwell, the longer the synthetic aperture, the finer the result. That
is the whole difference between stripmap and spotlight — spotlight steers the beam to keep
staring at one place instead of sweeping past it.

There is **no fixed ceiling**, and the schema declares none. Observed values run from about
0.8 s for one Sentinel-1 interferometric-wide burst, through 2–3 s in stripmap, to 10–25 s in
spotlight and dwell modes. The figures in this document are observations from the reference
instances and the cited mission documentation, not limits a vendor has declared. Because
`Duration` carries an integer amount, sub-second dwell is written in `MILLISECOND`.

**`minAcquisitionWindowWidth` — why you cannot order "tomorrow at 10:00".** When a new
acquisition is tasked, the buyer does not name a time; they name a **window within which the
satellite may take it**. The satellite can only be over a given point at times its orbit
fixes, so a ten-minute window almost certainly contains no pass at all, and the operator
would have to refuse the order or accept one it cannot fill. This field is the floor the
operator sets — typically hours to days — and it is a hard constraint on feasibility, not a
preference. It belongs in the catalogue precisely so that the buyer finds out before
committing. The narrower the window, the fewer candidate passes, so the lower the collection
success rate and, usually, the higher the price.

**Two horizons, not one.** A buyer planning a campaign asks how far ahead the operator
can tell them whether a pass exists; a buyer placing an order asks how far ahead the
operator will commit to one. Open Cosmos searches opportunities three months out while
committing only fourteen days ahead — so a single "horizon" field would have to be one or
the other, and either answer misleads half the buyers. Checking must reach at least as far
as committing, which is the one rule the pair carries.

**`timeOfInterest` — the stretch of time the request is about.** Under tasking it is the
window the acquisition has to fall inside; under archive ordering `BY_CONSTRAINT` it is the
period searched for scenes that already exist. Under `BY_SCENE` it is inapplicable, because
naming a scene already fixes its time.

In a specification it declares only that the product accepts such an interval and under what
conditions; the concrete dates travel on the order. It is **not** the contract period: a
twelve-month agreement carries its own dates on the order item, and may ask for imagery in
three specific weeks inside it. Those are two different statements and the model keeps them
apart.

Acquisition can follow four patterns, which carry disjoint attribute sets:

| Pattern | Adds |
|---|---|
| `SINGLE` | `retaskOnFailure` |
| `STEREO` | `viewpointCount` (2 or 3), `passMode` (`SINGLE_PASS` \| `MULTI_PASS`), `convergenceAngle`, `passSeparationMax` (multi-pass only) |
| `RECURRING` | `cadenceMin` / `cadenceMax`, `repetitionCountMin` / `Max`, `iterationFailurePolicy`, optionally `memberConstraint` |
| `CONTINUOUS` | `coveragePeriodMin` / `Max` |

Table: Acquisition patterns. {#tbl:tax-acquisition-patterns}

**`STEREO` — two or three views of one target, for elevation models and 3D extraction.**
Introduced for optical products. `convergenceAngle` is the **full** angle between the lines of
sight, not the half angle from the bisector that some vendors quote; for three viewpoints it is
the angle between the two extreme views. For symmetric geometry the base-to-height ratio
follows as B/H = 2 · tan(angle / 2). Whether SAR radargrammetry should use the pattern as well
is open.

**`memberConstraint` — what must hold between the acquisitions of a set.** A recurring order is
how a buyer orders an interferometric pair, a longer interferometric stack, an optical
change-detection series or a monitoring series; the difference lies in what is constrained
between the members. The shared conditions sit in the base class; `SarMemberConstraint` and
`OpticalMemberConstraint` add the sensor-specific ones.

| Field | Sensor | Type · unit | Meaning |
|---|---|---|---|
| `sameTrack` | both | Boolean | Equality condition: all members from the same orbital track. Holds across the **whole set**, whatever the pairing. For optical it is meaningful for systematic missions with a fixed ground track (path/row, relative orbit); agile satellites do not set it |
todo is the pass direction not relevant for optical?
| `samePassDirection`, `sameLookSide` | SAR | Boolean | Further equality conditions, across the whole set |
| `pairingScheme` | both | `CONSECUTIVE` \| `COMMON_REFERENCE` \| `ALL_PAIRS` | **Which pairs the pair-wise bounds below hold between**: each member and the next; each member and one reference acquisition, which the seller selects, normally to minimise baseline spread; or every pair. Mandatory as soon as any pair-wise bound is present. For a set of two all three name the same pair |
| `temporalBaselineMax` | both | `Duration` | Largest time between paired acquisitions. Adds information only under `COMMON_REFERENCE` (distance from the reference) and `ALL_PAIRS` (span of the stack); under `CONSECUTIVE` it would restate `cadenceMax` and is not allowed. No minimum — the smallest gap is always a consecutive one, which `cadenceMin` already bounds |
| `perpendicularBaselineMin` / `Max` | SAR | Decimal · m | Bounds on the perpendicular baseline. The maximum keeps a pair from decorrelating geometrically; the minimum exists for a pair meant for height retrieval, where the height of ambiguity is inversely proportional to the baseline, and is allowed only for a set of two |
| `burstSyncTolerance` | SAR | Decimal · ms | Largest burst synchronisation error — the interferometry condition of the burst modes `TOPSAR` and `SCANSAR` |
| `dopplerCentroidDifferenceMax` | SAR | Decimal · Hz | Largest difference in Doppler centroid between paired acquisitions — the stripmap and spotlight counterpart: once the azimuth spectra stop overlapping the pair does not interfere, however good the baselines are |
| `convergenceAngleMax` | optical | Decimal · ° | Largest angle between the lines of sight of two members — the same quantity as the stereo `convergenceAngle`, which stereo wants large and change detection wants small, so that relief displacement does not appear as change |
| `sunDirectionSeparationMax` | optical | Decimal · ° | Largest angle between the sun directions of two members, so that shadows do not appear as change |
| `commonCoverageFractionMin` | both | Decimal · 0 – 1 | Smallest fraction of the requested area covered by **every** member at once — the set counterpart of `minCoverageFraction`. Independent of the pairing scheme. For optical it counts cloud-free area only |

Table: Conditions between the acquisitions of a set (memberConstraint). {#tbl:tax-member-constraint}

The two optical bounds are angles between direction **vectors**, not differences of azimuth:
an azimuth difference is meaningless near nadir and under a high sun. The absolute ranges —
which off-nadir angles and sun elevations are acceptable at all — stay in
`AcquisitionProfile`; the member constraint bounds only how far the members may differ.

An acquisition outside a bound counts as a failed iteration under `iterationFailurePolicy`, and
under `CONSECUTIVE` that policy cannot be `SKIP`, because a skipped member would create a new
consecutive pair with a doubled gap. A tandem acquisition — two satellites imaging at the same
moment — is not described: the pattern assumes acquisitions at different times.

### Viewing geometry and scene conditions {#tax-viewing-geometry}

Not one of the five fields the activity names, but where SAR and optical differ most visibly.
Both sensor types share the angles of the line of sight; optical adds the sun and the clouds,
because a passive sensor sees only what is lit and not covered.

| Field | Sensor | Type · unit | Meaning |
|---|---|---|---|
| `incidenceAngle` | both | `AngleRange` · ° | Angle of the line of sight against the vertical **on the ground** |
| `offNadirAngle` | both | `AngleRange` · ° | Angle between nadir and the line of sight **at the satellite** — the SAR look angle, and the angle optical vendors usually quote. Not convertible to the incidence angle without the orbital altitude, hence two fields |
| `orbitDirection` | both | enum list | `ASCENDING` \| `DESCENDING` |
| `observationDirection` | SAR | enum list | `LEFT` \| `RIGHT` — the side of the ground track the antenna looks to; with `orbitDirection` it fixes whether the scene is lit from the east or the west |
| `viewingAzimuth` | optical | `AngleRange` · ° | Direction from the ground point towards the satellite, clockwise from north. With `offNadirAngle` it fixes the line of sight, and so the side a building is seen from |
| `sunElevation` | optical | `AngleRange` · ° | Height of the sun above the horizon. Sets illumination and shadow length; negative for night imaging |
| `sunAzimuth` | optical | `AngleRange` · ° | Direction towards the sun — morning or afternoon, and the direction shadows fall |
| `cloudCoverMax` | optical | Percent | Largest acceptable **observed** cloud cover over the requested area. An acceptance threshold: an acquisition above it is not delivered. The observed value of a delivered scene is a fact about that scene, not about the specification |

Table: Viewing geometry and scene conditions. {#tbl:tax-viewing-geometry}

All angle fields are ranges the seller declares and the buyer narrows. The actual angles of a
delivered scene, like its observed cloud cover, travel with the scene.

### Coverage and footprint

Two things that must not be confused: **what the product can cover** and **what the buyer asks
for**.

Product capability, in `CoverageGeometry`:

| Subtype | Selected by | Fields |
|---|---|---|
| `SwathCoverage` | SAR strip and burst modes; optical `PUSHBROOM`, `CONICAL_SCAN`, `WHISKBROOM` | `swathWidth` (1 – 3000 km), `subSwathCount` (1 – 6, SAR only), `stripLengthMin` / `Max` (1 – 1000 km), `footprintAreaNominal` |
| `SceneCoverage` | SAR spotlight modes; optical `FRAME` | `sceneWidth` (2 – 300 km), `sceneLengthMin` / `Max` (2 – 300 km), `footprintAreaNominal` |

Table: Coverage geometry subtypes. {#tbl:tax-coverage-subtypes}

The domains are wide because they span a 5 km SAR spotlight scene and a 2000 km optical
wide-swath scanner. They are estimates from observed products, not vendor declarations.

> [!NOTE]
> `footprintAreaNominal` describes the **acquisition**, not the delivered extent.

The limits the seller declares on what may be asked for, in `TargetProfile`:

| Field | Type | Domain | Meaning |
|---|---|---|---|
| `serviceArea` | `ServiceArea` `[0..*]` | — | Where the product may be ordered **at all**, with the reason the limit is drawn (`ORBITAL` \| `COMMERCIAL` \| `REGULATORY`). Written as inclusions and exclusions, so a worldwide product with two embargoed countries is two exclusions rather than a hand-cut polygon |
| `targetGeometryType` | enum list | `POINT` \| `POLYGON` \| `CORRIDOR` | Which geometries the product accepts. Corridor mode matters for linear infrastructure |
| `targetAreaMin` / `Max` | Decimal · km² | 1 – 25 000 / 1 – 250 000 | Smallest and largest orderable area |
| `timeOfInterest` | `TimePeriod` | — | That the product accepts an interval, and under which ordering modes — [Acquisition time and acquisition window](#tax-acquisition-time) |
| `clippingSupported` | Boolean | — | Whether the delivered extent can be narrowed to the requested area, or the buyer always receives the full acquisition footprint |
| `minCoverageFraction` | Decimal | 0 – 1 | The smallest fraction of the requested area the seller will offer a pass for. A long thin target is refused by this, so the buyer can tell before asking. It bounds each pass on its own; for a set, the share all members cover together is `commonCoverageFractionMin` ([Acquisition time and acquisition window](#tax-acquisition-time)) |

Table: Target limits declared in TargetProfile. {#tbl:tax-target-limits}

> [!IMPORTANT]
> **The requested area itself is not in this table, and not a characteristic at all.** It
> travels on the order as `Product.place` with `role = requestedAoi`. TM Forum gives a
> product a first-class place slot with a role; carrying the same polygon as a characteristic
> as well would be a second copy of one truth, and the two copies would eventually disagree.
>
> `serviceArea` is the exception, and it needs one: a `ProductSpecification` has **no** place
> slot, so a seller's declaration about geography has nowhere else to live. `timeOfInterest`
> stays a characteristic for the mirror-image reason — TM Forum has a place slot and no
> equivalent slot for an interval.
>
> The requested area means two different things depending on the ordering mode: under
> `BY_SCENE` it is a **cut-out** from a named scene and must lie inside it; under
> `BY_CONSTRAINT` and `BY_OPPORTUNITY` it is a **target** to cover. In every mode it must lie
> inside the declared `serviceArea`.

> [!NOTE]
> **Four kinds of area, and conflating any two loses something.**
>
> | Role | Means | Lives in |
> |---|---|---|
> | `serviceArea` | where the product may be ordered at all | the specification |
> | `requestedAoi` | what the buyer asked for | inquiry, qualification, order |
> | `acquisitionFootprint` | what the satellite actually imaged | the product inventory |
> | `deliveredExtent` | what the buyer can actually download | the product inventory |
>
> Table: Kinds of area in the ordering chain. {#tbl:tax-area-kinds}
>
> The first two merged lose the refusal; the last two merged make **clipping invisible**. The
> last three travel as `RelatedPlaceRefOrValue.role`.

## Full attribute inventory

Full definitions in the technical specification; this table is the index. Where a group is
split by sensor type, the attributes are listed as shared · SAR · optical.

| Group | Attributes | What it answers |
|---|---|---|
| Root classification | `sensorType`, `productType`, `constellation`, `platform`, `instrument`, `resolutionClass`, `copernicusCMClass`, `systematicProduction`, `dataType`, `processingLevel`, `geophysicalVariable` | What kind of product this is, and from which spacecraft. `dataType` is SAR only. `geophysicalVariable` is present exactly when `dataType = GEOPHYSICAL` — an L2 wind field as much as an L3 composite; it does not apply to the current optical product types |
| `ArchiveAccess` | `orderingMode`, `standingAccess`, `catalogueInterface`, `archiveDepthFrom`, `includesHistoricalArchive`, `archiveUpdateLatency`, `deliveryLatency`, `sourceSceneRef` | How an already existing scene is obtained |
| `TaskingAccess` | `orderingMode`, `maxSchedulingHorizon`, `feasibilityHorizon`, `exclusivity`, `holdbackPeriod`, `taskingTier` `[1..*]`, `acquisitionPattern` `[1..*]` | How a new acquisition is ordered |
| `TaskingTier` | `tierName`, `priority`, `minLeadTime`, `fulfilmentTime`, `deliveryLatency`, `collectionSuccessRate`, `passLimit` | What service levels are sold |
| `AcquisitionPattern` | `patternType`, `minAcquisitionWindowWidth` + subtype fields | One acquisition, a stereo set, a rhythm, or standing access |
| `MemberConstraint` | `pairingScheme`, `sameTrack`, `temporalBaselineMax`, `commonCoverageFractionMin` · SAR: `samePassDirection`, `sameLookSide`, `perpendicularBaselineMin` / `Max`, `burstSyncTolerance`, `dopplerCentroidDifferenceMax` · optical: `convergenceAngleMax`, `sunDirectionSeparationMax` | What must hold between the acquisitions of a recurring set — a pair, a stack or a change-detection series ([Acquisition time and acquisition window](#tax-acquisition-time)) |
| `RevisitProfile` | `revisitTimeMin` / `Max`, `revisitReferenceLatitude`, `repeatCycle`, `orbitTubeDiameter` (SAR) | How soon the same place can be imaged again, and whether the track repeats closely enough for interferometry |
| `TargetProfile` | `serviceArea`, `timeOfInterest`, `targetGeometryType`, `targetAreaMin` / `Max`, `clippingSupported`, `minCoverageFraction` | The limits on what may be asked for: which geometries, how large, when, how completely covered, and where at all |
| `SensorProfile` | SAR: `frequencyBand`, `centerFrequency`, `bandwidth`, `polarization`, `polarizationMode` · optical: `spectralCategory`, `imagingPrinciple`, `quantisationBits` (todo is this for both?), `nightImaging`, `bandCount`, `spectralSamplingInterval`, `spectralBand` `[0..*]` | What the instrument transmits and receives, or which wavelengths it records ([Spectral bands](#tax-spectral-bands)) |
| `AcquisitionProfile` | `collectionStrategy`, `incidenceAngle`, `incidenceAngleVariation`, `offNadirAngle`, `orbitDirection`, `coverageGeometry` · SAR: `observationDirection`, `squintAngleMax`, `illuminationTime` · optical: `viewingAzimuth`, `sunElevation`, `sunAzimuth`, `cloudCoverMax` | The geometry the image was taken in, and for optical the scene conditions ([Viewing geometry and scene conditions](#tax-viewing-geometry)). `offNadirAngle` replaces the SAR `lookAngle`, which is the same angle. `incidenceAngleVariation` is the far-range minus near-range angle within one image — for a steerable sensor, the maximum over the orderable range; mandatory for SAR |
| `Resolution` | `band`, `axis`, `valueMin` / `valueMax`, `plane`, `referenceAngle`, `averagedOverOrbits` | One resolution figure and the conditions it holds under ([Resolution](#tax-resolution)) |
| `ProcessingProfile` | 14 shared — grid sampling, projection, terrain, elevation model, pixel encoding, ARD conformance · SAR 19 — looks (`looksRange`, `looksAzimuthMin` / `Max`, `enl`), weighting, pixel spacing, calibration, `pixelScale`, speckle filter, `interferometricUse` · optical 10 — `pixelSpacingX` / `Y`, `radiometricQuantity`, atmospheric, BRDF and cloud-mask disclosures, `pansharpeningApplied`, `resolutionEnhancement` | What was done to the signal before delivery. For SAR `geometryProjection` follows completely from `productType`; `terrainHandling` does not — one product type permits several handlings. For optical the product type restricts the permitted pairs of the two |
| `QualityProfile` | `qualityQualifier`, `qualityValidIncidence` (SAR), `qualityValidOffNadir` (optical) + radiometric (2 shared · SAR 7 · optical `snr`, `nedt`), geometric (2 shared · SAR 12, including `gcpTypeAccepted`), interpretability (`niirs`, `niirsScale` · SAR `informationDensity`) | How good the product is, where the figures come from — per group — and under which conditions they hold |
| `DeliveryProfile` | `fileFormat` *(format + metadata + `metadataExtensions` + deprecated)*, `assetLayer` `[1..*]`, `volumeMinGB` / `Max`, `maxBandFileSize`, `deliveryChannel`, `ogcService`, `multiSceneDelivery` | In what form and by what route the data arrives. The asset roles include the optical image layers and masks — cloud, cloud shadow, haze, snow, water, saturation, terrain shadow, sun glint — as well as sun and view angles and `rpc` |
| `CompositeProfile` | `temporalAggregation`, `aggregationPeriod`, `gridReferenceSystem`, `gridSpacing`, `compositingMethod`, `gapFillingMethod` · SAR: `minSourceAcquisitions`, `normalizedIncidenceAngle` · optical: `radiometricBalancing` | Present whenever the output **combines several captures**: a temporal composite, or with `temporalAggregation = SINGLE_DATE` a mosaic of one date. `compositingMethod` and `radiometricBalancing` are mandatory for optical. `normalizedIncidenceAngle` is optional and applies only to backscatter — terrain-flattened `gamma^0` is usually composited without it |
| `LicensingProfile` | `licenceModel`, `eulaTemplate`, `permittedPurpose`, `eligibleBuyerClass`, `exportControl`, `securityClassification` | What the buyer may do with the data, and whether they may buy it at all |

Table: Attribute groups. {#tbl:tax-attribute-groups}

### Quality attributes

Several attributes carry a qualifier **inside the value**, because the number alone is
incomparable:

| Attribute | Qualifier | Why |
|---|---|---|
| `radiometricAccuracyAbs` / `Rel` | `sigmaMultiplier` (1, 2 or 3) | ESA states 1 dB at 3σ; the performance report states 0.317 dB at 1σ. Converted, these **agree**; compared directly they look like a threefold difference. The unit follows `sensorType`: dB for SAR, % for optical |
| `deliveryLatency`, `fulfilmentTime`, `archiveUpdateLatency` | `commitmentLevel` + `achievementRate` | Eight hours guaranteed and eight hours best-effort are two different products behind the same number |
| Resolution | `plane`, `referenceAngle` (an angle or an angular range), `averagedOverOrbits`; for optical `band` | See [Resolution](#tax-resolution) |
| `snr` (optical) | `band` + `referenceRadiance` | A signal-to-noise ratio holds at one signal level; the same instrument shows a far higher figure over a bright desert than over dark water |
| `nedt` (optical, thermal) | `band` + `referenceTemperature` | The same for thermal noise, which depends on the scene temperature |
| `niirs` | `niirsScale` — `VISIBLE` \| `IR` \| `MS` \| `RADAR` | The interpretability scales differ; a 5 on the radar scale and a 5 on the visible scale are not the same statement. Replaces the SAR-only `rniirs`, which is now `niirsScale = RADAR` |

Table: Qualifiers required by quality attributes. {#tbl:tax-quality-qualifiers}

The optical `snr` and `nedt` figures and their domains are model proposals: no numerical figure
with its reference condition was found in the reviewed sources.

> [!NOTE]
> **`archiveUpdateLatency` is measured from the end of sensing** to the moment the scene is
> discoverable and orderable in the archive. Downlink and processing lie inside the interval;
> the buyer's own download does not — that is `deliveryLatency`, measured from order placement.

### Where the quality figures come from — one declaration per group {#tax-where-the-quality-figures-come-from-one-declaration-per-group}

A quality number on its own does not say what kind of statement it is. `qualityQualifier` on
`QualityProfile` says it **per group of figures** — radiometric, geometric, interpretability —
rather than once for the whole block or separately for each of twenty-six values. A vendor may
publish a measured geolocation accuracy and a theoretical noise floor for the same product, so
one posture for the block is too coarse; one per attribute would be twenty-six. The angular
range within which all of them hold stays a single declaration: `qualityValidIncidence` for
SAR, `qualityValidOffNadir` for optical, each a subset of the orderable range of the same
angle. The scopes are the same for both sensor types.

Each entry of `qualityQualifier` carries three fields:

| Field | Values | What it settles |
|---|---|---|
| `scope` | `ALL` · `RADIOMETRIC` · `GEOMETRIC` · `INTERPRETABILITY` | Which group the entry describes. `ALL` states one posture for every group and excludes other entries; otherwise each group appears at most once |
| `basis` | `THEORETICAL` · `MEASURED` · `GUARANTEED` · `NOT_STATED` | Whether the figures are a design budget, a measurement, or a commitment the seller will answer for |
| `aggregation` | `WORST_CASE` · `TYPICAL` · `RANGE` · `MINIMUM_ACROSS_FLEET` · `NOT_STATED` | How one number was arrived at where performance varies — across sub-swaths, across incidence angles, or across the satellites of a constellation |

Table: Fields of a quality qualifier entry. {#tbl:tax-quality-qualifier-fields}

Why this matters commercially: ESA states outright that its published quality values are
to be understood **in the theoretical sense**, and the measured Range PSLR in the 2025
performance report is **partly worse** than the declared threshold. A buyer who reads a
declared figure as a guarantee may receive a product worse than declared with no basis for
complaint. One declaration per group removes that ambiguity.

`NOT_STATED` is a real value, not a placeholder. It records that the vendor published
figures without saying what kind they are — the same distinction `GeolocationMetric`
draws with `UNDEFINED`. **Across the five SAR reference products it is the commonest value, and
that is the finding**: Sentinel-1 declares all its figures theoretical, three products state a
basis for geolocation alone (measured), and one states none at all. The industry mostly does
not declare this.

And one attribute per sensor type whose absence **fails silently**:

> [!IMPORTANT]
> **`pixelScale`** (SAR) — `POWER` \| `AMPLITUDE` \| `DECIBEL`. The same backscatter value can
> arrive as linear power, as amplitude (its square root) or in decibels (its logarithm). A
> recipient treating amplitude as power gets a result that looks correct and is wrong by an
> order of magnitude.
>
> **`radiometricQuantity`** (optical), together with band `scale` and `offset`. The same
> stored integer can be a digital number, a radiance, a top-of-atmosphere or a surface
> reflectance, or a display value. A recipient computing a vegetation index from `VISUAL`
> values, or from reflectance without applying the scale, gets a map that looks plausible and
> measures nothing.
>
> Every other missing field shows up as missing data; these do not.

## Controlled vocabularies

Seventy-five named enumerations in the technical specification, grouped into the rows below.
Values and full definitions are in the technical specification; this is the index with
provenance. Some of them are **discriminators** rather than vocabularies — they select a
subtype (`accessMode`, `patternType`, `sensorType`) and offer the buyer no choice of content.

todo improve table slash syntax is confusing
| Vocabulary | Values | Source |
|---|-|---|
| `SensorType` | 2 | OGC 10-157r4, `eo:sensorType` |
| `ProductType` | 12 SAR · 7 optical | SAR: OGC `eo:productType`, vendor documentation. Optical: Planet SkySat and Tanager product categories; the codes themselves are this model's |
| `ProcessingLevel` | 6 | NASA EOSDIS data processing levels, refined for SAR; optical assignments a local convention (todo make optical eosdis too) |
| `DataType` | 5 | derived from product type; SAR only |
| `ResolutionClass` | 3 | ESA Sentinel-1 Level-1 Product Formatting |
| `CopernicusCMClass` | 2 | ICEYE performance tables *(thresholds unverified)* |
| `CollectionStrategy` | 6 SAR · 4 optical | SAR vendor documentation, all three missions; optical: Planet, Sentinel-2 and Sentinel-3 instrument descriptions, `WHISKBROOM` unconfirmed |
| `FrequencyBand` | 5 | IEEE radar band designations |
| `Polarization` | 4 | OGC `sar:polarisationChannels` |
| `PolarizationMode` | 4 | **OGC `omeo/1.0/sar.xsd`** — `S`, `D`, `T`, `Q` |
| `SpectralCategory`, `ImagingPrinciple` | 5 / 4 | Planet SkySat and Tanager, MODIS; the category scheme is this model's *(values to be verified todo)* |
| `BandCommonName` | 20 | **STAC `eo:common_name`**, lowercase spellings kept (todo make captital) |
| `RadiometricQuantity` | 7 | Planet product documentation, CEOS optical PFS; `VISUAL` a local convention (todo visual is also planet) |
| `TerrainHandling` | 6 | ESA, Capella, ASF; four of them apply to optical |
| `GeometryProjection` | 4 | ESA, ICEYE, Capella, ASF; `SENSOR_GEOMETRY` for optical |
| `WeightingFunction` | 6 | ESA, ICEYE |
| `ResolutionAxis`, `ResolutionPlane` | 4 / 2 | ESA Sentinel-1 Product Definition; `ALONG_TRACK` and `ACROSS_TRACK` for optical |
| `PixelSamplingInterpretation`, `ResamplingMethod` | 2 / 4 | GeoTIFF, STAC `raster` |
| `BrdfCorrection`, `ResolutionEnhancement` | 2 / 3 | Planet product documentation; normalised codes are this model's |
| `TaskingPriority` | 6 | union of ICEYE, Capella and Open Cosmos values |
| `AcquisitionPatternType`, `IterationFailurePolicy` | 4 / 3 | Open Cosmos recurrent and systematic tasking; `STEREO` for optical |
| `StereoPassMode` | 2 | UP42 acquisition modes |
| `PairingScheme` | 3 | model construct, for `memberConstraint` |
| `OrderingMode`, `CatalogueInterface` | 3 / 5 | CEOS OpenSearch Best Practice, vendor APIs. `OrderingMode`'s domain is narrowed per access subtype: an archive sells `BY_SCENE` and `BY_CONSTRAINT`, tasking sells `BY_CONSTRAINT` and `BY_OPPORTUNITY` |
| `CommitmentLevel` | 3 | model construct |
| `QualityScope`, `QualityBasis`, `QualityAggregation` | 4 / 4 / 5 | model construct, the three fields of `qualityQualifier`; `MINIMUM_ACROSS_FLEET` exists because a constellation's figures may hold for its best satellite or for all of them |
| `NiirsScale` | 4 | the NIIRS family of published scales — visible, infrared, multispectral, radar |
| `CoverageType`, `RestrictionBasis` | 2 / 3 | model construct, for `serviceArea` |
| `GeolocationMetric`, `EphemerisClass` | 7 / 3 | ESA, ICEYE |
| `GcpType` | 3 | model construct — no vendor publishes it |
| `PixelScale`, `PixelDataType`, `SpeckleFilter` | 3 / 6 / 5 | ASF HyP3, ICEYE |
| `AssetRole` | 14 SAR · 22 optical | **STAC SAR Extension v1.3.2**, asset roles; optical: STAC asset roles and the layers delivered with optical products *(list not yet complete, values to be verified todo)* |
| `ArdFamily`, `ArdConformanceLevel` | 12 / 3 | **CEOS-ARD SAR PFS v1.3.1**; the five optical families `SR`, `ST`, `AR`, `NLSR`, `SBT` not yet verified against the CEOS specifications (todo) |
| `ConformanceStandard` | 6 | NGA SICD/SIDD/CPHD, STAC, OGC, CEOS |
| `FileFormat`, `MetadataStandard`, `DeliveryChannel`, `OgcService`, `MultiSceneDelivery` | 6 / 4 / 6 / 4 / 2 | OGC service standards, vendor documentation |
| `LicenceModel`, `EulaTemplate`, `PermittedPurpose`, `EligibleBuyerClass`, `ExportControl`, `SecurityClassification` | 5 / 4 / 4 / 3 / 4 / 3 | commercial practice, export-control regimes |
| `TemporalAggregation`, `GridReferenceSystem`, `GeophysicalVariable`, `GapFillingMethod` | 8 / 5 / 6 / 5 | NASA L3A, CEOS-ARD Composite Backscatter; `SINGLE_DATE` for optical mosaics |
| `CompositingMethod`, `RadiometricBalancing` | 3 / 3 | CLMS land surface temperature, MODIS MYD21A2, Planet mosaics |

Table: Controlled vocabularies. {#tbl:tax-vocabularies}

todo document has been verified up to this point.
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
| Spectral radiance | W m⁻² sr⁻¹ µm⁻¹ | SNR reference radiance |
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

## Value ranges and their provenance

Each numeric attribute carries a domain in the machine-readable schema as `minimum` and
`maximum`. Their provenance differs and is stated honestly.

| Provenance | Example attributes | Status |
|---|---|---|
| **Read from a source document** | the incidence angle each resolution figure is stated at, polarisation combinations, weighting coefficients 0.52–0.75, orbit tube diameter 120 m, NESZ, PSLR thresholds | verified |
| **Physically bounded** | angles 0–90°, sun elevation −90–90°, azimuths 0–360°, percent 0–100, sigma multiplier 1–3, `enl` ≥ 1 | inherent |
| **Estimated from observed products** | swath width 1–3000 km, strip length 1–1000 km, scene dimensions, target area, delivery volume, tasking lead times and horizons, optical pixel spacing 0.1–1000 m, wavelength 380–14 000 nm, band count 1–500, stereo convergence angle 5–60° | **own estimate — not a vendor declaration** |
| **Proposed by this model** | optical SNR 10–1000, NEdT 0.01–1 K, sensor quantisation 8–16 bits, `convergenceAngleMax` 0–60°, `sunDirectionSeparationMax` 0–90° | **unverified — no source states them** |

Table: Provenance of value ranges. {#tbl:tax-range-provenance}

> [!NOTE]
> The third and fourth rows are stated explicitly so that no reader mistakes an estimate or a
> proposal for a citation.

### Where a stated range is not a constraint {#tax-range-not-constraint}

Seventeen attributes are of type `Duration` — lead times, latencies, windows, repeat
cycles. For most of them this document quotes a range: "6 h – 7 d", "7 – 365 d". **None of
those ranges is enforced anywhere.**

The reason is structural rather than an oversight. A `Duration` is an amount plus a unit, so
a range from six hours to seven days has its two bounds **on two different fields**, while
`valueFrom` / `valueTo` constrain one field at a time. In the catalogue the attribute becomes
two characteristics — an unbounded integer and a unit from an eight-value list — and nothing
stops a scheduling horizon of three milliseconds.

**How this was settled.** The duration ranges have been taken out of the Domain column
and the column renamed, because a figure printed under "Domain" reads as a constraint and
these are not. What remains there is an Observed column: useful as orientation, not a rule.

The relations between durations that genuinely matter were already rules and stay rules —
a tier's lead time cannot exceed the scheduling horizon, a recurring cadence cannot promise
more often than revisit allows, and a commitment horizon cannot reach beyond the
feasibility horizon.

One real problem survives, and it belongs elsewhere. "Show me products delivering in under
24 hours" is a question a catalogue cannot answer while `amount` and `unit` are two separate
characteristics. That is a **matchmaking** concern rather than a domain one, and the answer
is the same shape as the one used for time encoding: a normalised value derived at the
catalogue adapter, where conversions to another party's format already live.

This was all found by asking whether `illuminationTime` really has a 120-second ceiling. It
had no ceiling at all; the figure existed only in prose.

### One deliberate deviation, and it is not only TM Forum's

A numeric range in a catalogue is carried by `valueFrom` and `valueTo` on
`CharacteristicValueSpecification`. Both are typed **integer**.

That cannot express `bandwidth` 0.01–1.5 GHz, `lookOverlap` 0–0.9, `enl` 4.4 or a resolution
of 0.25 m — all of them ordinary in this domain. Any range whose bounds are not whole numbers
is simply unstateable, and the obvious escape does not work: the typed subclass
`NumberCharacteristicValueSpecification` overrides `value` to number but **leaves
`valueFrom` and `valueTo` as the abstract parent declared them**. So even the explicitly
numeric subclass can only carry integer bounds.

**This was checked in both places.** It holds in the published TM Forum TMF620 v5.0 OAS, and
it holds unchanged in **PSID620 Product Catalog Management v5.0.0**, the file the PSI
consortium derives from it — the derivation does not correct it.

This baseline emits the two fields as **number**. The consequence is that catalogue files
generated from it will not validate against either schema as published. Because the
PSI copy carries it too, it is a question for consortium governance rather
than a note about somebody else's standard.

## Machine-readable form

> [!NOTE]
> **The machine-readable form covers SAR only.** The schema, the generated artefacts and the
> reference instances described below were built before the optical extension. Extending them
> to the optical classes is outstanding; until then the technical specification is the only
> definition of the optical attributes.

todo what to do about this?
The machine-readable form of this baseline is a JSON Schema draft-07 document,
in the convention used by MEF LSO Sonata product schemas and by the PSI consortium — URN `$id`,
a `definitions` section, polymorphism as `oneOf` over subtypes each carrying a single-valued enum
discriminator, and every geometry bound to the public GeoJSON schema.

From it are generated:

| Artefact | Shapes |
|---|---|
| TMF620 `ProductSpecification` | envelope (1 characteristic) · grouped (19) · flat (167, plus 148 aggregation relationships) |
| TMF620 `ProductOffering` | envelope (1) · grouped (17) · flat (122, of which 17 leave the buyer a choice) |
| TMF622 `ProductOrder` | envelope (1) · grouped (17) · flat-indexed (110, of which 11 fall on characteristics the offering left open) |

Table: Artefacts generated from the machine-readable form. {#tbl:tax-generated-artefacts}

The three shapes are the same content at three granularities, and they exist to be compared:
the envelope carries the whole configured product as one object value, the flat form declares
one entry per leaf. Array members carry an index only in the offering and order forms — an
index names a concrete element, and at specification time none has been chosen.

Five reference instances are filled exclusively from cited vendor documentation: Sentinel-1
IW GRDH, ICEYE Spot SLC, Capella Spot GEO, ASF HyP3 RTC, and one invented product sold both
from the archive and through tasking, which exists to exercise the combinations no single
real product shows.

## Source register

Three levels: `FV` verified at source · `PV` partly verified · `NV` not read at source.

### Standards

| | Document | Taken from it |
|:---:|---|---|
| `FV` | **TMF620 Product Catalog Management, OAS v5.0.0** | Characteristic structure, `charSpecRelationship` with aggregation/dependency/exclusivity, `targetProductSchema`, `@valueSchemaLocation`. **Negative finding:** no `minimumQuantity`, no `Constraint` schema |
| `FV` | **OGC 10-157r4**, schema `omeo/1.0/sar.xsd` | The seven SAR elements; `polarisationMode` values including `T`; the enumerated set of permitted polarisation channel combinations |
| `FV` | **STAC Specification 1.1** + `sar` 1.3.2, `product`, `processing`, `raster`, `sat`, `view`, `proj` | Asset roles, field mapping, deprecated fields |
| `FV` | **OGC Community Standard 25-004 / 25-005** *(STAC, adopted 28 Oct 2025)* | STAC's status as an OGC standard |
| `FV` | **STAC `eo` and `view` extensions** | Optical: `eo:common_name` band names, `eo:cloud_cover`; `view:off_nadir`, `view:azimuth`, `view:sun_elevation`, `view:sun_azimuth` |
| `FV` | **CEOS-ARD SAR PFS v1.3.1** | Six sub-product families, Threshold and Goal levels, required asset roles |
| `PV` | **CEOS-ARD optical PFS** — Surface Reflectance, Surface Temperature, Aquatic Reflectance, Nighttime Lights | Per-band wavelength and response information, scale and offset, night imaging. **Not verified:** (todo check) the family definitions themselves and their required asset roles |
| `NV` | **NIIRS** (todo check nv) visible, infrared, multispectral and radar scales | That the scales are separate and not comparable; the scales themselves were not read |
| `FV` | **CEOS OpenSearch Best Practice** | Catalogue interface conventions |
| `FV` | **MEF LSO Sonata product schemas** (Access E-Line) | Schema convention: draft-07, URN `$id`, `oneOf` with commented discriminator hints |
| `FV` | **PSI consortium product schemas** (satelliteCapacity) | Directory and reference convention, GeoJSON binding |
| `PV` | **OGC 17-084r1**, **OGC 13-026r9** | Document character and scope |
| `NV` | **NGA SICD / SIDD / CPHD** | Present as conformance values; the metadata field sets were not reviewed |
| `NV` | **NASA EOSDIS Data Processing Levels** | Basis of the level mapping |

Table: Standards used as sources. {#tbl:tax-standards}

### Mission and product documentation

| | Source | Taken from it |
|:---:|---|---|
| `PV` | **Sentinel-1 Product Definition, S1-RS-MDA-52-7440**, issue 2/7 (2016) | Product Performance Parameters table; the caveat that all values are theoretical; the incidence angle at which each resolution figure is stated, averaged over orbits; PSLR, NESZ, radiometric accuracy and ALE declarations |
| `NV` | **Sentinel-1 Product Definition, issue 2/11** (Nov 2025) | **Deliberately unverified.** Behind a Confluence REST API returning 403. Numeric values in examples come from issue 2/7 and may be out of date; the **field structure**, which is what this baseline takes, is stable between issues |
| `FV` | **Sentinel-1 Annual Performance Report 2025** | Measured versus declared figures; the reporting format `−20.56 ± 0.49 (311)`; per-sub-swath and per-satellite breakdown |
| `FV` | **SentiWiki — S1 Products / S1 Mission** | Current product breakdown |
| `FV` | **Capella Space SAR Imagery Products Guide** | Product formats; the three-way confusion between trade name, strategy and parameter set; adaptive azimuth looks. |
| `FV` | **ICEYE Data Product Specification** (sar.iceye.com) | Imaging modes, tasking priorities and lead times, delivery service levels |
| `NV` | **ASF HyP3 Products (RTC)** | Classification of RTC as L2 by ASF, from the service description |
| `NV` | **Sentinel-1 SAR Technical Guide** | **Unavailable at source** — `sentinel.esa.int` no longer resolves; treated as superseded by SentiWiki |

Table: Mission and product documentation used as sources. {#tbl:tax-mission-docs}

todo cross check with products
### Optical product documentation

| | Source | Taken from it |
|:---:|---|---|
| `FV` | **Planet SkySat** product documentation | The product categories behind `DN`, `DN_ORTHO`, `TOAR`, `TOAR_ORTHO` and `VISUAL_ORTHO`; frame acquisition; panchromatic and multispectral bands; pansharpening, upsampling and super resolution; night imaging |
| `FV` | **Planet Tanager** product documentation | Surface-reflectance products `SR` and `SR_ORTHO`; pushbroom hyperspectral acquisition with about 426 bands at about 5 nm spacing; ISOFIT atmospheric correction |
| `FV` | **PlanetScope, Pelican, ARPS** product documentation | Band widths; 6SV2.1 atmospheric correction; UDM2 cloud masks; BRDF-adjusted (NBAR) reflectance |
| `FV` | **Planet Process API** and **UP42** acquisition modes | Resampling and upsampling; single-pass and multi-pass stereo |
| `FV` | **Copernicus Sentinel-3 SLSTR**, **Sentinel-2 MSI** descriptions | Conical scanning; pushbroom acquisition |
| `PV` | **Planet stereo orders** | Stereo and tri-stereo; convergence quoted as half angles (15°, 27.5°) |
| `PV` | **CLMS land surface temperature**, **MODIS MYD21A2**, **Planet mosaics** | Median and mean compositing; radiometric balancing across seamlines |

Table: Optical product documentation used as sources. {#tbl:tax-optical-docs}

The optical sources describe what products exist and what they contain. The normalised codes
built on them — product types, processing levels, the pairing of product type with geometry,
and the `VISUAL` radiometric quantity — are this model's construction and carry `NV` in the
technical specification.

## Status and next steps

**Delivered for review.** What can be said about its completeness, stated as narrowly as the
evidence allows: the SAR attribute set was exercised by generating catalogue, offering and order
documents from it in three granularities each, by filling five reference products from cited
vendor documentation, and by writing one complete purchase from enquiry to delivered scene.
All of that validates against the schema, 53 business rules hold across every product, and
each of the rules guarding a case no vendor publishes is checked by a test that breaks the
product on purpose.

That is evidence the set is **internally consistent and sufficient for the documents built
here**. It is not yet evidence that a PSI catalogue will accept it: no template has been
loaded into one, and until that happens the claim stops at this sentence.

What this baseline does **not** yet support:

* **Matchmaking axes.** The attribute-to-axis mapping and the scoring guidance are not part of
  this document; they are in the companion `EO-Matchmaking-Axes.md`.
* **Optical products, beyond the specification.** The optical attributes are defined in the
  technical specification and summarised here, but have not yet been through the exercise above:
  no schema, no generated documents, no reference instance. Several optical vocabularies —
  `SpectralCategory`, `ImagingPrinciple`, the optical asset roles — are still to be verified,
  the optical CEOS ARD families and their required layers are unverified, and derived optical
  variables are deferred.
* **Theoretical versus measured quality, in practice.** The model can now say it per group of
  figures ([Where the quality figures come from — one declaration per group](#tax-where-the-quality-figures-come-from-one-declaration-per-group)); most vendors still do not, and `NOT_STATED` remains the commonest value. A
  buyer treating a declared value as a guarantee may receive a product worse than declared, with
  no basis for complaint.
* **The [open points](#tax-open-points)**, and tandem (bistatic) acquisition,
  which the model does not describe.