# Initial T-shirt template requirements

## Geometry

Create or legally license one T-shirt template for each supported cut. The initial
MVP requires `tshirt_regular` with separate S, M, and L meshes. Each size must be
an authored or derived predefined mesh, not a runtime uniform scale of one mesh.

Every mesh must include:

- Consistent vertex semantic names and fixed topology.
- A non-empty UV data layer.
- UV coordinates in `[0,1]`.
- Separate front and back regions.
- No unintended self-intersections or open boundaries.
- Finite positions and normals.
- Documented units, scale, forward axis, and up axis.
- Stable template IDs and version numbers.

## UV and texture

Use a shared 1024-square or 2048-square texture resolution across compatible size
variants. The UV layout must reserve:

- Front body panel.
- Back body panel.
- Front or back sleeve regions as appropriate.
- Neckline region.
- Explicit unknown or neutral region for unmapped pixels.

All layout decisions must be documented in normalized UV coordinates and test fixtures.

## Landmark contract

The template metadata must define expected image landmarks:

- Left and right shoulders.
- Left and right sleeve endpoints.
- Neckline boundaries.
- Left and right torso boundaries.
- Bottom hem endpoints.

The image coordinates are normalized to the garment image. The mapping module must
convert each template landmark to UV coordinates through an independently tested
mapping contract.

## Validation

Before use, validate:

- File opens in Blender.
- Geometry is manifold or has documented permitted boundary exceptions.
- UV assignment is complete for the required rendered regions.
- Shared texture applies consistently to all three variants.
- GLB export loads in a 3D viewer and preserves UV and material references.
- Exact license and source attribution are retained with the template.

## External asset status

No production T-shirt geometry is present in this repository. It must not be
replaced with generated, procedurally stretched, or placeholder geometry and
presented as production-ready.
