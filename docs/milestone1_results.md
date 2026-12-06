# Milestone 1 results

## Implemented

- Encoded-image validation for empty, oversized, undersized, unreadable, and
  duplicate content.
- Independent ingestion and preprocessing interfaces.
- Processing-time image normalization.
- OpenCV GrabCut segmentation.
- Largest-connected-component cleanup.
- Garment bounding-box extraction.
- Image-quality metadata.
- Unit coverage for format, dimensions, duplicate images, normalization, and masks.

## Verification

The Milestone 1 unit suite contains 6 passing tests.

A synthetic 256-square PNG with a colored central garment shape produced:

- Normalized size: `256 x 256`
- Segmented foreground coverage: `31.69%`
- Bounding box: `(64, 48, 129, 161)`
- Resolution and foreground checks: passed

## Limitations

- Segmentation is not validated on real T-shirt photographs.
- There is no real fixture dataset yet.
- GrabCut does not know the garment category and may merge sleeves, torso, or
  complex backgrounds incorrectly.
- No transparent image-mask preservation is implemented at this stage.
- No external URL ingestion or SSRF defense is implemented.
- No API or background worker is implemented.

Do not classify the segmentation or quality algorithm as production-ready until
it is measured against a representative fixture set.
