# Brova Engine

Brova Engine converts flat-lay or model-worn garment photographs into textured,
size-specific GLB assets using reusable garment templates.

## Milestone 0 status

The repository is a clean workspace and does not contain an existing implementation.
Python and Blender are not currently available on the system `PATH`.

Milestone 0 delivers the architecture and implementation baseline only. No mesh,
segmentation model, landmark model, texture mapper, API, or generated GLB should
be described as implemented until it is tested.

## Milestone 1 status

Milestone 1 adds image ingestion and deterministic preprocessing helpers. It
currently uses OpenCV GrabCut segmentation with a largest-connected-component
mask and must be evaluated against real T-shirt fixtures before it is considered
production-ready.

## Current scope

The initial product scope is one T-shirt template with separate S, M, and L meshes
and a shared compatible UV texture. The MVP must use the same image-processing
pipeline for HTTP submissions and background jobs.

## Documentation

- [Architecture](docs/architecture.md)
- [Implementation plan](docs/implementation_plan.md)
- [Dependency rationale](docs/dependencies.md)
- [Initial template requirements](docs/template_requirements.md)
