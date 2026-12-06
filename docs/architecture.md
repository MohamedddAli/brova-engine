# Proposed architecture

## Runtime boundaries

`app/api` owns HTTP schemas and routes. It does not perform image processing or
export Blender assets.

`app/services/ingestion` reads product image references and creates immutable
source-image records. It must validate MIME type, dimensions, byte size,
readability, duplicates, and external URL targets.

`app/services/preprocessing` normalizes an image and delegates segmentation and
quality assessment to independent helpers.

`app/services/classification` identifies the garment category, cut, and image
type. It must not replace an unrecognized cut or incompatible template silently.

`app/services/landmarks` produces normalized image landmarks with confidence
scores. Manual test landmarks implement the same interface.

`app/services/texture_mapping` maps visible garment pixels into the template UV
layout. It must not import Blender or filesystem-specific asset code.

`app/services/quality` validates UV coverage, confidence, alignment, and texture
distortion. A quality report is separate from job success.

`app/services/template_registry` loads validated template metadata and mesh variants.

`app/services/asset_generation` owns Blender subprocesses and GLB export. Blender
operations must be isolated from FastAPI because Blender may require a separate
Python runtime and process.

`app/workers` owns retryable job execution and progress persistence.

## Processing flow

1. Persist a job and immutable source-image records.
2. Validate and normalize the submitted image references.
3. Segment the garment and assess image quality.
4. Classify the garment and selected template compatibility.
5. Detect or accept manual landmarks.
6. Map visible regions into UV panels and merge confidence-weighted views.
7. Produce a quality report.
8. Export the supported size meshes through Blender.
9. Persist asset locations, metadata, warnings, and final status.

## Job state

Use one job record as the source of truth for status and progress. Job states are
`queued`, `processing`, `succeeded`, `failed`, and `cancelled`. Processing stages
must be persisted so retries restart deterministically.

Repeatable processing should use the same template version and model versions.
An asset package must include the UV texture, confidence mask, quality report,
and provenance metadata.

## Storage boundary

Keep source images, working files, textures, and exported assets separate.
The API must expose opaque asset IDs or paths under a public storage abstraction,
never raw server paths.

## Suggested package layout

```text
app/
  api/routes/
  core/
  schemas/
  services/
    ingestion/
    preprocessing/
    segmentation/
    classification/
    landmarks/
    texture_mapping/
    quality/
    asset_generation/
    template_registry/
  workers/
  storage/
  utils/
templates/
  tshirts/
tests/
docs/
scripts/
```

Empty directories should not be added merely to match the suggested layout.
