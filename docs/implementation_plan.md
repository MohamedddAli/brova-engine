# Milestone implementation plan

## Milestone 0: repository and architecture

Status: complete.

Completed:

- Inspected the workspace.
- Confirmed that there is no existing source tree or Git repository.
- Confirmed that Python and Blender are not installed or available on `PATH`.
- Defined package boundaries and the asynchronous processing flow.

Milestone 0 is complete when the runtime/toolchain decisions and template
requirements are reviewed.

## Milestone 1: ingestion and preprocessing

Status: complete.

Implement immutable source ingestion, URL SSRF defenses, size/dimension limits,
format validation, duplicate detection, segmentation, foreground masks,
garment bounding boxes, normalization, and quality metadata.

Exit criteria:

- Unit tests cover valid, unreadable, oversized, duplicate, and unsupported inputs.
- A fixture T-shirt produces a bounded normalized image and foreground mask.
- Internal exception types and structured logs are visible at the service boundary.

## Milestone 2: T-shirt landmark detection

Evaluate a suitable open-license pretrained solution before training. Preserve a
manual-landmark fixture interface for algorithm-independent tests.

Exit criteria:

- Every landmark has normalized coordinates and confidence.
- Missing required landmarks return an explicit failure or better-image request.
- Tests verify normalized bounds and confidence ranges.

## Milestone 3: template and UV pipeline

Create or import a legally reusable T-shirt model with three separate S, M, and L
meshes and a documented UV layout.

Exit criteria:

- Meshes have finite positions and normals, valid topology, UV coordinates in
  `[0,1]`, and documented cut metadata.
- A shared texture can apply to every compatible size variant.

## Milestone 4: texture mapping

Implement landmark-based geometric alignment and TPS transfer independently of
Blender. Generate separate texture, confidence, coverage, and diagnostics outputs.

Exit criteria:

- Tests demonstrate the destination panel mapping and confidence behavior.
- A one-view texture leaves unseen or low-confidence regions explicitly unknown.
- Multiple views merge without allowing lower-confidence data to overwrite
  high-confidence data.

## Milestone 5: Blender export

Add Blender subprocess integration, material setup, UV verification, and GLB export.

Exit criteria:

- Automated tests open or parse every exported GLB and verify referenced size,
  UV assignment, and texture data.
- Export produces separate S, M, and L assets from the shared compatible texture.

## Milestone 6: API and worker

Implement versioned routes, job state persistence, progress updates, retries,
assets, and quality reports.

Exit criteria:

- HTTP processing requests enqueue work and do not run CPU-intensive processing
  in the request process.
- Status and asset endpoints expose no raw server paths.

## Milestone 7: evaluation

Build the 50-image T-shirt fixture set and record segmentation, landmarks,
coverage, alignment, texture fidelity, processing time, and failure rates.

No refinement milestone should claim automatic success beyond measured quality.
