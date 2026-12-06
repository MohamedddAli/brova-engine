# Dependency rationale

## Core dependencies

- **FastAPI**: versioned REST API and Pydantic integration.
- **Pydantic**: request, result, and job-state schemas.
- **Uvicorn**: local and container ASGI serving.
- **OpenCV**: image decoding, masks, contour extraction, transforms, and TPS
  utilities.
- **NumPy**: arrays and numerical primitives shared by every image-processing stage.
- **Pillow**: format checks and image metadata support where OpenCV is insufficient.
- **PyTorch**: only for segmentation or landmark models selected in later milestones.
- **Background worker**: a process queue such as Celery or a repository-contained
  worker abstraction. The queue choice is deferred until ingestion and job-state
  persistence are implemented.
- **Blender**: external 3D runtime for UV verification and GLB export. It is not a
  regular application dependency and must not be loaded in the FastAPI process.
- **pytest**: unit and integration tests.

## Deferred dependencies

- A model framework beyond PyTorch should not be added until a measured model
  need is proven.
- A hosted inference SDK is not required.
- A diffusion package is not required for the MVP.
- Redis/PostgreSQL dependencies are deferred until persistence and concurrency
  requirements are established.

## License and model process

Before adding pretrained code or weights, record source URL, license, model version,
download checksum, architecture, input contract, and generated-asset restrictions.
Do not assume that a repository or research paper license permits redistribution.
