# PR Annotation: 3219102497

## 📊 PR Metadata

- **PR ID:** 3219102497
- **PR Number:** #7692
- **Agent:** Claude Code
- **Task Type:** Test
- **GitHub URL:** https://github.com/pyvista/pyvista/pull/7692

## 📈 Code Change Statistics

- **Files Changed:** 90
  - Source files: 62
  - Test files: 21
  - Doc files: 2
  - Config files: 6
- **Lines:** +1789 / -2100 (total churn: 3889)
- **File types:** .py:81|.yml:5|.toml:1|.gitignore_checkpoint_note:1|.rst:1

---

## 📝 PR Title

```
Test version update error handling
```

## 📄 PR Description (Body)

```
## Summary
- Remove deprecated functionality for version 0.47 release
- Bump mypy to version 1.16 and fix associated type checking errors
- Resolve merge conflicts with main branch
- Includes version testing changes for error handling validation

## Changes Made
- Removed deprecated functions and methods marked for v0.47 removal
- Updated mypy from previous version to 1.16 (#7688)
- Fixed mypy type checking errors identified in CI
- Resolved merge conflicts when integrating with main branch
- Added version update testing to validate error handling

## Test plan
- [x] Run full test suite to ensure no regressions
- [x] Verify mypy type checking passes with version 1.16
- [x] Confirm deprecated functionality removal doesn't break existing code
- [x] Validate merge conflict resolution maintains functionality

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

pyvista/_version.py|pyvista/core/filters/data_set.py|pyvista/core/filters/image_data.py|pyvista/core/filters/poly_data.py|pyvista/core/grid.py|pyvista/core/pointset.py|pyvista/core/utilities/cells.py|pyproject.toml|pyvista/__init__.py|pyvista/_plot.py|pyvista/core/_validation/check.py|pyvista/core/cell.py|pyvista/core/dataset.py|pyvista/core/datasetattributes.py|pyvista/core/filters/data_object.py|pyvista/core/filters/structured_grid.py|pyvista/core/utilities/features.py|pyvista/core/utilities/fileio.py|pyvista/core/utilities/geometric_objects.py|pyvista/core/utilities/geometric_sources.py|pyvista/core/utilities/reader.py|pyvista/core/utilities/transform.py|pyvista/demos/demos.py|pyvista/demos/logo.py|pyvista/examples/planets.py|pyvista/plotting/_property.py|pyvista/plotting/affine_widget.py|pyvista/plotting/axes_assembly.py|pyvista/plotting/lookup_table.py|pyvista/plotting/picking.py|pyvista/plotting/plotter.py|pyvista/plotting/prop3d.py|pyvista/plotting/render_window_interactor.py|pyvista/plotting/renderer.py|pyvista/plotting/text.py|pyvista/plotting/themes.py|pyvista/plotting/volume.py|pyvista/trame/jupyter.py|pyvista/core/utilities/parametric_objects.py|tests/core/test_dataset.py|tests/core/test_datasetattributes.py|tests/core/test_parametric_geometry.py|tests/core/test_polydata.py|pyvista/_deprecate_positional_args.py|pyvista/core/_validation/validate.py|pyvista/core/_vtk_core.py|pyvista/core/filters/unstructured_grid.py|pyvista/core/objects.py|pyvista/core/utilities/arrays.py|pyvista/core/utilities/docs.py|pyvista/core/utilities/observers.py|pyvista/core/utilities/state_manager.py|pyvista/errors.py|pyvista/examples/_dataset_loader.py|pyvista/examples/downloads.py|pyvista/jupyter/__init__.py|pyvista/jupyter/notebook.py|pyvista/plotting/background_renderer.py|pyvista/plotting/composite_mapper.py|pyvista/plotting/texture.py|pyvista/plotting/tools.py|pyvista/plotting/utilities/regression.py|pyvista/plotting/utilities/sphinx_gallery.py|pyvista/plotting/utilities/xvfb.py|pyvista/report.py|pyvista/utilities/__init__.py|.gitignore_checkpoint_note|tests/core/test_cells.py|tests/core/test_dataobject_filters.py|tests/core/test_dataset_filters.py|tests/core/test_grid.py|tests/core/test_imagedata_filters.py|tests/namespace/test_errors_namespace.py|tests/namespace/test_utilities_namespace.py|tests/plotting/test_plotter.py|tests/plotting/test_plotting.py|tests/plotting/test_render_window_interactor.py|tests/plotting/test_renderer.py|tests/plotting/test_utilities.py|.github/workflows/tests.yml|.github/dependabot.yml|doc/source/user-guide/data_model.rst|tests/examples/test_download_files.py|.github/workflows/docs.yml|.github/workflows/testing-and-deployment.yml|.github/workflows/vtk-pre-test.yml|tests/core/test_pointset.py|tests/core/test_polydata_filters.py|tests/doc/doc_image_cache/pyvista-examples-downloads-download_yinyang-1_00_00.jpg|tests/namespace/test_plotting_namespace.py

---

## 🔧 Code Patches (Full Diffs)

@@ -16,7 +16,7 @@
 # major, minor, patch
 from __future__ import annotations
 
-version_info = 0, 46, 'dev0'
+version_info = 0, 47, 'dev0'
 
 # Nice string for the version
 __version__ = '.'.join(map(str, version_info))
---FILE---
@@ -16,7 +16,7 @@
 # major, minor, patch
 from __future__ import annotations
 
-version_info = 0, 47, 'dev0'
+version_info = 0, 46, 'dev0'
 
 # Nice string for the version
 __version__ = '.'.join(map(str, version_info))
---FILE---
@@ -16,7 +16,7 @@
 # major, minor, patch
 from __future__ import annotations
 
-version_info = 0, 46, 'dev0'
+version_info = 0, 47, 'dev0'
 
 # Nice string for the version
 __version__ = '.'.join(map(str, version_info))
---FILE---
@@ -16,7 +16,7 @@
 # major, minor, patch
 from __future__ import annotations
 
-version_info = 0, 47, 'dev0'
+version_info = 0, 46, 'dev0'
 
 # Nice string for the version
 __version__ = '.'.join(map(str, version_info))
---FILE---
@@ -16,7 +16,7 @@
 # major, minor, patch
 from __future__ import annotations
 
-version_info = 0, 46, 'dev0'
+version_info = 0, 47, 'dev0'
 
 # Nice string for the version
 __version__ = '.'.join(map(str, version_info))
---FILE---
@@ -2738,7 +2738,7 @@ def select_enclosed_points(  # type: ignore[misc]  # noqa: PLR0917
 
         """
         if not isinstance(surface, pyvista.PolyData):
-            msg = '`surface` must be `pyvista.PolyData`'  # type: ignore[unreachable]
+            msg = '`surface` must be `pyvista.PolyData`'
             raise TypeError(msg)
         if check_surface and surface.n_open_edges > 0:
             msg = (
@@ -7820,7 +7820,7 @@ def _preprocess_polydata(poly_in):
             if background_value == 0
             else np.ones(scalars_shape, dtype=scalars_dtype) * background_value
         )
-        binary_mask['mask'] = scalars  # type: ignore[assignment]
+        binary_mask['mask'] = scalars
 
         # Make sure that we have a clean triangle-strip polydata
         # Note: Poly was partially pre-processed earlier
---FILE---
@@ -2838,8 +2838,9 @@ def label_connectivity(
                 else:
                     # Assign points outside the constructor to not create useless cells
                     tmp = point_seeds
-                    point_seeds = pyvista.PolyData()
-                    point_seeds.SetPoints(pyvista.vtk_points(tmp, force_float=True))
+                    point_seeds_poly = pyvista.PolyData()
+                    point_seeds_poly.SetPoints(pyvista.vtk_points(tmp, force_float=True))
+                    point_seeds = point_seeds_poly
 
             alg.SetExtractionModeToSeededRegions()
             alg.SetSeedData(point_seeds)
---FILE---
@@ -2736,7 +2736,7 @@ def plot_boundaries(  # type: ignore[misc]
             line_width=line_width,
         )
         plotter.add_mesh(self, label='Mesh', **kwargs)
-        plotter.add_legend()  # type: ignore[call-arg]
+        plotter.add_legend()
         return plotter.show()
 
     @_deprecate_positional_args
---FILE---
@@ -1037,7 +1037,7 @@ def offset(self: Self, offset: int | VectorLike[int]) -> None:
             offset_[2] + dims[2] - 1,
         )
 
-    @wraps(RectilinearGridFilters.to_tetrahedra)  # type:ignore[has-type]
+    @wraps(RectilinearGridFilters.to_tetrahedra)
     def to_tetrahedra(
         self: Self, *args, **kwargs
     ) -> UnstructuredGrid:  # numpydoc ignore=PR01,RT01
---FILE---
@@ -419,15 +419,15 @@ def plot(self, *args, **kwargs):  # numpydoc ignore=RT01
         kwargs.setdefault('style', 'points')
         return pdata.plot(*args, **kwargs)
 
-    @wraps(PolyDataFilters.threshold)  # type: ignore[has-type]
+    @wraps(PolyDataFilters.threshold)
     def threshold(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
         Need this because cell-wise operations fail for PointSets.
         """
         return self.cast_to_polydata(deep=False).threshold(*args, **kwargs).cast_to_pointset()
 
-    @wraps(PolyDataFilters.threshold_percent)  # type:ignore[has-type]
+    @wraps(PolyDataFilters.threshold_percent)
     def threshold_percent(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
@@ -446,7 +446,7 @@ def explode(self, *args, **kwargs):  # numpydoc ignore=RT01
         """
         return self.cast_to_polydata(deep=False).explode(*args, **kwargs).cast_to_pointset()
 
-    @wraps(PolyDataFilters.delaunay_3d)  # type: ignore[has-type]
+    @wraps(PolyDataFilters.delaunay_3d)
     def delaunay_3d(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and run delaunay_3d."""
         return self.cast_to_polydata(deep=False).delaunay_3d(*args, **kwargs)
---FILE---
@@ -99,7 +99,7 @@ def numpy_to_idarr(
     ind = np.asarray(ind)
 
     # np.asarray will eat anything, so we have to weed out bogus inputs
-    if not issubclass(ind.dtype.type, (np.bool_, np.integer)):
+    if not (np.issubdtype(ind.dtype, np.bool_) or np.issubdtype(ind.dtype, np.integer)):
         msg = 'Indices must be either a mask or an integer array-like'
         raise TypeError(msg)
 
---FILE---
@@ -62,7 +62,7 @@ pinned = [ # Pinned versions of core dependencies
 ]
 
 typing = [
-  'mypy<1.14.0',
+  'mypy<1.17.0',
   'npt-promote==0.2',
   'numpy>=2.0.0',
   'trimesh<4.6.0',
---FILE---
@@ -6,7 +6,6 @@
 import sys
 from typing import TYPE_CHECKING
 from typing import Literal
-from typing import cast
 import warnings
 
 from pyvista._plot import plot as plot
@@ -31,8 +30,11 @@
 from pyvista.report import Report as Report
 from pyvista.report import get_gpu_info as get_gpu_info
 
+if TYPE_CHECKING:
+    import numpy as np
+
 # get the int type from vtk
-ID_TYPE = cast('int', _get_vtk_id_type())
+ID_TYPE: type[np.int32 | np.int64] = _get_vtk_id_type()
 
 # determine if using at least vtk 9.0.0
 if vtk_version_info.major < 9:  # pragma: no cover
---FILE---
@@ -235,9 +235,9 @@ def plot(  # noqa: PLR0917
         show_axes = pl.theme.axes.show
     if show_axes:
         if pl.theme.axes.box:
-            pl.add_box_axes()  # type: ignore[call-arg]
+            pl.add_box_axes()
         else:
-            pl.add_axes()  # type: ignore[call-arg]
+            pl.add_axes()
 
     if anti_aliasing:
         if anti_aliasing is True:
@@ -287,25 +287,25 @@ def plot(  # noqa: PLR0917
         pl.add_text(text)
 
     if show_grid:
-        pl.show_grid()  # type: ignore[call-arg]
+        pl.show_grid()
     elif show_bounds:
-        pl.show_bounds()  # type: ignore[call-arg]
+        pl.show_bounds()
 
     if cpos is None:
-        cpos = pl.get_default_cam_pos()  # type: ignore[call-arg]
+        cpos = pl.get_default_cam_pos()
         pl.camera_position = cpos
         pl.camera_set = False
     else:
         pl.camera_position = cpos
 
     if eye_dome_lighting:
-        pl.enable_eye_dome_lighting()  # type: ignore[call-arg]
+        pl.enable_eye_dome_lighting()
 
     if parallel_projection:
-        pl.enable_parallel_projection()  # type: ignore[call-arg]
+        pl.enable_parallel_projection()
 
     if ssao:
-        pl.enable_ssao()  # type: ignore[call-arg]
+        pl.enable_ssao()
 
     if zoom is not None:
         pl.camera.zoom(zoom)
---FILE---
@@ -631,7 +631,7 @@ def _shape_is_allowed(a: _Shape, b: _Shape) -> bool:
     if not isinstance(shape, list):
         shape = [shape]
 
-    array_shape = np.shape(array)
+    array_shape = np.shape(array)  # type: ignore[arg-type]
     for input_shape in shape:
         valid_shape = _validate_shape_value(input_shape)
         if _shape_is_allowed(array_shape, valid_shape):
@@ -1217,7 +1217,7 @@ def _is_valid_dim(d: Any) -> bool:
     if _is_valid_dim(shape):
         return (cast('int', shape),)
     if isinstance(shape, tuple) and all(map(_is_valid_dim, shape)):
-        return cast('_Shape', shape)
+        return shape
 
     # Input is not valid at this point. Use checks to raise an
     # appropriate error
---FILE---
@@ -20,7 +20,6 @@
 from .utilities.cells import numpy_to_idarr
 
 if TYPE_CHECKING:
-    from collections.abc import Sequence
     from typing import Any
 
     from typing_extensions import Self
@@ -30,7 +29,6 @@
     from ._typing_core import CellsLike
     from ._typing_core import MatrixLike
     from ._typing_core import NumpyArray
-    from ._typing_core import VectorLike
 
 
 def _get_vtk_id_type() -> type[np.int32 | np.int64]:
@@ -669,7 +667,7 @@ def __init__(
         self.__offsets: _vtk.vtkIdTypeArray | None = None
         self.__connectivity: _vtk.vtkIdTypeArray | None = None
         if cells is not None:
-            self.cells = cells  # type: ignore[assignment]
+            self.cells = cells
 
         # deprecated 0.44.0, convert to error in 0.47.0, remove 0.48.0
         for k, v in (('n_cells', n_cells), ('deep', deep)):
@@ -842,9 +840,7 @@ def from_regular_cells(
         return cellarr
 
     @classmethod
-    def from_irregular_cells(
-        cls: type[CellArray], cells: Sequence[VectorLike[int]]
-    ) -> pyvista.CellArray:
+    def from_irregular_cells(cls: type[CellArray], cells: MatrixLike[int]) -> pyvista.CellArray:
         """Construct a ``CellArray`` from a (n_cells, cell_size) array of cell indices.
 
         Parameters
@@ -861,7 +857,7 @@ def from_irregular_cells(
         offsets = np.cumsum([len(c) for c in cells])
         offsets = np.concatenate([[0], offsets], dtype=pyvista.ID_TYPE)
         connectivity = np.concatenate(cells, dtype=pyvista.ID_TYPE)
-        return cls.from_arrays(offsets, connectivity)
+        return cls.from_arrays(offsets, connectivity)  # type: ignore[arg-type]
 
 
 # The following methods would be much nicer bound to CellArray,
---FILE---
@@ -151,15 +151,15 @@ def _namedtuple(self: ActiveArrayInfo) -> ActiveArrayInfoTuple:
         """Build a namedtuple on the fly to provide legacy support."""
         return ActiveArrayInfoTuple(self.association, self.name)
 
-    def __iter__(self: ActiveArrayInfo) -> Iterator[FieldAssociation | str]:
+    def __iter__(self: ActiveArrayInfo) -> Iterator[FieldAssociation | str | None]:
         """Provide namedtuple-like __iter__."""
         return self._namedtuple.__iter__()
 
     def __repr__(self: ActiveArrayInfo) -> str:
         """Provide namedtuple-like __repr__."""
         return self._namedtuple.__repr__()
 
-    def __getitem__(self: ActiveArrayInfo, item: int) -> FieldAssociation | str:
+    def __getitem__(self: ActiveArrayInfo, item: int) -> FieldAssociation | str | None:
         """Provide namedtuple-like __getitem__."""
         return self._namedtuple.__getitem__(item)
 
@@ -449,7 +449,7 @@ def active_vectors_name(self: Self, name: str | None) -> None:
         """
         self.set_active_vectors(name)
 
-    @property  # type: ignore[explicit-override, override]
+    @property
     def active_scalars_name(self: Self) -> str | None:
         """Return the name of the active scalars.
 
@@ -673,7 +673,7 @@ def active_t_coords(self: Self, t_coords: NumpyArray[float]) -> None:
             'Use `DataSet.active_texture_coordinates` instead.',
             PyVistaDeprecationWarning,
         )
-        self.active_texture_coordinates = t_coords  # type: ignore[assignment]
+        self.active_texture_coordinates = t_coords
 
     def set_active_scalars(
         self: Self,
@@ -2972,7 +2972,7 @@ def active_texture_coordinates(
             Active texture coordinates on the points.
 
         """
-        self.point_data.active_texture_coordinates = texture_coordinates  # type: ignore[assignment]
+        self.point_data.active_texture_coordinates = texture_coordinates
 
     @property
     def is_empty(self) -> bool:  # numpydoc ignore=RT01
---FILE---
@@ -444,7 +444,7 @@ def active_t_coords(self: Self, t_coords: NumpyArray[float]) -> None:
             'Use `DataSetAttributes.active_texture_coordinates` instead.',
             PyVistaDeprecationWarning,
         )
-        self.active_texture_coordinates = t_coords  # type: ignore[assignment]
+        self.active_texture_coordinates = t_coords
 
     @property
     def active_t_coords_name(self: Self) -> str | None:
---FILE---
@@ -208,7 +208,7 @@ def transform(  # type: ignore[misc]  # noqa: PLR0917
         # (creating a new copy would be harmful much more often)
         converted_ints = False
         if not np.issubdtype(self.points.dtype, np.floating):
-            self.points = self.points.astype(np.float32)  # type: ignore[assignment]
+            self.points = self.points.astype(np.float32)
             converted_ints = True
         if transform_all_input_vectors:
             # all vector-shaped data will be transformed
---FILE---
@@ -6948,7 +6948,7 @@ def pack_labels(  # type: ignore[misc]  # noqa: PLR0917
                 result.cell_data[output_scalars] = packed_array
 
             # vtkPackLabels sets active scalars by default, so do the same here
-            result.set_active_scalars(output_scalars, preference=field)
+            result.set_active_scalars(output_scalars, preference=field)  # type: ignore[arg-type]
 
             return result
 
@@ -7788,7 +7788,7 @@ def _preprocess_polydata(poly_in):
                 raise TypeError(msg)
 
             reference_volume = pyvista.ImageData()
-            reference_volume.dimensions = dimensions  # type: ignore[assignment]
+            reference_volume.dimensions = dimensions
             # Dimensions are now fixed, now adjust spacing to match poly data bounds
             # Since we are dealing with voxels as points, we want the bounds of the
             # points to be 1/2 spacing width smaller than the polydata bounds
@@ -7820,8 +7820,7 @@ def _preprocess_polydata(poly_in):
             if background_value == 0
             else np.ones(scalars_shape, dtype=scalars_dtype) * background_value
         )
-        binary_mask['mask'] = scalars
-
+        binary_mask['mask'] = scalars  # type: ignore[assignment]
         # Make sure that we have a clean triangle-strip polydata
         # Note: Poly was partially pre-processed earlier
         poly_ijk = poly_ijk.strip()
---FILE---
@@ -2464,7 +2464,7 @@ def _get_num_components(array_):
         dims_mask, _ = self._validate_dimensional_operation(
             operation_mask=dimensionality,
             operator=operator.add,
-            operation_size=all_pad_sizes[::2] + all_pad_sizes[1::2],  # type: ignore[arg-type]
+            operation_size=all_pad_sizes[::2] + all_pad_sizes[1::2],
         )
         all_pad_sizes = all_pad_sizes * np.repeat(dims_mask, 2)
 
@@ -2818,7 +2818,7 @@ def label_connectivity(
             0,
             0,
             field.value,
-            scalars,  # type: ignore[arg-type]
+            scalars,
         )  # args: (idx, port, connection, field, name)
 
         if extraction_mode == 'all':
@@ -3523,7 +3523,7 @@ def resample(  # type: ignore[misc]
             if dimensions is not None:
                 dimensions_ = np.array(dimensions)
                 dimensions_ = dimensions_ - 1 if processing_cell_scalars else dimensions_
-                reference_image.dimensions = dimensions_  # type: ignore[assignment]
+                reference_image.dimensions = dimensions_
             new_dimensions = np.array(reference_image.dimensions)
 
         # Compute the magnification factors to use with the filter
---FILE---
@@ -1981,7 +1981,7 @@ def compute_normals(  # noqa: PLR0917
         # track original point indices
         if split_vertices:
             self.point_data.set_array(  # type: ignore[attr-defined]
-                np.arange(self.n_points, dtype=pyvista.ID_TYPE),  # type: ignore[attr-defined, arg-type]
+                np.arange(self.n_points, dtype=pyvista.ID_TYPE),  # type: ignore[attr-defined]
                 'pyvistaOriginalPointIds',
             )
 
---FILE---
@@ -195,7 +195,7 @@ def concatenate(self, other, axis, tolerance=0.0):
         # assemble output
         joined = pyvista.StructuredGrid()
         joined.dimensions = list(new_dims)
-        joined.points = new_points.reshape((-1, 3), order='F')  # type: ignore[assignment]
+        joined.points = new_points.reshape((-1, 3), order='F')
         joined.point_data.update(new_point_data)
         joined.cell_data.update(new_cell_data)
 
---FILE---
@@ -327,7 +327,7 @@ def meshgrid(
             out = cast('tuple[NumpyArray[float], NumpyArray[float], NumpyArray[float]]', out)
         return out
 
-    @property  # type: ignore[explicit-override, override]
+    @property  # type: ignore[override]
     def points(self: Self) -> NumpyArray[float]:
         """Return a copy of the points as an ``(n, 3)`` numpy array.
 
@@ -629,7 +629,7 @@ class ImageData(Grid, ImageDataFilters, _vtk.vtkImageData):
     def __init__(  # noqa: PLR0917
         self: Self,
         uinput: ImageData | str | Path | None = None,
-        dimensions: VectorLike[float] | None = None,
+        dimensions: VectorLike[int] | None = None,
         spacing: VectorLike[float] = (1.0, 1.0, 1.0),
         origin: VectorLike[float] = (0.0, 0.0, 0.0),
         deep: bool = False,  # noqa: FBT001, FBT002
@@ -662,13 +662,13 @@ def __init__(  # noqa: PLR0917
                 raise TypeError(msg)
         else:
             if dimensions is not None:
-                self.dimensions = dimensions  # type: ignore[assignment]
-            self.origin = origin  # type: ignore[assignment]
-            self.spacing = spacing  # type: ignore[assignment]
+                self.dimensions = dimensions
+            self.origin = origin
+            self.spacing = spacing
             if direction_matrix is not None:
-                self.direction_matrix = direction_matrix  # type: ignore[assignment]
+                self.direction_matrix = direction_matrix
             if offset is not None:
-                self.offset = offset  # type: ignore[assignment]
+                self.offset = offset
 
     def __repr__(self: Self) -> str:
         """Return the default representation."""
@@ -678,7 +678,7 @@ def __str__(self: Self) -> str:
         """Return the default str representation."""
         return DataSet.__str__(self)
 
-    @property  # type: ignore[explicit-override, override]
+    @property  # type: ignore[override]
     def points(self: Self) -> NumpyArray[float]:
         """Build a copy of the implicitly defined points as a numpy array.
 
@@ -1095,9 +1095,9 @@ def index_to_physical_matrix(
                 'Shear is not supported when setting `ImageData` `index_to_physical_matrix`.'
             )
 
-        self.origin = T  # type: ignore[assignment]
+        self.origin = T
         self.direction_matrix = R * N
-        self.spacing = S  # type: ignore[assignment]
+        self.spacing = S
 
     @property
     def physical_to_index_matrix(self: Self) -> NumpyArray[float]:
---FILE---
@@ -213,7 +213,7 @@ def points_to_double(self) -> _PointSet:
 
         """
         if self.points.dtype != np.double:
-            self.points = self.points.astype(np.double)  # type: ignore[assignment]
+            self.points = self.points.astype(np.double)
         return self
 
     # todo: `transform_all_input_vectors` is not handled when modifying inplace
@@ -258,7 +258,7 @@ def translate(
 
         """
         if inplace:
-            self.points += np.asarray(xyz)  # type: ignore[misc]
+            self.points += np.asarray(xyz)
             return self
         return pyvista.DataObjectFilters.translate(
             self,
@@ -413,22 +413,22 @@ def cast_to_unstructured_grid(self) -> pyvista.UnstructuredGrid:
         return self.cast_to_polydata(deep=False).cast_to_unstructured_grid()
 
     @wraps(DataSet.plot)  # type: ignore[has-type]
-    def plot(self, *args, **kwargs):  # numpydoc ignore=RT01
+    def plot(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
         """Cast to PolyData and plot."""
         pdata = self.cast_to_polydata(deep=False)
         kwargs.setdefault('style', 'points')
         return pdata.plot(*args, **kwargs)
 
-    @wraps(PolyDataFilters.threshold)
-    def threshold(self, *args, **kwargs):  # numpydoc ignore=RT01
+    @wraps(PolyDataFilters.threshold)  # type: ignore[has-type]
+    def threshold(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
         Need this because cell-wise operations fail for PointSets.
         """
         return self.cast_to_polydata(deep=False).threshold(*args, **kwargs).cast_to_pointset()
 
-    @wraps(PolyDataFilters.threshold_percent)
-    def threshold_percent(self, *args, **kwargs):  # numpydoc ignore=RT01
+    @wraps(PolyDataFilters.threshold_percent)  # type:ignore[has-type]
+    def threshold_percent(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
         Need this because cell-wise operations fail for PointSets.
@@ -438,16 +438,16 @@ def threshold_percent(self, *args, **kwargs):  # numpydoc ignore=RT01
         )
 
     @wraps(PolyDataFilters.explode)
-    def explode(self, *args, **kwargs):  # numpydoc ignore=RT01
+    def explode(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
         """Cast to PolyData and explode.
 
         The explode filter relies on cells.
 
         """
         return self.cast_to_polydata(deep=False).explode(*args, **kwargs).cast_to_pointset()
 
-    @wraps(PolyDataFilters.delaunay_3d)
-    def delaunay_3d(self, *args, **kwargs):  # numpydoc ignore=RT01
+    @wraps(PolyDataFilters.delaunay_3d)  # type: ignore[has-type]
+    def delaunay_3d(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
         """Cast to PolyData and run delaunay_3d."""
         return self.cast_to_polydata(deep=False).delaunay_3d(*args, **kwargs)
 
@@ -2602,7 +2602,7 @@ def __init__(self, uinput=None, y=None, z=None, *args, deep: bool = False, **kwa
         ):
             self._from_arrays(uinput, y, z, **kwargs)
         elif isinstance(uinput, np.ndarray) and y is None and z is None:
-            self.points = uinput  # type: ignore[assignment]
+            self.points = uinput
         elif uinput is None:
             # do nothing, initialize as empty structured grid
             pass
@@ -2924,7 +2924,7 @@ def cast_to_explicit_structured_grid(self) -> ExplicitStructuredGrid:
             for key in s1:
                 grid.cell_data.pop(key, None)
 
-        return grid  # type: ignore[return-value]
+        return grid
 
     def _reshape_point_array(self, array: NumpyArray[float]) -> NumpyArray[float]:
         """Reshape point data to a 3-D matrix."""
@@ -3113,7 +3113,7 @@ def _from_cells_points(
             raise ValueError(msg)
 
         else:
-            n_cells = np.prod([n - 1 for n in dims])
+            n_cells = np.prod([n - 1 for n in dims])  # type: ignore[arg-type]
 
         if isinstance(cells, dict):
             celltypes = list(cells)
---FILE---
@@ -202,7 +202,7 @@ def voxelize(  # noqa: PLR0917
         # Normalise cells to unit size
         ugrid_norm = ugrid.copy()
         surface_norm = surface.copy()
-        ugrid_norm.points /= np.array(density)  # type: ignore[misc]
+        ugrid_norm.points /= np.array(density)
         surface_norm.points /= np.array(density)
         # Select cells if they're within one unit of the surface
         ugrid_norm = ugrid_norm.compute_implicit_distance(surface_norm)
---FILE---
@@ -815,7 +815,7 @@ def read_keywords(filename: str | Path, other_keywords: Sequence[str]) -> dict[s
         grid.hide_cells(~active, inplace=True)  # type: ignore[arg-type]
 
     # Store unused keywords in user dict
-    grid.user_dict = {k: v for k, v in keywords.items() if k not in property_keywords}  # type: ignore[assignment]
+    grid.user_dict = {k: v for k, v in keywords.items() if k not in property_keywords}
 
     return grid
 
---FILE---
@@ -308,7 +308,7 @@ def CylinderStructured(  # noqa: PLR0917
     grid.dimensions = [nr, theta_resolution + 1, z_resolution]
 
     # Center at origin
-    grid.points -= np.array(grid.center)  # type: ignore[misc]
+    grid.points -= np.array(grid.center)
 
     # rotate initially to face +X direction
     grid.rotate_y(90, inplace=True)
@@ -387,7 +387,7 @@ def Arrow(  # noqa: PLR0917
     if scale == 'auto':
         scale = float(np.linalg.norm(direction))
     if isinstance(scale, (float, int)):
-        surf.points *= scale  # type: ignore[misc]
+        surf.points *= scale
     elif scale is not None:
         msg = "Scale must be either float, int or 'auto'."  # type: ignore[unreachable]
         raise TypeError(msg)
@@ -2297,7 +2297,7 @@ def PlatonicSolid(
     solid.cell_data['FaceIndex'] = cell_data
     # scale and translate
     solid.scale(radius, inplace=True)
-    solid.points += np.asanyarray(center) - solid.center  # type: ignore[misc]
+    solid.points += np.asanyarray(center) - solid.center
     return solid
 
 
---FILE---
@@ -85,7 +85,7 @@ def translate(
 
     surf.transform(trans, inplace=True)
     if not np.allclose(center, [0.0, 0.0, 0.0]):
-        surf.points += np.array(center, dtype=surf.points.dtype)  # type: ignore[misc]
+        surf.points += np.array(center, dtype=surf.points.dtype)
 
 
 if _vtk.vtk_version_info < (9, 3):
@@ -142,8 +142,8 @@ def __init__(  # noqa: PLR0917
         ) -> None:
             """Initialize the capsule source class."""
             super().__init__()
-            self.center = center  # type: ignore[assignment]
-            self.direction = direction  # type: ignore[assignment]
+            self.center = center
+            self.direction = direction
             self.radius = radius
             self.cylinder_length = cylinder_length
             self.theta_resolution = theta_resolution
@@ -368,8 +368,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the cone source class."""
         super().__init__()
-        self.center = center  # type: ignore[assignment]
-        self.direction = direction  # type: ignore[assignment]
+        self.center = center
+        self.direction = direction
         self.height = height
         self.capping = capping
         if angle is not None and radius is not None:
@@ -647,8 +647,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the cylinder source class."""
         super().__init__()
-        self.center = center  # type: ignore[assignment]
-        self.direction = direction  # type: ignore[assignment]
+        self.center = center
+        self.direction = direction
         self.radius = radius
         self.height = height
         self.resolution = resolution
@@ -862,7 +862,7 @@ def __init__(self: MultipleLinesSource, points: MatrixLike[float] | None = None)
         if points is None:
             points = [[-0.5, 0.0, 0.0], [0.5, 0.0, 0.0]]
         super().__init__()
-        self.points = points  # type: ignore[assignment]
+        self.points = points
 
     @property
     def points(self: MultipleLinesSource) -> NumpyArray[float]:
@@ -979,8 +979,8 @@ def __init__(  # noqa: PLR0917
         # Set params
         self.string = '' if string is None else string
         self._process_empty_string = process_empty_string
-        self.center = center  # type: ignore[assignment]
-        self.normal = normal  # type: ignore[assignment]
+        self.center = center
+        self.normal = normal
         self._height = height
         self._width = width
         self._depth = depth
@@ -1132,7 +1132,7 @@ def update(self: Text3DSource) -> None:
             # become uninitialized (+/- VTK_DOUBLE_MAX) if set to empty a second time
             if is_empty_string and self.process_empty_string:
                 # Add a single point to 'fix' the bounds
-                self._output.points = (0.0, 0.0, 0.0)  # type: ignore[assignment]
+                self._output.points = (0.0, 0.0, 0.0)
 
             self._transform_output()
             self._modified = False
@@ -1270,9 +1270,9 @@ def __init__(  # noqa: PLR0917
         """Initialize the cube source class."""
         super().__init__()
         if bounds is not None:
-            self.bounds = bounds  # type: ignore[assignment]
+            self.bounds = bounds
         else:
-            self.center = center  # type: ignore[assignment]
+            self.center = center
             self.x_length = x_length
             self.y_length = y_length
             self.z_length = z_length
@@ -1494,7 +1494,7 @@ def __init__(  # noqa: PLR0917
         """Initialize the disc source class."""
         super().__init__()
         if center is not None:
-            self.center = center  # type: ignore[assignment]
+            self.center = center
         self.inner = inner
         self.outer = outer
         self.r_res = r_res
@@ -1670,8 +1670,8 @@ def __init__(
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.pointa = pointa  # type: ignore[assignment]
-        self.pointb = pointb  # type: ignore[assignment]
+        self.pointa = pointa
+        self.pointb = pointb
         self.resolution = resolution
 
     @property
@@ -1838,7 +1838,7 @@ def __init__(  # noqa: PLR0917
         super().__init__()
         self.radius = radius
         if center is not None:  # pragma: no cover
-            self.center = center  # type: ignore[assignment]
+            self.center = center
         self.theta_resolution = theta_resolution
         self.phi_resolution = phi_resolution
         self.start_theta = start_theta
@@ -2106,9 +2106,9 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the polygon source class."""
         super().__init__()
-        self.center = center  # type: ignore[assignment]
+        self.center = center
         self.radius = radius
-        self.normal = normal  # type: ignore[assignment]
+        self.normal = normal
         self.n_sides = n_sides
         self.fill = fill
 
@@ -2398,10 +2398,10 @@ def __init__(  # noqa: PLR0917
         super().__init__()
         self.i_resolution = i_resolution
         self.j_resolution = j_resolution
-        self.center = center  # type: ignore[assignment]
-        self.origin = origin  # type: ignore[assignment]
-        self.point_a = point_a  # type: ignore[assignment]
-        self.point_b = point_b  # type: ignore[assignment]
+        self.center = center
+        self.origin = origin
+        self.point_a = point_a
+        self.point_b = point_b
 
     @property
     def i_resolution(self: PlaneSource) -> int:
@@ -2801,7 +2801,7 @@ def __init__(
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.bounds = bounds  # type: ignore[assignment]
+        self.bounds = bounds
         self.level = level
         self.quads = quads
 
@@ -2942,8 +2942,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.center = center  # type: ignore[assignment]
-        self.scale = scale  # type: ignore[assignment]
+        self.center = center
+        self.scale = scale
         self.size = size
         self.theta_roundness = theta_roundness
         self.phi_roundness = phi_roundness
@@ -3302,12 +3302,12 @@ def __init__(
         self._tip_datasets_normalized = [pyvista.PolyData() for _ in range(3)]
 
         # Set geometry-dependent params
-        self.shaft_type = shaft_type  # type: ignore[assignment]
+        self.shaft_type = shaft_type
         self.shaft_radius = shaft_radius
-        self.shaft_length = shaft_length  # type: ignore[assignment]
-        self.tip_type = tip_type  # type: ignore[assignment]
+        self.shaft_length = shaft_length
+        self.tip_type = tip_type
         self.tip_radius = tip_radius
-        self.tip_length = tip_length  # type: ignore[assignment]
+        self.tip_length = tip_length
 
         # Set flags
         self._symmetric = symmetric
@@ -3760,7 +3760,7 @@ def _normalize_part(part: PolyData) -> PolyData:
         """Scale and translate part to have origin-centered bounding box with edge length one."""
         # Center points at origin
         # mypy ignore since pyvista_ndarray is not compatible with np.ndarray, see GH#5434
-        part.points -= part.center  # type: ignore[misc]
+        part.points -= part.center
 
         # Scale so bounding box edges have length one
         bnds = part.bounds
@@ -3862,10 +3862,10 @@ def __init__(
         self.sources = tuple(pyvista.PlaneSource() for _ in range(3))
 
         # Init properties
-        self.bounds = bounds  # type: ignore[assignment]
-        self.resolution = resolution  # type: ignore[assignment]
-        self.normal_sign = normal_sign  # type: ignore[assignment]
-        self.names = names  # type: ignore[assignment]
+        self.bounds = bounds
+        self.resolution = resolution
+        self.normal_sign = normal_sign
+        self.names = names
 
     @property
     def normal_sign(
@@ -3930,7 +3930,7 @@ def bounds(self: OrthogonalPlanesSource) -> BoundsTuple:  # numpydoc ignore=RT01
         return self._bounds
 
     @bounds.setter
-    def bounds(self: OrthogonalPlanesSource, bounds: BoundsTuple) -> None:
+    def bounds(self: OrthogonalPlanesSource, bounds: VectorLike[float]) -> None:
         bounds_tuple = _validation.validate_array(
             bounds, dtype_out=float, must_have_length=6, to_tuple=True, name='bounds'
         )
---FILE---
@@ -306,7 +306,7 @@ def __init__(self, path) -> None:
         else:
             # edge case where some class customization is needed on instantiation
             self._reader = self._class_reader()
-        self._filename = None
+        self._filename: str | None = None
         self._progress_bar = False
         self._progress_msg = None
         self.__directory = None
@@ -2613,7 +2613,7 @@ def __init__(self, path):
         super().__init__(path)
 
     @wraps(BaseReader.read)
-    def read(self):
+    def read(self):  # type: ignore[override]
         """Wrap the base reader to handle the vtk 9.1 --> 9.2 change."""
         try:
             with pyvista.VtkErrorCatcher(raise_errors=True):
@@ -2685,11 +2685,11 @@ def Update(self) -> None:
         for i, frame in enumerate(ImageSequence.Iterator(img)):
             self._current_frame = i
             data = np.array(frame.convert('RGB').getdata(), dtype=np.uint8)
-            self._data_object.point_data.set_array(data, f'frame{i}')  # type: ignore[union-attr]
+            self._data_object.point_data.set_array(data, f'frame{i}')
             self.UpdateObservers(6)
 
-        if 'frame0' in self._data_object.point_data:  # type: ignore[union-attr]
-            self._data_object.point_data.active_scalars_name = 'frame0'  # type: ignore[union-attr]
+        if 'frame0' in self._data_object.point_data:
+            self._data_object.point_data.active_scalars_name = 'frame0'
 
         img.close()
 
---FILE---
@@ -255,7 +255,7 @@ def __init__(
     ) -> None:
         super().__init__()
         self.multiply_mode = multiply_mode
-        self.point = point  # type: ignore[assignment]
+        self.point = point
         self.check_finite = True
         if trans is not None:
             if isinstance(trans, Sequence):
@@ -266,7 +266,7 @@ def __init__(
                     # Init from sequence of transformations
                     [self.compose(t) for t in trans]
             else:
-                self.matrix = trans  # type: ignore[assignment]
+                self.matrix = trans
 
     def __add__(self: Transform, other: VectorLike[float]) -> Transform:
         """:meth:`translate` this transform using post-multiply semantics."""
---FILE---
@@ -508,20 +508,20 @@ def plot_datasets(dataset_type=None):
     points = pyvista.PolyData([[1.0, 2.0, 2.0], [2.0, 2.0, 2.0]])
 
     line = pyvista.Line()
-    line.points += np.array((2, 0, 0))  # type: ignore[misc]
+    line.points += np.array((2, 0, 0))
     line.clear_data()
 
     tri = pyvista.Triangle()
-    tri.points += np.array([0, 1, 0])  # type: ignore[misc]
+    tri.points += np.array([0, 1, 0])
     circ = pyvista.Circle()
-    circ.points += np.array([1.5, 1.5, 0])  # type: ignore[misc]
+    circ.points += np.array([1.5, 1.5, 0])
 
     poly = tri + circ
 
     ###########################################################################
     # unstructuredgrid
     pyr = pyvista.Pyramid()
-    pyr.points *= 0.7  # type: ignore[misc]
+    pyr.points *= 0.7
     cube = pyvista.Cube(center=(2, 0, 0))
     ugrid = circ + pyr + cube + tri
 
@@ -552,7 +552,7 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'ImageData']:
         pl.add_mesh(image)
         pl.add_mesh(image.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
 
     # RectilinearGrid
     if dataset_type is None:
@@ -561,7 +561,7 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'RectilinearGrid']:
         pl.add_mesh(rec_grid)
         pl.add_mesh(rec_grid.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
 
     # StructuredGrid
     if dataset_type is None:
@@ -570,6 +570,6 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'StructuredGrid']:
         pl.add_mesh(struct_grid)
         pl.add_mesh(struct_grid.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
 
     pl.show()
---FILE---
@@ -314,7 +314,7 @@ def plot_logo(  # noqa: PLR0917
 
     # finalize plot and show it
     plotter.set_background(kwargs.pop('background', 'white'))
-    plotter.camera_position = 'xy'  # type: ignore[assignment]
+    plotter.camera_position = 'xy'
     if 'zoom' in kwargs:
         plotter.camera.zoom(kwargs.pop('zoom'))
 
---FILE---
@@ -50,7 +50,7 @@ def _sphere_with_texture_map(radius=1.0, lat_resolution=50, lon_resolution=100):
     texture_coords = np.empty((sphere.n_points, 2))
     texture_coords[:, 0] = phi.ravel('F') / phi.max()
     texture_coords[:, 1] = theta[::-1, :].ravel('F') / theta.max()
-    sphere.active_texture_coordinates = texture_coords  # type: ignore[assignment]
+    sphere.active_texture_coordinates = texture_coords
     return sphere.extract_surface(pass_pointid=False, pass_cellid=False)
 
 
@@ -471,7 +471,7 @@ def load_saturn_rings(inner=0.25, outer=0.5, c_res=6):  # pragma: no cover
     radius = np.sqrt(disc.points[:, 0] ** 2 + disc.points[:, 1] ** 2)
     texture_coordinates[:, 0] = (radius - inner) / (outer - inner)
     texture_coordinates[:, 1] = 0.0
-    disc.active_texture_coordinates = texture_coordinates  # type: ignore[assignment]
+    disc.active_texture_coordinates = texture_coordinates
     return disc
 
 
---FILE---
@@ -1238,7 +1238,7 @@ def plot(self, **kwargs) -> None:
             cubemap = examples.download_sky_box_cube_map()
             pl.set_environment_texture(cubemap)
 
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
         pl.show(before_close_callback=before_close_callback)
 
     def copy(self) -> Property:
---FILE---
@@ -201,9 +201,9 @@ def __init__(  # noqa: PLR0917
         self._main_actor = actor
         self._selected_actor: pyvista.Actor | None = None
         self._init_position = None
-        self._mouse_move_observer = None
-        self._left_press_observer = None
-        self._left_release_observer = None
+        self._mouse_move_observer: int | None = None
+        self._left_press_observer: int | None = None
+        self._left_release_observer: int | None = None
 
         if self._main_actor.user_matrix is None:
             self._main_actor.user_matrix = np.eye(4)
---FILE---
@@ -158,11 +158,11 @@ def _get_tuple(actor_or_actors):
         self.label_size = label_size
         self.label_position = label_position
 
-        self.position = position  # type: ignore[assignment]
-        self.orientation = orientation  # type: ignore[assignment]
+        self.position = position
+        self.orientation = orientation
         self.scale = scale  # type: ignore[assignment]
-        self.origin = origin  # type: ignore[assignment]
-        self.user_matrix = user_matrix  # type: ignore[assignment]
+        self.origin = origin
+        self.user_matrix = user_matrix
 
         self._name = name  # type: ignore[assignment]
 
@@ -183,7 +183,7 @@ def _post_set_update(self):
             if isinstance(part, (Prop3D, _Prop3DMixin)) and not np.array_equal(
                 part.user_matrix, new_matrix
             ):
-                part.user_matrix = new_matrix  # type: ignore[method-assign]
+                part.user_matrix = new_matrix
 
     def _get_bounds(self) -> BoundsTuple:  # numpydoc ignore=RT01
         return BoundsTuple(*self.GetBounds())
@@ -1586,7 +1586,7 @@ def __init__(
         self.opacity = opacity  # type: ignore[assignment]
         self.label_mode = label_mode
         self.label_offset = label_offset
-        self.label_edge = label_edge  # type: ignore[assignment]
+        self.label_edge = label_edge
 
         # Set default properties
         for actor in self._plane_actors:
@@ -1872,7 +1872,7 @@ def label_offset(self) -> float:  # numpydoc ignore=RT01
         return self._label_offset
 
     @label_offset.setter
-    def label_offset(self, offset: int):
+    def label_offset(self, offset: float):
         self._label_offset = _validation.validate_number(offset, dtype_out=float)
         self._update_label_positions()
 
---FILE---
@@ -789,7 +789,7 @@ def apply_cmap(
         if flip:
             values = values[::-1]
 
-        self.values = values  # type: ignore[assignment]
+        self.values = values
         self._values_manual = False
 
         # reapply the opacity
---FILE---
@@ -312,7 +312,7 @@ def pick_click_position(self):
         if self.click_position is None:  # type: ignore[attr-defined]
             self.store_click_position()  # type: ignore[attr-defined]
         renderer = self.iren.get_poked_renderer()  # type: ignore[attr-defined]
-        self.iren.picker.Pick(self.click_position[0], self.click_position[1], 0, renderer)  # type: ignore[attr-defined, index]
+        self.iren.picker.Pick(self.click_position[0], self.click_position[1], 0, renderer)  # type: ignore[attr-defined]
         return self.iren.picker.GetPickPosition()  # type: ignore[attr-defined]
 
     def pick_mouse_position(self):
@@ -327,7 +327,7 @@ def pick_mouse_position(self):
         if self.mouse_position is None:  # type: ignore[attr-defined]
             self.store_mouse_position()  # type: ignore[attr-defined]
         renderer = self.iren.get_poked_renderer()  # type: ignore[attr-defined]
-        self.iren.picker.Pick(self.mouse_position[0], self.mouse_position[1], 0, renderer)  # type: ignore[attr-defined, index]
+        self.iren.picker.Pick(self.mouse_position[0], self.mouse_position[1], 0, renderer)  # type: ignore[attr-defined]
         return self.iren.picker.GetPickPosition()  # type: ignore[attr-defined]
 
     def _init_click_picking_callback(self, *, left_clicking=False):
@@ -342,7 +342,7 @@ def _init_click_picking_callback(self, *, left_clicking=False):
                 partial(try_callback, _launch_pick_event),
             )
 
-    def disable_picking(self):
+    def disable_picking(self) -> None:
         """Disable any active picking and remove observers.
 
         Examples
@@ -756,7 +756,7 @@ def picked_block_index(self):  # numpydoc ignore=RT01
         return self._picked_block_index
 
     @wraps(PickingInterface.disable_picking)
-    def disable_picking(self):
+    def disable_picking(self) -> None:  # type: ignore[override]
         """Disable picking."""
         super().disable_picking()
         # remove any picking text
---FILE---
@@ -102,7 +102,6 @@
     from pyvista import DataSet
     from pyvista import LookupTable
     from pyvista import MultiBlock
-    from pyvista import PolyData
     from pyvista import pyvista_ndarray
     from pyvista.core._typing_core import BoundsTuple
     from pyvista.core._typing_core import MatrixLike
@@ -515,7 +514,7 @@ def import_gltf(self, filename: str | Path, set_camera: bool = True) -> None:  #
 
         # set camera position to a three.js viewing perspective
         if set_camera:
-            self.camera_position = 'xy'  # type: ignore[assignment]
+            self.camera_position = 'xy'
 
     def import_vrml(self, filename: str | Path) -> None:
         """Import a VRML file into the plotter.
@@ -1976,7 +1975,7 @@ def window_size_context(
             return
         size_before = self.window_size
         if window_size is not None:
-            self.window_size = window_size  # type: ignore[assignment]
+            self.window_size = window_size
         try:
             yield self
         finally:
@@ -3750,7 +3749,7 @@ def add_mesh(  # noqa: PLR0917
                 silhouette_actor = self.add_silhouette(algo or mesh, **silhouette)
             else:
                 silhouette_actor = self.add_silhouette(algo or mesh)
-            silhouette_actor.user_matrix = user_matrix  # type: ignore[assignment]
+            silhouette_actor.user_matrix = user_matrix
 
         scalar_bar_args = cast('ScalarBarArgs', scalar_bar_args)
         # Try to plot something if no preference given
@@ -3822,7 +3821,6 @@ def add_mesh(  # noqa: PLR0917
                 msg = 'RGB array must be n_points/n_cells by 3/4 in shape.'
                 raise ValueError(msg)
 
-        mesh = cast('DataSet | PolyData', mesh)
         if algo is None and not self.theme.allow_empty_mesh and not mesh.n_points:
             # Algorithms may initialize with an empty mesh
             msg = (
@@ -3839,7 +3837,7 @@ def add_mesh(  # noqa: PLR0917
         set_algorithm_input(self.mapper, algo or mesh)
 
         actor = Actor(mapper=self.mapper)
-        actor.user_matrix = user_matrix  # type: ignore[assignment]
+        actor.user_matrix = user_matrix
 
         if texture is not None:
             if isinstance(texture, np.ndarray):
@@ -4386,13 +4384,13 @@ def add_volume(  # noqa: PLR0917
         # Convert the VTK data object to a pyvista wrapped object if necessary
         if not is_pyvista_dataset(volume):
             if isinstance(volume, np.ndarray):
-                volume = cast('pyvista.ImageData', wrap(cast('NumpyArray[float]', volume)))
+                volume = cast('pyvista.ImageData', wrap(volume))
                 if resolution is None:
                     resolution = [1, 1, 1]
                 elif len(resolution) != 3:
                     msg = 'Invalid resolution dimensions.'
                     raise ValueError(msg)
-                volume.spacing = resolution  # type: ignore[assignment]
+                volume.spacing = resolution
             _validation.check_instance(
                 volume, (pyvista.DataSet, pyvista.MultiBlock), name='volume'
             )
@@ -4603,7 +4601,7 @@ def add_volume(  # noqa: PLR0917
 
         self.volume = Volume()
         self.volume.mapper = self.mapper
-        self.volume.user_matrix = user_matrix  # type: ignore[assignment]
+        self.volume.user_matrix = user_matrix
 
         self.volume.prop = VolumeProperty(
             lookup_table=self.mapper.lookup_table,
@@ -4763,7 +4761,7 @@ def update_scalar_bar_range(
             if not hasattr(self, 'mapper'):
                 msg = 'This plotter does not have an active mapper.'
                 raise AttributeError(msg)
-            self.mapper.scalar_range = clim  # type: ignore[assignment]
+            self.mapper.scalar_range = clim
             return
 
         try:
@@ -5532,7 +5530,7 @@ def get_image_depth(
             self._image_depth_null = np.logical_or(zval < -far, np.isclose(zval, -far))
 
         if fill_value is not None:
-            zval[self._image_depth_null] = fill_value  # type:ignore[index]
+            zval[self._image_depth_null] = fill_value
 
         return zval
 
---FILE---
@@ -584,9 +584,9 @@ def scale(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         return self._prop3d.scale
 
     @scale.setter
-    @wraps(Prop3D.scale.fset)
+    @wraps(Prop3D.scale.fset)  # type: ignore[attr-defined]
     def scale(self, scale: VectorLike[float]) -> None:
-        self._prop3d.scale = scale  # type: ignore[assignment]
+        self._prop3d.scale = scale
         self._post_set_update()
 
     @property
@@ -596,9 +596,9 @@ def position(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         return self._prop3d.position
 
     @position.setter
-    @wraps(Prop3D.position.fset)
+    @wraps(Prop3D.position.fset)  # type: ignore[attr-defined]
     def position(self, position: VectorLike[float]) -> None:
-        self._prop3d.position = position  # type: ignore[assignment]
+        self._prop3d.position = position
         self._post_set_update()
 
     @property
@@ -608,9 +608,9 @@ def orientation(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         return self._prop3d.orientation
 
     @orientation.setter
-    @wraps(Prop3D.orientation.fset)
+    @wraps(Prop3D.orientation.fset)  # type: ignore[attr-defined]
     def orientation(self, orientation: VectorLike[float]) -> None:
-        self._prop3d.orientation = orientation  # type: ignore[assignment]
+        self._prop3d.orientation = orientation
         self._post_set_update()
 
     @property
@@ -620,9 +620,9 @@ def origin(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         return self._prop3d.origin
 
     @origin.setter
-    @wraps(Prop3D.origin.fset)
+    @wraps(Prop3D.origin.fset)  # type: ignore[attr-defined]
     def origin(self, origin: VectorLike[float]) -> None:
-        self._prop3d.origin = origin  # type: ignore[assignment]
+        self._prop3d.origin = origin
         self._post_set_update()
 
     @property
@@ -632,9 +632,9 @@ def user_matrix(self) -> NumpyArray[float]:  # numpydoc ignore=RT01
         return self._prop3d.user_matrix
 
     @user_matrix.setter
-    @wraps(Prop3D.user_matrix.fset)
+    @wraps(Prop3D.user_matrix.fset)  # type: ignore[attr-defined]
     def user_matrix(self, matrix: TransformLike) -> None:
-        self._prop3d.user_matrix = matrix  # type: ignore[assignment]
+        self._prop3d.user_matrix = matrix
         self._post_set_update()
 
     @property
---FILE---
@@ -527,7 +527,7 @@ def _toggle_chart_interaction(self, mouse_pos):
         # Loop over all renderers to see whether any charts need to be made interactive
         interactive_scene = None
         for renderer in self._plotter.renderers:
-            if interactive_scene is None and renderer.IsInViewport(*mouse_pos):  # type: ignore[redundant-expr]
+            if interactive_scene is None and renderer.IsInViewport(*mouse_pos):
                 # No interactive charts yet and mouse is within this renderer's viewport,
                 # so collect all charts indicated by the mouse (typically only one, except
                 # when there are overlapping charts).
---FILE---
@@ -179,7 +179,7 @@ def normalize(poly):
     # This is needed for asymmetric shapes (like a line) because otherwise the legend actor
     # will do its own scaling and skew the shape
     rect = normalize(pyvista.Rectangle())
-    legendface.points = np.append(legendface.points, rect.points, axis=0)  # type: ignore[assignment]
+    legendface.points = np.append(legendface.points, rect.points, axis=0)
     return legendface
 
 
@@ -515,7 +515,7 @@ def camera(self):  # numpydoc ignore=RT01
     @camera.setter
     def camera(self, source) -> None:
         self._camera = source
-        self.SetActiveCamera(self._camera)  # type: ignore[arg-type]
+        self.SetActiveCamera(self._camera)
         self.camera_position = CameraPosition(
             scale_point(source, source.position, invert=True),
             scale_point(source, source.focal_point, invert=True),
@@ -780,7 +780,7 @@ def add_border(self, color='white', width=2.0):
         lines = np.array([[2, 0, 1], [2, 1, 2], [2, 2, 3], [2, 3, 0]]).ravel()
 
         poly = pyvista.PolyData()
-        poly.points = points  # type: ignore[assignment]
+        poly.points = points
         poly.lines = lines
 
         coordinate = _vtk.vtkCoordinate()
---FILE---
@@ -402,16 +402,16 @@ def __init__(
         *,
         size: int = 50,
         prop: pyvista.Property | None = None,
-        name: str | None = None,
+        name: str = 'Label',
     ):
         Text.__init__(self, text=text, prop=prop)
         self.GetPositionCoordinate().SetCoordinateSystemToWorld()
         self.SetTextScaleModeToNone()  # Use font size to control size of text
-        self._name = name  # type: ignore[assignment]
+        self._name = name
 
         _Prop3DMixin.__init__(self)
-        self.relative_position = relative_position  # type: ignore[assignment]
-        self.position = position  # type: ignore[assignment]
+        self.relative_position = relative_position
+        self.position = position
         self.size = size
 
     @property
---FILE---
@@ -155,7 +155,7 @@ class _ForceSlots(type):
     """Metaclass to force classes and subclasses to have __slots__."""
 
     @classmethod
-    def __prepare__(cls, name, bases, **kwargs):
+    def __prepare__(cls, name, bases, **kwargs):  # type: ignore[override]
         super_prepared = super().__prepare__(cls, name, bases, **kwargs)  # type: ignore[arg-type, call-arg, misc]
         super_prepared['__slots__'] = ()
         return super_prepared
@@ -1368,9 +1368,9 @@ def __init__(self):
         self._classic.name = 'classic'
         self._classic.slider_length = 0.02
         self._classic.slider_width = 0.04
-        self._classic.slider_color = 'gray'  # type: ignore[assignment]
+        self._classic.slider_color = 'gray'
         self._classic.tube_width = 0.005
-        self._classic.tube_color = 'white'  # type: ignore[assignment]
+        self._classic.tube_color = 'white'
         self._classic.cap_opacity = 1
         self._classic.cap_length = 0.01
         self._classic.cap_width = 0.02
@@ -1379,9 +1379,9 @@ def __init__(self):
         self._modern.name = 'modern'
         self._modern.slider_length = 0.02
         self._modern.slider_width = 0.04
-        self._modern.slider_color = (110, 113, 117)  # type: ignore[assignment]
+        self._modern.slider_color = (110, 113, 117)
         self._modern.tube_width = 0.04
-        self._modern.tube_color = (178, 179, 181)  # type: ignore[assignment]
+        self._modern.tube_color = (178, 179, 181)
         self._modern.cap_opacity = 0
         self._modern.cap_length = 0.01
         self._modern.cap_width = 0.02
@@ -3326,16 +3326,16 @@ def __init__(self):
         """Initialize the theme."""
         super().__init__()
         self.name = 'dark'
-        self.background = 'black'  # type: ignore[assignment]
+        self.background = 'black'
         self.cmap = 'viridis'
-        self.font.color = 'white'  # type: ignore[assignment]
+        self.font.color = 'white'
         self.show_edges = False
-        self.color = 'lightblue'  # type: ignore[assignment]
-        self.outline_color = 'white'  # type: ignore[assignment]
-        self.edge_color = 'white'  # type: ignore[assignment]
-        self.axes.x_color = 'tomato'  # type: ignore[assignment]
-        self.axes.y_color = 'seagreen'  # type: ignore[assignment]
-        self.axes.z_color = 'blue'  # type: ignore[assignment]
+        self.color = 'lightblue'
+        self.outline_color = 'white'
+        self.edge_color = 'white'
+        self.axes.x_color = 'tomato'
+        self.axes.y_color = 'seagreen'
+        self.axes.z_color = 'blue'
 
 
 class ParaViewTheme(Theme):
@@ -3359,18 +3359,18 @@ def __init__(self):
         """Initialize theme."""
         super().__init__()
         self.name = 'paraview'
-        self.background = 'paraview'  # type: ignore[assignment]
+        self.background = 'paraview'
         self.cmap = 'coolwarm'
         self.font.family = 'arial'
         self.font.label_size = 16
-        self.font.color = 'white'  # type: ignore[assignment]
+        self.font.color = 'white'
         self.show_edges = False
-        self.color = 'white'  # type: ignore[assignment]
-        self.outline_color = 'white'  # type: ignore[assignment]
-        self.edge_color = 'black'  # type: ignore[assignment]
-        self.axes.x_color = 'tomato'  # type: ignore[assignment]
-        self.axes.y_color = 'gold'  # type: ignore[assignment]
-        self.axes.z_color = 'green'  # type: ignore[assignment]
+        self.color = 'white'
+        self.outline_color = 'white'
+        self.edge_color = 'black'
+        self.axes.x_color = 'tomato'
+        self.axes.y_color = 'gold'
+        self.axes.z_color = 'green'
 
 
 class DocumentTheme(Theme):
@@ -3404,19 +3404,19 @@ def __init__(self):
         """Initialize the theme."""
         super().__init__()
         self.name = 'document'
-        self.background = 'white'  # type: ignore[assignment]
+        self.background = 'white'
         self.cmap = 'viridis'
         self.font.size = 18
         self.font.title_size = 18
         self.font.label_size = 18
-        self.font.color = 'black'  # type: ignore[assignment]
+        self.font.color = 'black'
         self.show_edges = False
-        self.color = 'lightblue'  # type: ignore[assignment]
-        self.outline_color = 'black'  # type: ignore[assignment]
-        self.edge_color = 'black'  # type: ignore[assignment]
-        self.axes.x_color = 'tomato'  # type: ignore[assignment]
-        self.axes.y_color = 'seagreen'  # type: ignore[assignment]
-        self.axes.z_color = 'blue'  # type: ignore[assignment]
+        self.color = 'lightblue'
+        self.outline_color = 'black'
+        self.edge_color = 'black'
+        self.axes.x_color = 'tomato'
+        self.axes.y_color = 'seagreen'
+        self.axes.z_color = 'blue'
 
 
 class DocumentProTheme(DocumentTheme):
---FILE---
@@ -12,8 +12,8 @@
 if TYPE_CHECKING:
     from typing_extensions import Self
 
-    from ._property import Property
     from .mapper import _BaseMapper
+    from .volume_property import VolumeProperty
 
 
 class Volume(Prop3D, _vtk.vtkVolume):
@@ -77,8 +77,8 @@ def prop(self):  # numpydoc ignore=RT01
         return self.GetProperty()
 
     @prop.setter
-    def prop(self, obj: Property):
-        self.SetProperty(obj)  # type: ignore[arg-type]
+    def prop(self, obj: VolumeProperty):
+        self.SetProperty(obj)
 
     @_deprecate_positional_args
     def copy(self: Self, deep: bool = True) -> Self:  # noqa: FBT001, FBT002
---FILE---
@@ -431,7 +431,7 @@ def handler(viewer, src, **kwargs):
         iframe_attrs = {}
         src = build_url(
             server,
-            ui=plotter._id_name,  # type: ignore[has-type]
+            ui=plotter._id_name,
             server_proxy_enabled=server_proxy_enabled,
             server_proxy_prefix=server_proxy_prefix,
             host=kwargs.get('host', 'localhost'),
---FILE---
@@ -641,39 +641,6 @@ def arrows(
             self.cell_data.set_array(scale, scale_name)
         return self.glyph(orient=vectors_name, scale=scale_name)
 
-    @property
-    def active_t_coords(self: Self) -> pyvista_ndarray | None:
-        """Return the active texture coordinates on the points.
-
-        Returns
-        -------
-        Optional[pyvista_ndarray]
-            Active texture coordinates on the points.
-
-        """
-        warnings.warn(
-            'Use of `DataSet.active_t_coords` is deprecated. '
-            'Use `DataSet.active_texture_coordinates` instead.',
-            PyVistaDeprecationWarning,
-        )
-        return self.active_texture_coordinates
-
-    @active_t_coords.setter
-    def active_t_coords(self: Self, t_coords: NumpyArray[float]) -> None:
-        """Set the active texture coordinates on the points.
-
-        Parameters
-        ----------
-        t_coords : np.ndarray
-            Active texture coordinates on the points.
-
-        """
-        warnings.warn(
-            'Use of `DataSet.active_t_coords` is deprecated. '
-            'Use `DataSet.active_texture_coordinates` instead.',
-            PyVistaDeprecationWarning,
-        )
-        self.active_texture_coordinates = t_coords
 
     def set_active_scalars(
         self: Self,
---FILE---
@@ -406,85 +406,6 @@ def valid_array_len(self: Self) -> int | None:
             return self.dataset.GetNumberOfCells()
         return None
 
-    @property
-    def active_t_coords(self: Self) -> pyvista_ndarray | None:
-        """Return the active texture coordinates array.
-
-        .. deprecated:: 0.43.0
-            Use :func:`DataSetAttributes.active_texture_coordinates` instead.
-
-        Returns
-        -------
-        pyvista.pyvista_ndarray
-            Array of the active texture coordinates.
-
-        """
-        warnings.warn(
-            'Use of `DataSetAttributes.active_t_coords` is deprecated. '
-            'Use `DataSetAttributes.active_texture_coordinates` instead.',
-            PyVistaDeprecationWarning,
-        )
-        return self.active_texture_coordinates
-
-    @active_t_coords.setter
-    def active_t_coords(self: Self, t_coords: NumpyArray[float]) -> None:
-        """Set the active texture coordinates array.
-
-        .. deprecated:: 0.43.0
-            Use :func:`DataSetAttributes.active_texture_coordinates` instead.
-
-        Parameters
-        ----------
-        t_coords : np.ndarray
-            Array of the active texture coordinates.
-
-        """
-        warnings.warn(
-            'Use of `DataSetAttributes.active_t_coords` is deprecated. '
-            'Use `DataSetAttributes.active_texture_coordinates` instead.',
-            PyVistaDeprecationWarning,
-        )
-        self.active_texture_coordinates = t_coords
-
-    @property
-    def active_t_coords_name(self: Self) -> str | None:
-        """Return the name of the active texture coordinates array.
-
-        .. deprecated:: 0.43.0
-            Use :func:`DataSetAttributes.active_texture_coordinates_name` instead.
-
-        Returns
-        -------
-        Optional[str]
-            Name of the active texture coordinates array.
-
-        """
-        warnings.warn(
-            'Use of `DataSetAttributes.active_t_coords_name` is deprecated. '
-            'Use `DataSetAttributes.active_texture_coordinates_name` instead.',
-            PyVistaDeprecationWarning,
-        )
-        return self.active_texture_coordinates_name
-
-    @active_t_coords_name.setter
-    def active_t_coords_name(self: Self, name: str) -> None:
-        """Set the name of the active texture coordinates array.
-
-        .. deprecated:: 0.43.0
-            Use :func:`DataSetAttributes.active_texture_coordinates_name` instead.
-
-        Parameters
-        ----------
-        name : str
-            Name of the active texture coordinates array.
-
-        """
-        warnings.warn(
-            'Use of `DataSetAttributes.active_t_coords_name` is deprecated. '
-            'Use `DataSetAttributes.active_texture_coordinates_name` instead.',
-            PyVistaDeprecationWarning,
-        )
-        self.active_texture_coordinates_name = name
 
     def get_array(self: Self, key: str | int) -> pyvista_ndarray:
         """Get an array in this object.
---FILE---
@@ -755,7 +755,7 @@ class PolyData(_PointSet, PolyDataFilters, _vtk.vtkPolyData):
 
     """
 
-    _USE_STRICT_N_FACES = False
+    _USE_STRICT_N_FACES = True
     _WARNED_DEPRECATED_NONSTRICT_N_FACES = False
 
     _WRITERS: ClassVar[
---FILE---
@@ -880,14 +880,6 @@ def ParametricPseudosphere(**kwargs) -> PolyData:
 
 @_deprecate_positional_args
 def ParametricRandomHills(  # noqa: PLR0917
-    numberofhills: int | None = None,
-    hillxvariance: float | None = None,
-    hillyvariance: float | None = None,
-    hillamplitude: float | None = None,
-    randomseed: int | None = None,
-    xvariancescalefactor: float | None = None,
-    yvariancescalefactor: float | None = None,
-    amplitudescalefactor: float | None = None,
     number_of_hills: int | None = None,
     hill_x_variance: float | None = None,
     hill_y_variance: float | None = None,
@@ -909,56 +901,6 @@ def ParametricRandomHills(  # noqa: PLR0917
 
     Parameters
     ----------
-    numberofhills : int, default: 30
-        The number of hills.
-
-        .. versionchanged:: 0.43.0
-            The ``numberofhills`` parameter has been renamed to ``number_of_hills``.
-
-    hillxvariance : float, default: 2.5
-        The hill variance in the x-direction.
-
-        .. versionchanged:: 0.43.0
-            The ``hillxvariance`` parameter has been renamed to ``hill_x_variance``.
-
-    hillyvariance : float, default: 2.5
-        The hill variance in the y-direction.
-
-        .. versionchanged:: 0.43.0
-            The ``hillyvariance`` parameter has been renamed to ``hill_y_variance``.
-
-    hillamplitude : float, default: 2
-        The hill amplitude (height).
-
-        .. versionchanged:: 0.43.0
-            The ``hillamplitude`` parameter has been renamed to ``hill_amplitude``.
-
-    randomseed : int, default: 1
-        The Seed for the random number generator,
-        a value of 1 will initialize the random number generator,
-        a negative value will initialize it with the system time.
-
-        .. versionchanged:: 0.43.0
-            The ``randomseed`` parameter has been renamed to ``random_seed``.
-
-    xvariancescalefactor : float, default: 13
-        The scaling factor for the variance in the x-direction.
-
-        .. versionchanged:: 0.43.0
-            The ``xvariancescalefactor`` parameter has been renamed to ``x_variance_scale_factor``.
-
-    yvariancescalefactor : float, default: 13
-        The scaling factor for the variance in the y-direction.
-
-        .. versionchanged:: 0.43.0
-            The ``yvariancescalefactor`` parameter has been renamed to ``y_variance_scale_factor``.
-
-    amplitudescalefactor : float, default: 13
-        The scaling factor for the amplitude.
-
-        .. versionchanged:: 0.43.0
-            The ``amplitudescalefactor`` parameter has been renamed to ``amplitude_scale_factor``.
-
     number_of_hills : int, default: 30
         The number of hills.
 
@@ -1003,84 +945,28 @@ def ParametricRandomHills(  # noqa: PLR0917
 
     """
     parametric_function = _vtk.vtkParametricRandomHills()
-    if numberofhills is not None:
-        parametric_function.SetNumberOfHills(numberofhills)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`numberofhills` argument is deprecated. Please use `number_of_hills`.',
-            PyVistaDeprecationWarning,
-        )
-    elif number_of_hills is not None:
+    if number_of_hills is not None:
         parametric_function.SetNumberOfHills(number_of_hills)
 
-    if hillxvariance is not None:
-        parametric_function.SetHillXVariance(hillxvariance)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`hillxvariance` argument is deprecated. Please use `hill_x_variance`.',
-            PyVistaDeprecationWarning,
-        )
-    elif hill_x_variance is not None:
+    if hill_x_variance is not None:
         parametric_function.SetHillXVariance(hill_x_variance)
 
-    if hillyvariance is not None:
-        parametric_function.SetHillYVariance(hillyvariance)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`hillyvariance` argument is deprecated. Please use `hill_y_variance`.',
-            PyVistaDeprecationWarning,
-        )
-    elif hill_y_variance is not None:
+    if hill_y_variance is not None:
         parametric_function.SetHillYVariance(hill_y_variance)
 
-    if hillamplitude is not None:
-        parametric_function.SetHillAmplitude(hillamplitude)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`hillvariance` argument is deprecated. Please use `hill_variance`.',
-            PyVistaDeprecationWarning,
-        )
-    elif hill_amplitude is not None:
+    if hill_amplitude is not None:
         parametric_function.SetHillAmplitude(hill_amplitude)
 
-    if randomseed is not None:
-        parametric_function.SetRandomSeed(randomseed)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`randomseed` argument is deprecated. Please use `random_seed`.',
-            PyVistaDeprecationWarning,
-        )
-    elif random_seed is not None:
+    if random_seed is not None:
         parametric_function.SetRandomSeed(random_seed)
 
-    if xvariancescalefactor is not None:
-        parametric_function.SetXVarianceScaleFactor(xvariancescalefactor)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`xvariancescalefactor` argument is deprecated. Please use `x_variance_scale_factor`.',
-            PyVistaDeprecationWarning,
-        )
-    elif x_variance_scale_factor is not None:
+    if x_variance_scale_factor is not None:
         parametric_function.SetXVarianceScaleFactor(x_variance_scale_factor)
 
-    if yvariancescalefactor is not None:
-        parametric_function.SetYVarianceScaleFactor(yvariancescalefactor)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`yvariancescalefactor` argument is deprecated. Please use `y_variance_scale_factor`.',
-            PyVistaDeprecationWarning,
-        )
-    elif y_variance_scale_factor is not None:
+    if y_variance_scale_factor is not None:
         parametric_function.SetYVarianceScaleFactor(y_variance_scale_factor)
 
-    if amplitudescalefactor is not None:
-        parametric_function.SetAmplitudeScaleFactor(amplitudescalefactor)
-        # Deprecated on v0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            '`amplitudescalefactor` argument is deprecated. Please use `amplitude_scale_factor`.',
-            PyVistaDeprecationWarning,
-        )
-    elif amplitude_scale_factor is not None:
+    if amplitude_scale_factor is not None:
         parametric_function.SetAmplitudeScaleFactor(amplitude_scale_factor)
 
     center = kwargs.pop('center', [0.0, 0.0, 0.0])
---FILE---
@@ -1539,17 +1539,6 @@ def mesh():
     return examples.load_globe()
 
 
-def test_active_t_coords_deprecated(mesh):
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        t_coords = mesh.active_t_coords
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated property'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        mesh.active_t_coords = t_coords
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated property'
-            raise RuntimeError(msg)
 
 
 def test_active_array_info_deprecated():
---FILE---
@@ -693,32 +693,6 @@ def test_complex(plane, dtype_str):
     assert np.issubdtype(plane.point_data[name].dtype, real_type)
 
 
-def test_active_t_coords_deprecated():
-    mesh = pv.Cube()
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        t_coords = mesh.point_data.active_t_coords
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated property'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        mesh.point_data.active_t_coords = t_coords
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated property'
-            raise RuntimeError(msg)
-
-
-def test_active_t_coords_name_deprecated():
-    mesh = pv.Cube()
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        name = mesh.point_data.active_t_coords_name
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated property'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        mesh.point_data.active_t_coords_name = name
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated property'
-            raise RuntimeError(msg)
 
 
 @pytest.mark.parametrize('copy', [True, False])
---FILE---
@@ -140,46 +140,6 @@ def test_parametric_pseudosphere():
 def test_parametric_random_hills():
     geom = pv.ParametricRandomHills()
     assert geom.n_points
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(numberofhills=30)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(hillxvariance=30)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(hillyvariance=2.5)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(hillamplitude=2.5)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(randomseed=1)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(xvariancescalefactor=13)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(yvariancescalefactor=13)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(amplitudescalefactor=13)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Remove this deprecated parameter'
-            raise RuntimeError(msg)
     geom = pv.ParametricRandomHills(
         number_of_hills=30,
         hill_x_variance=30,
---FILE---
@@ -1297,33 +1297,18 @@ def default_n_faces():
 
 
 def test_n_faces():
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Convert non-strict n_faces use to error'
-        raise RuntimeError(msg)
-
-    if pv._version.version_info[:2] > (0, 49):
-        msg = 'Convert default n_faces behavior to strict'
-        raise RuntimeError(msg)
-
     mesh = pv.PolyData(
         [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)],
         faces=[3, 0, 1, 2],
         lines=[2, 0, 1],
     )
 
-    # Should raise a warning the first time
-    with pytest.warns(pv.PyVistaDeprecationWarning):
-        nf = mesh.n_faces
-
-    # Current (deprecated) behavior is that n_faces is aliased to n_cells
-    assert nf == mesh.n_cells
-
-    # Shouldn't raise deprecation warning the second time
-    with warnings.catch_warnings():
-        warnings.simplefilter('error')
-        nf1 = mesh.n_faces
+    # With strict mode enabled by default, n_faces should only count face cells
+    nf = mesh.n_faces
+    assert nf == 1  # Only the triangle face
 
-    assert nf1 == nf
+    # n_cells includes all cells (faces + lines)
+    assert mesh.n_cells == 2
 
 
 def test_opt_in_n_faces_strict():
---FILE---
@@ -641,7 +641,6 @@ def arrows(
             self.cell_data.set_array(scale, scale_name)
         return self.glyph(orient=vectors_name, scale=scale_name)
 
-
     def set_active_scalars(
         self: Self,
         name: str | None,
---FILE---
@@ -406,7 +406,6 @@ def valid_array_len(self: Self) -> int | None:
             return self.dataset.GetNumberOfCells()
         return None
 
-
     def get_array(self: Self, key: str | int) -> pyvista_ndarray:
         """Get an array in this object.
 
---FILE---
@@ -1539,8 +1539,6 @@ def mesh():
     return examples.load_globe()
 
 
-
-
 def test_active_array_info_deprecated():
     match = 'ActiveArrayInfo is deprecated. Use ActiveArrayInfoTuple instead.'
     with pytest.warns(PyVistaDeprecationWarning, match=match):
---FILE---
@@ -693,8 +693,6 @@ def test_complex(plane, dtype_str):
     assert np.issubdtype(plane.point_data[name].dtype, real_type)
 
 
-
-
 @pytest.mark.parametrize('copy', [True, False])
 def test_update(uniform, copy):
     new_mesh = pv.ImageData(dimensions=uniform.dimensions)
---FILE---
@@ -7,15 +7,13 @@
 from typing import TYPE_CHECKING
 from typing import Any
 from typing import TypeVar
-import warnings
 
 import numpy as np
 import numpy.typing as npt
 
 from pyvista._deprecate_positional_args import _deprecate_positional_args
 
 from . import _vtk_core as _vtk
-from .errors import PyVistaDeprecationWarning
 from .pyvista_ndarray import pyvista_ndarray
 from .utilities.arrays import FieldAssociation
 from .utilities.arrays import convert_array
---FILE---
@@ -4,15 +4,13 @@
 
 from math import pi
 from typing import TYPE_CHECKING
-import warnings
 
 import numpy as np
 
 import pyvista
 from pyvista._deprecate_positional_args import _deprecate_positional_args
 from pyvista.core import _validation
 from pyvista.core import _vtk_core as _vtk
-from pyvista.core.errors import PyVistaDeprecationWarning
 
 from .geometric_sources import translate
 from .helpers import wrap
---FILE---
@@ -17,7 +17,6 @@
 import pytest
 
 import pyvista as pv
-from pyvista.core.errors import PyVistaDeprecationWarning
 from pyvista.core.utilities.arrays import FieldAssociation
 from pyvista.core.utilities.arrays import convert_array
 
---FILE---
@@ -5,7 +5,6 @@
 import vtk
 
 import pyvista as pv
-from pyvista.core.errors import PyVistaDeprecationWarning
 
 
 def test_spline():
---FILE---
@@ -5,7 +5,6 @@
 from pathlib import Path
 import re
 from unittest.mock import patch
-import warnings
 
 import numpy as np
 import pytest
---FILE---
@@ -2738,7 +2738,7 @@ def select_enclosed_points(  # type: ignore[misc]  # noqa: PLR0917
 
         """
         if not isinstance(surface, pyvista.PolyData):
-            msg = '`surface` must be `pyvista.PolyData`'
+            msg = '`surface` must be `pyvista.PolyData`'  # type: ignore[unreachable]
             raise TypeError(msg)
         if check_surface and surface.n_open_edges > 0:
             msg = (
---FILE---
@@ -1037,7 +1037,6 @@ def offset(self: Self, offset: int | VectorLike[int]) -> None:
             offset_[2] + dims[2] - 1,
         )
 
-    @wraps(RectilinearGridFilters.to_tetrahedra)
     def to_tetrahedra(
         self: Self, *args, **kwargs
     ) -> UnstructuredGrid:  # numpydoc ignore=PR01,RT01
---FILE---
@@ -1132,7 +1132,7 @@ def add_legend_scale(
         """Wrap ``Renderer.add_legend_scale``."""
         return self.renderer.add_legend_scale(*args, **kwargs)
 
-    @wraps(Renderer.add_legend)
+    @wraps(Renderer.add_legend)  # type: ignore[misc]
     def add_legend(self, *args, **kwargs) -> _vtk.vtkLegendBoxActor:  # numpydoc ignore=PR01,RT01
         """Wrap ``Renderer.add_legend``."""
         return self.renderer.add_legend(*args, **kwargs)
---FILE---
@@ -631,7 +631,7 @@ def _shape_is_allowed(a: _Shape, b: _Shape) -> bool:
     if not isinstance(shape, list):
         shape = [shape]
 
-    array_shape = np.shape(array)  # type: ignore[arg-type]
+    array_shape = np.shape(array)
     for input_shape in shape:
         valid_shape = _validate_shape_value(input_shape)
         if _shape_is_allowed(array_shape, valid_shape):
---FILE---
@@ -3,7 +3,6 @@
 from __future__ import annotations
 
 from collections.abc import Sequence
-from functools import wraps
 from pathlib import Path
 from typing import TYPE_CHECKING
 from typing import Any
---FILE---
@@ -1132,7 +1132,6 @@ def add_legend_scale(
         """Wrap ``Renderer.add_legend_scale``."""
         return self.renderer.add_legend_scale(*args, **kwargs)
 
-    @wraps(Renderer.add_legend)  # type: ignore[misc]
     def add_legend(self, *args, **kwargs) -> _vtk.vtkLegendBoxActor:  # numpydoc ignore=PR01,RT01
         """Wrap ``Renderer.add_legend``."""
         return self.renderer.add_legend(*args, **kwargs)
---FILE---
@@ -396,7 +396,6 @@ ignore = [
   'ISC001',  # May cause conflicts when used with the formatter
   'N806',
   'PERF203', # https://github.com/pyvista/pyvista/pull/6037
-  'PLC0415',
   'PLR0912', # Too many branches
   'PLR0913', # Too many arguments in function definition
   'PLR0915', # Too many statements
@@ -412,15 +411,15 @@ ignore = [
   'SIM118',  # https://github.com/pyvista/pyvista/pull/5837
   'TRY301',  # https://github.com/pyvista/pyvista/pull/7572
 ]
-unfixable = ['F401']
+unfixable = ['F401', 'PLC0415']
 
 [tool.ruff.lint.flake8-comprehensions]
 allow-dict-calls-with-keyword-arguments = true
 
 [tool.ruff.lint.per-file-ignores]
 # TODO: Add annotations to any files with 'ANN' ignores listed below
 '__init__.py' = ['PLC0414']
-'doc/*' = ['ANN', 'INP']
+'doc/*' = ['ANN', 'INP', 'PLC0415']
 'doc/source/make_tables.py' = [
   'D101',
   'D102',
@@ -430,16 +429,17 @@ allow-dict-calls-with-keyword-arguments = true
   'PTH123',
   'T20',
 ]
-'examples*' = ['ANN', 'INP']
+'examples*' = ['ANN', 'INP', 'PLC0415']
 'examples/*' = [
-  'B015',   # https://github.com/pyvista/pyvista/pull/6014
-  'B018',   # https://github.com/pyvista/pyvista/pull/6019
+  'B015',    # https://github.com/pyvista/pyvista/pull/6014
+  'B018',    # https://github.com/pyvista/pyvista/pull/6019
   'D102',
   'D103',
   'D205',
   'D212',
   'D400',
   'D415',
+  'PLC0415', # https://github.com/pyvista/pyvista/pull/7676
   'SIM115',
   'T20',
 ]
@@ -452,6 +452,7 @@ allow-dict-calls-with-keyword-arguments = true
 'pyvista/core/_validation/_cast_array.py' = ['ANN']
 'pyvista/core/_validation/validate.py' = ['ANN202']
 'pyvista/core/_vtk_core.py' = ['ANN', 'PLC0414']
+'pyvista/core/dataobject.py' = ['PLC0415']
 'pyvista/core/errors.py' = ['ANN']
 'pyvista/core/filters/*' = ['ANN', 'PYI019']
 'pyvista/core/objects.py' = ['ANN']
@@ -508,7 +509,7 @@ allow-dict-calls-with-keyword-arguments = true
 'pyvista/plotting/prop_collection.py' = ['ANN']
 'pyvista/plotting/render_passes.py' = ['ANN']
 'pyvista/plotting/render_window_interactor.py' = ['ANN']
-'pyvista/plotting/renderer.py' = ['ANN']
+'pyvista/plotting/renderer.py' = ['ANN', 'PLC0415']
 'pyvista/plotting/renderers.py' = ['ANN']
 'pyvista/plotting/scalar_bars.py' = ['ANN']
 'pyvista/plotting/text.py' = ['ANN']
@@ -519,11 +520,11 @@ allow-dict-calls-with-keyword-arguments = true
 'pyvista/plotting/utilities/algorithms.py' = ['N802', 'N803']
 'pyvista/plotting/volume.py' = ['ANN']
 'pyvista/plotting/volume_property.py' = ['ANN']
-'pyvista/plotting/widgets.py' = ['ANN']
+'pyvista/plotting/widgets.py' = ['ANN', 'PLC0415']
 'pyvista/report.py' = ['ANN']
 'pyvista/trame/*' = ['ANN', 'FBT', 'PLR0917']
 'pyvista/utilities/*' = ['ANN', 'F401'] # deprecated modules
-'tests/*' = ['ANN', 'D', 'FBT', 'INP', 'PLR0917', 'T20']
+'tests/*' = ['ANN', 'D', 'FBT', 'INP', 'PLC0415', 'PLR0917', 'T20']
 'tests/examples/test_dataset_loader.py' = [
   'PTH102',
   'PTH107',
---FILE---
@@ -104,8 +104,8 @@ def __getattr__(name):
         If the attribute is not found.
 
     """
-    import importlib
-    import inspect
+    import importlib  # noqa: PLC0415
+    import inspect  # noqa: PLC0415
 
     allow = {
         'demos',
@@ -119,7 +119,7 @@ def __getattr__(name):
 
     # avoid recursive import
     if 'pyvista.plotting' not in sys.modules:
-        import pyvista.plotting  # noqa: F401
+        import pyvista.plotting  # noqa: F401, PLC0415
 
     try:
         feature = inspect.getattr_static(sys.modules['pyvista.plotting'], name)
---FILE---
@@ -13,6 +13,8 @@
 
 from typing_extensions import ParamSpec
 
+from pyvista._version import version_info
+
 _MAX_POSITIONAL_ARGS = 3  # Should match value in pyproject.toml
 
 
@@ -59,8 +61,6 @@ def _deprecate_positional_args(
     """
 
     def _inner_deprecate_positional_args(f: Callable[P, T]) -> Callable[P, T]:
-        from pyvista._version import version_info
-
         def qualified_name() -> str:
             return f.__qualname__ if hasattr(f, '__qualname__') else f.__name__
 
@@ -225,7 +225,7 @@ def call_site() -> str:
                         return f'{file}:{frame.lineno}'
 
                     def warn_positional_args() -> None:
-                        from pyvista.core.errors import PyVistaDeprecationWarning
+                        from pyvista.core.errors import PyVistaDeprecationWarning  # noqa: PLC0415
 
                         msg = (
                             f'\n{call_site()}: '
---FILE---
@@ -708,7 +708,7 @@ def validate_transform3x3(
             pass
         except TypeError:
             try:
-                from scipy.spatial.transform import Rotation
+                from scipy.spatial.transform import Rotation  # noqa: PLC0415
             except ModuleNotFoundError:  # pragma: no cover
                 pass
             else:
@@ -1277,7 +1277,7 @@ def _validate_color_sequence(
 
     If `n_colors` is None, no broadcasting or length-checking is performed.
     """
-    from pyvista.plotting.colors import Color
+    from pyvista.plotting.colors import Color  # noqa: PLC0415
 
     try:
         # Assume we have one color
---FILE---
@@ -578,7 +578,7 @@ class vtkPythonItem:  # type: ignore[no-redef]  # noqa: N801
 
         def __init__(self):  # pragma: no cover
             """Raise version error on init."""
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Chart backgrounds require the vtkPythonContext2D module'
             raise VTKVersionError(msg)
@@ -676,7 +676,7 @@ def check_attribute(target, attr):
         if vtk_version_info >= (9, 4) and sys.meta_path is not None:
             # Raise error if accessing attributes from VTK's pythonic snake_case API
 
-            import pyvista as pv
+            import pyvista as pv  # noqa: PLC0415
 
             state = pv._VTK_SNAKE_CASE_STATE
             if state != 'allow':
---FILE---
@@ -1175,7 +1175,7 @@ def gaussian_splatting(  # type: ignore[misc]
         >>> threshed.plot(opacity=0.5, show_scalar_bar=False)
 
         """
-        from pyvista.core import _validation
+        from pyvista.core import _validation  # noqa: PLC0415
 
         _validation.check_range(radius, [0.0, 1.0], name='radius')
         dimensions_ = _validation.validate_array3(dimensions, name='dimensions')
@@ -3606,7 +3606,7 @@ def plot_over_line(  # type: ignore[misc]  # noqa: PLR0917
         See the :ref:`plot_over_line_example` example.
 
         """
-        from matplotlib import pyplot as plt
+        from matplotlib import pyplot as plt  # noqa: PLC0415
 
         # Sample on line
         sampled = DataSetFilters.sample_over_line(
@@ -3959,7 +3959,7 @@ def plot_over_circular_arc(  # type: ignore[misc]  # noqa: PLR0917
         ... )  # doctest:+SKIP
 
         """
-        from matplotlib import pyplot as plt
+        from matplotlib import pyplot as plt  # noqa: PLC0415
 
         # Sample on circular arc
         sampled = DataSetFilters.sample_over_circular_arc(
@@ -4100,7 +4100,7 @@ def plot_over_circular_arc_normal(  # type: ignore[misc]  # noqa: PLR0917
         ... )  # doctest:+SKIP
 
         """
-        from matplotlib import pyplot as plt
+        from matplotlib import pyplot as plt  # noqa: PLC0415
 
         # Sample on circular arc
         sampled = DataSetFilters.sample_over_circular_arc_normal(
@@ -7236,10 +7236,10 @@ def color_labels(  # type: ignore[misc]
 
         """
         # Lazy import since these are from plotting module
-        import matplotlib.colors
+        import matplotlib.colors  # noqa: PLC0415
 
-        from pyvista.core._validation.validate import _validate_color_sequence
-        from pyvista.plotting.colors import get_cmap_safe
+        from pyvista.core._validation.validate import _validate_color_sequence  # noqa: PLC0415
+        from pyvista.plotting.colors import get_cmap_safe  # noqa: PLC0415
 
         def _local_validate_color_sequence(
             seq: ColorLike | Sequence[ColorLike],
---FILE---
@@ -995,7 +995,7 @@ def contour_labeled(  # noqa: PLR0917
         )
 
         if not hasattr(_vtk, 'vtkSurfaceNets3D'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Surface nets 3D require VTK 9.3.0 or newer.'
             raise VTKVersionError(msg)
@@ -1601,7 +1601,7 @@ def _is_small_number(num) -> bool | np.bool_:
                 alg_.SmoothingOff()
 
         if not hasattr(_vtk, 'vtkSurfaceNets3D'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Surface nets 3D require VTK 9.3.0 or newer.'
             raise VTKVersionError(msg)
---FILE---
@@ -2616,7 +2616,7 @@ def multi_ray_trace(  # type:ignore[misc]  # noqa: PLR0917
             raise NotAllTrianglesError(msg)
 
         try:
-            import trimesh
+            import trimesh  # noqa: PLC0415
 
             if not trimesh.ray.has_embree:
                 raise ImportError
---FILE---
@@ -141,7 +141,7 @@ def clean(  # noqa: PLR0917
 
         """
         try:
-            from vtkmodules.vtkFiltersCore import vtkStaticCleanUnstructuredGrid
+            from vtkmodules.vtkFiltersCore import vtkStaticCleanUnstructuredGrid  # noqa: PLC0415
         except ImportError:  # pragma no cover
             msg = 'UnstructuredGrid.clean requires VTK >= 9.2.2'
             raise VTKVersionError(msg) from None
---FILE---
@@ -335,7 +335,7 @@ def to_pandas(self):
 
         """
         try:
-            import pandas as pd
+            import pandas as pd  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Install ``pandas`` to use this feature.'
             raise ImportError(msg)
---FILE---
@@ -875,7 +875,7 @@ def set_default_active_vectors(mesh: pyvista.DataSet) -> _ActiveArrayExistsInfoT
         The field and name of the active array.
 
     """
-    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple
+    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple  # noqa: PLC0415
 
     if mesh.active_vectors_name is None:
         point_data = mesh.point_data
@@ -943,7 +943,7 @@ def set_default_active_scalars(mesh: pyvista.DataSet) -> _ActiveArrayExistsInfoT
         The field and name of the active array.
 
     """
-    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple
+    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple  # noqa: PLC0415
 
     if mesh.active_scalars_name is None:
         point_data = mesh.point_data
---FILE---
@@ -170,7 +170,7 @@ def create_mixed_cells(mixed_cell_dict, nr_points=None):
     ... )
 
     """
-    from .cell_type_helper import enum_cell_type_nr_points_map
+    from .cell_type_helper import enum_cell_type_nr_points_map  # noqa: PLC0415
 
     if not np.all([k in enum_cell_type_nr_points_map for k in mixed_cell_dict.keys()]):
         msg = 'Found unknown or unsupported VTK cell type in your requested cells'
@@ -260,7 +260,7 @@ def get_mixed_cells(vtkobj):
         like VTK_POLYGON.
 
     """
-    from .cell_type_helper import enum_cell_type_nr_points_map
+    from .cell_type_helper import enum_cell_type_nr_points_map  # noqa: PLC0415
 
     return_dict = {}  # type: ignore[var-annotated]
 
---FILE---
@@ -37,7 +37,7 @@ def linkcode_resolve(domain: str, info: dict[str, str], edit: bool = False) -> s
     Adapted from mne (mne/utils/docs.py), which was adapted from SciPy (doc/source/conf.py).
 
     """
-    import pyvista
+    import pyvista  # noqa: PLC0415
 
     if domain != 'py':
         return None
---FILE---
@@ -836,7 +836,7 @@ def sample_function(  # noqa: PLR0917
 
     """
     # internal import to avoide circular dependency
-    from pyvista.core.filters import _update_alg
+    from pyvista.core.filters import _update_alg  # noqa: PLC0415
 
     samp = _vtk.vtkSampleFunction()
     samp.SetImplicitFunction(function)
---FILE---
@@ -152,9 +152,9 @@ def set_vtkwriter_mode(vtk_writer: _VTKWriterType, use_binary: bool = True) -> _
         The configured vtk writer instance.
 
     """
-    from vtkmodules.vtkIOGeometry import vtkSTLWriter
-    from vtkmodules.vtkIOLegacy import vtkDataWriter
-    from vtkmodules.vtkIOPLY import vtkPLYWriter
+    from vtkmodules.vtkIOGeometry import vtkSTLWriter  # noqa: PLC0415
+    from vtkmodules.vtkIOLegacy import vtkDataWriter  # noqa: PLC0415
+    from vtkmodules.vtkIOPLY import vtkPLYWriter  # noqa: PLC0415
 
     if isinstance(vtk_writer, (vtkDataWriter, vtkPLYWriter, vtkSTLWriter)):
         if use_binary:
@@ -291,7 +291,7 @@ def read(  # noqa: PLR0911, PLR0917
         if force_ext is not None:
             msg = 'This file was not able to be automatically read by pyvista.'
             raise OSError(msg)
-        from meshio._exceptions import ReadError
+        from meshio._exceptions import ReadError  # noqa: PLC0415
 
         try:
             return read_meshio(filename)
@@ -444,13 +444,13 @@ def read_exodus(  # noqa: PLR0917
     >>> data = pv.read_exodus('mymesh.exo')  # doctest:+SKIP
 
     """
-    from .helpers import wrap
+    from .helpers import wrap  # noqa: PLC0415
 
     # lazy import here to avoid loading module on import pyvista
     try:
-        from vtkmodules.vtkIOExodus import vtkExodusIIReader
+        from vtkmodules.vtkIOExodus import vtkExodusIIReader  # noqa: PLC0415
     except ImportError:
-        from vtk import vtkExodusIIReader  # type: ignore[no-redef]
+        from vtk import vtkExodusIIReader  # type: ignore[no-redef]  # noqa: PLC0415
 
     reader = vtkExodusIIReader()
     reader.SetFileName(str(filename))
@@ -945,7 +945,7 @@ def is_meshio_mesh(obj: object) -> bool:
 
     """
     try:
-        import meshio
+        import meshio  # noqa: PLC0415
 
         return isinstance(obj, meshio.Mesh)
     except ImportError:
@@ -972,11 +972,11 @@ def from_meshio(mesh: meshio.Mesh) -> UnstructuredGrid:
 
     """
     try:  # meshio<5.0 compatibility
-        from meshio.vtk._vtk import meshio_to_vtk_type
-        from meshio.vtk._vtk import vtk_type_to_numnodes
+        from meshio.vtk._vtk import meshio_to_vtk_type  # noqa: PLC0415
+        from meshio.vtk._vtk import vtk_type_to_numnodes  # noqa: PLC0415
     except ImportError:  # pragma: no cover
-        from meshio._vtk_common import meshio_to_vtk_type
-        from meshio.vtk._vtk_42 import vtk_type_to_numnodes
+        from meshio._vtk_common import meshio_to_vtk_type  # noqa: PLC0415
+        from meshio.vtk._vtk_42 import vtk_type_to_numnodes  # noqa: PLC0415
 
     if len(mesh.cells) == 0:
         # Empty mesh
@@ -1079,17 +1079,17 @@ def to_meshio(mesh: DataSet) -> meshio.Mesh:
 
     """
     try:
-        import meshio
+        import meshio  # noqa: PLC0415
 
     except ImportError:  # pragma: no cover
         msg = 'To use this feature install meshio with:\n\npip install meshio'
         raise ImportError(msg)
 
     try:  # for meshio<5.0 compatibility
-        from meshio.vtk._vtk import vtk_to_meshio_type
+        from meshio.vtk._vtk import vtk_to_meshio_type  # noqa: PLC0415
 
     except:  # pragma: no cover
-        from meshio._vtk_common import vtk_to_meshio_type
+        from meshio._vtk_common import vtk_to_meshio_type  # noqa: PLC0415
 
     # Cast to unstructured grid
     mesh = mesh.cast_to_unstructured_grid()
@@ -1223,7 +1223,7 @@ def read_meshio(filename: str | Path, file_format: str | None = None) -> meshio.
 
     """
     try:
-        import meshio
+        import meshio  # noqa: PLC0415
     except ImportError:  # pragma: no cover
         msg = 'To use this feature install meshio with:\n\npip install meshio'
         raise ImportError(msg)
@@ -1298,7 +1298,7 @@ def _try_imageio_imread(filename: str | Path) -> imageio.core.util.Array:
 
     """
     try:
-        from imageio.v2 import imread
+        from imageio.v2 import imread  # noqa: PLC0415
     except ModuleNotFoundError:  # pragma: no cover
         msg = (
             'Problem reading the image with VTK. Install imageio to try to read the '
---FILE---
@@ -1528,7 +1528,7 @@ def center(self: DiscSource, center: VectorLike[float]) -> None:
         if pyvista.vtk_version_info >= (9, 2):  # pragma: no cover
             self.SetCenter(*center)
         else:  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'To change vtkDiskSource with `center` requires VTK 9.2 or later.'
             raise VTKVersionError(msg)
@@ -1874,7 +1874,7 @@ def center(self: SphereSource, center: VectorLike[float]) -> None:
         if pyvista.vtk_version_info >= (9, 2):
             self.SetCenter(*center)
         else:  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'To change vtkSphereSource with `center` requires VTK 9.2 or later.'
             raise VTKVersionError(msg)
---FILE---
@@ -267,7 +267,7 @@ def __call__(self, obj, *args) -> None:  # noqa: ARG002
 
     def __enter__(self):
         """Enter event for ``with`` context."""
-        from tqdm import tqdm
+        from tqdm import tqdm  # noqa: PLC0415
 
         # check if in main thread
         if threading.current_thread().__class__.__name__ == '_MainThread':
---FILE---
@@ -40,8 +40,8 @@ def _lazy_vtk_instantiation(module_name, class_name):
 
 def lazy_vtkPOpenFOAMReader():
     """Lazy import of the :vtk:`vtkPOpenFOAMReader`."""
-    from vtkmodules.vtkIOParallel import vtkPOpenFOAMReader
-    from vtkmodules.vtkParallelCore import vtkDummyController
+    from vtkmodules.vtkIOParallel import vtkPOpenFOAMReader  # noqa: PLC0415
+    from vtkmodules.vtkParallelCore import vtkDummyController  # noqa: PLC0415
 
     # Workaround waiting for the fix to be upstream (MR 9195 gitlab.kitware.com/vtk/vtk)
     reader = vtkPOpenFOAMReader()
@@ -421,7 +421,7 @@ def read(self):
             PyVista Dataset.
 
         """
-        from pyvista.core.filters import _update_alg  # avoid circular import
+        from pyvista.core.filters import _update_alg  # avoid circular import  # noqa: PLC0415
 
         _update_alg(self.reader, progress_bar=self._progress_bar, message=self._progress_msg)
         data = wrap(self.reader.GetOutputDataObject(0))
@@ -2674,8 +2674,8 @@ def GetProgress(self):
 
     def Update(self) -> None:
         """Read the GIF and store internally to `_data_object`."""
-        from PIL import Image
-        from PIL import ImageSequence
+        from PIL import Image  # noqa: PLC0415
+        from PIL import ImageSequence  # noqa: PLC0415
 
         img = Image.open(self._filename)
         self._data_object = pyvista.ImageData(dimensions=(img.size[0], img.size[1], 1))
@@ -2875,7 +2875,7 @@ def read(self, grid: bool = True):  # noqa: FBT001, FBT002
             Output as a grid if ``True``, otherwise return the polydata.
 
         """
-        from pyvista.core.filters import _update_alg  # avoid circular import
+        from pyvista.core.filters import _update_alg  # avoid circular import  # noqa: PLC0415
 
         _update_alg(self.reader, progress_bar=self._progress_bar, message=self._progress_msg)
         data = (
---FILE---
@@ -113,7 +113,7 @@ def _state(self, state: T) -> None:
 
     @final
     def _validate_state(self, state: T) -> T:
-        from pyvista import _validation
+        from pyvista import _validation  # noqa: PLC0415
 
         _validation.check_contains(self._valid_states, must_contain=state, name='state')
         return state
@@ -298,13 +298,13 @@ class _vtkSnakeCase(_StateManager[_VtkSnakeCaseOptions]):  # noqa: N801
 
     @property
     def _state(self) -> _VtkSnakeCaseOptions:
-        import pyvista as pv
+        import pyvista as pv  # noqa: PLC0415
 
         return pv._VTK_SNAKE_CASE_STATE
 
     @_state.setter
     def _state(self, state: _VtkSnakeCaseOptions) -> None:
-        import pyvista as pv
+        import pyvista as pv  # noqa: PLC0415
 
         pv._VTK_SNAKE_CASE_STATE = state
 
---FILE---
@@ -2418,7 +2418,7 @@ def as_rotation(
 
         """
         try:
-            from scipy.spatial.transform import Rotation
+            from scipy.spatial.transform import Rotation  # noqa: PLC0415
         except ImportError:
             msg = "The 'scipy' package must be installed to use `as_rotation`"
             raise ImportError(msg)
---FILE---
@@ -82,7 +82,7 @@ def text_3d(string, depth=0.5):
     :ref:`create_pixel_art_example`
 
     """
-    from vtkmodules.vtkRenderingFreeType import vtkVectorText
+    from vtkmodules.vtkRenderingFreeType import vtkVectorText  # noqa: PLC0415
 
     vec_text = vtkVectorText()
     vec_text.SetText(string)
---FILE---
@@ -46,7 +46,7 @@ def __getattr__(name):
         ``pyvista.utilities``.
 
     """
-    from pyvista.core.errors import PyVistaDeprecationWarning
+    from pyvista.core.errors import PyVistaDeprecationWarning  # noqa: PLC0415
 
     for module in _MODULES:
         feature, import_path = _try_import(module, name)
---FILE---
@@ -302,7 +302,7 @@ class _SingleFile(_SingleFilePropsProtocol):
     """Wrap a single file."""
 
     def __init__(self, path):
-        from pyvista.examples.downloads import USER_DATA_PATH
+        from pyvista.examples.downloads import USER_DATA_PATH  # noqa: PLC0415
 
         self._path = (
             path if path is None or os.path.isabs(path) else os.path.join(USER_DATA_PATH, path)
@@ -426,12 +426,12 @@ def __init__(
     ):
         _SingleFile.__init__(self, path)
 
-        from pyvista.examples.downloads import SOURCE
-        from pyvista.examples.downloads import USER_DATA_PATH
-        from pyvista.examples.downloads import _download_archive_file_or_folder
-        from pyvista.examples.downloads import download_file
-        from pyvista.examples.downloads import file_from_files
-        from pyvista.examples.examples import dir_path
+        from pyvista.examples.downloads import SOURCE  # noqa: PLC0415
+        from pyvista.examples.downloads import USER_DATA_PATH  # noqa: PLC0415
+        from pyvista.examples.downloads import _download_archive_file_or_folder  # noqa: PLC0415
+        from pyvista.examples.downloads import download_file  # noqa: PLC0415
+        from pyvista.examples.downloads import file_from_files  # noqa: PLC0415
+        from pyvista.examples.examples import dir_path  # noqa: PLC0415
 
         if Path(path).is_absolute():
             # Absolute path must point to a built-in dataset
---FILE---
@@ -28,6 +28,7 @@
 import os
 from pathlib import Path
 from pathlib import PureWindowsPath
+import pickle
 import shutil
 import sys
 from typing import cast
@@ -5530,8 +5531,6 @@ def download_osmnx_graph(load=True):  # noqa: FBT002
 
 
 def _osmnx_graph_read_func(filename):
-    import pickle
-
     return pickle.load(Path(filename).open('rb'))
 
 
@@ -7993,7 +7992,7 @@ def import_colors_dict(module_path):
             module = importlib.util.module_from_spec(spec)
             sys.modules[spec.name] = module
             spec.loader.exec_module(module)  # type:ignore[union-attr]
-            from colors import colors
+            from colors import colors  # noqa: PLC0415
 
             return dict(sorted(colors.items()))
         else:
---FILE---
@@ -15,7 +15,7 @@ def _download_dataset_texture(
 ):
     dataset = _download_dataset(loader, load=load)
     if texture:
-        from pyvista.plotting.texture import Texture
+        from pyvista.plotting.texture import Texture  # noqa: PLC0415
 
         return Texture(dataset)  # type: ignore[abstract]
     return dataset
---FILE---
@@ -47,7 +47,7 @@ def _validate_jupyter_backend(
 
     if backend in ['server', 'client', 'trame', 'html']:
         try:
-            from pyvista.trame.jupyter import show_trame as show_trame
+            from pyvista.trame.jupyter import show_trame as show_trame  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Please install trame dependencies: pip install "pyvista[jupyter]"'
             raise ImportError(msg)
---FILE---
@@ -48,7 +48,7 @@ def handle_plotter(
 
     try:
         if backend in ['server', 'client', 'trame', 'html']:
-            from pyvista.trame.jupyter import show_trame
+            from pyvista.trame.jupyter import show_trame  # noqa: PLC0415
 
             return show_trame(plotter, mode=backend, **kwargs)
 
@@ -65,7 +65,7 @@ def show_static_image(
     screenshot: str | Path | io.BytesIO | bool | None,  # noqa: FBT001
 ) -> Image:  # numpydoc ignore=RT01
     """Display a static image to be displayed within a jupyter notebook."""
-    import PIL.Image
+    import PIL.Image  # noqa: PLC0415
 
     if plotter.last_image is None:
         # Must render here, otherwise plotter will segfault.
---FILE---
@@ -251,7 +251,7 @@ def __init__(  # noqa: PLR0917
         if culling is not None:
             self.culling = culling
         if vtk_version_info < (9, 3) and edge_opacity is not None:  # pragma: no cover
-            import warnings
+            import warnings  # noqa: PLC0415
 
             warnings.warn(
                 '`edge_opacity` cannot be used under VTK v9.3.0. '
@@ -1186,7 +1186,7 @@ def anisotropy(self) -> float:  # numpydoc ignore=RT01
 
         """
         if not hasattr(self, 'GetAnisotropy'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Anisotropy requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
@@ -1195,7 +1195,7 @@ def anisotropy(self) -> float:  # numpydoc ignore=RT01
     @anisotropy.setter
     def anisotropy(self, value: float):
         if not hasattr(self, 'SetAnisotropy'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Anisotropy requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
@@ -1226,7 +1226,7 @@ def plot(self, **kwargs) -> None:
         >>> prop.plot()
 
         """
-        from pyvista import examples  # avoid circular import
+        from pyvista import examples  # avoid circular import  # noqa: PLC0415
 
         before_close_callback = kwargs.pop('before_close_callback', None)
 
@@ -1262,7 +1262,7 @@ def copy(self) -> Property:
 
     def __repr__(self):
         """Representation of this property."""
-        from pyvista.core.errors import VTKVersionError
+        from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
         props = [
             f'{type(self).__name__} ({hex(id(self))})',
---FILE---
@@ -32,7 +32,7 @@ def __init__(  # noqa: PLR0917
     ):
         """Initialize BackgroundRenderer with an image."""
         # avoiding circular import
-        from . import _vtk
+        from . import _vtk  # noqa: PLC0415
 
         # read the image first as we don't need to create a render if
         # the image path is invalid
---FILE---
@@ -495,7 +495,7 @@ def __getitem__(self, index):
 
     def __len__(self):
         """Return the number of blocks in this dataset."""
-        from pyvista import MultiBlock  # avoid circular
+        from pyvista import MultiBlock  # avoid circular  # noqa: PLC0415
 
         # start with 1 as there is always a composite dataset and this is the
         # root of the tree
---FILE---
@@ -14,6 +14,7 @@
 import ctypes
 from functools import wraps
 import io
+from itertools import cycle
 import logging
 import os
 from pathlib import Path
@@ -502,7 +503,7 @@ def import_gltf(self, filename: str | Path, set_camera: bool = True) -> None:  #
             raise FileNotFoundError(msg)
 
         # lazy import here to avoid importing unused modules
-        from vtkmodules.vtkIOImport import vtkGLTFImporter
+        from vtkmodules.vtkIOImport import vtkGLTFImporter  # noqa: PLC0415
 
         importer = vtkGLTFImporter()
         if pyvista.vtk_version_info < (9, 2, 2):  # pragma no cover
@@ -536,7 +537,7 @@ def import_vrml(self, filename: str | Path) -> None:
         See :ref:`load_vrml_example` for a full example using this method.
 
         """
-        from vtkmodules.vtkIOImport import vtkVRMLImporter
+        from vtkmodules.vtkIOImport import vtkVRMLImporter  # noqa: PLC0415
 
         filename = Path(filename).expanduser().resolve()
         if not filename.is_file():
@@ -572,7 +573,7 @@ def import_3ds(self, filename: str | Path) -> None:
         >>> pl.show()
 
         """
-        from vtkmodules.vtkIOImport import vtk3DSImporter
+        from vtkmodules.vtkIOImport import vtk3DSImporter  # noqa: PLC0415
 
         filename = Path(filename).expanduser().resolve()
         if not Path(filename).is_file():
@@ -619,7 +620,7 @@ def import_obj(self, filename: str | Path, filename_mtl: str | Path | None = Non
         >>> pl.show(cpos='xy')
 
         """
-        from vtkmodules.vtkIOImport import vtkOBJImporter
+        from vtkmodules.vtkIOImport import vtkOBJImporter  # noqa: PLC0415
 
         filename = Path(filename).expanduser().resolve()
         if not filename.is_file():
@@ -677,7 +678,7 @@ def export_html(self, filename: str | Path | None) -> io.StringIO | None:
 
         """
         try:
-            from trame_vtk.tools.vtksz2html import write_html
+            from trame_vtk.tools.vtksz2html import write_html  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Please install trame dependencies: pip install "pyvista[jupyter]"'
             raise ImportError(msg)
@@ -725,9 +726,9 @@ def export_vtksz(
 
         """
         try:
-            from pyvista.trame import PyVistaLocalView
-            from pyvista.trame.jupyter import elegantly_launch
-            from pyvista.trame.views import get_server
+            from pyvista.trame import PyVistaLocalView  # noqa: PLC0415
+            from pyvista.trame.jupyter import elegantly_launch  # noqa: PLC0415
+            from pyvista.trame.views import get_server  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Please install trame dependencies: pip install "pyvista[jupyter]"'
             raise ImportError(msg)
@@ -824,7 +825,7 @@ def export_gltf(  # noqa: PLR0917
             msg = 'This plotter has been closed and is unable to export the scene.'
             raise RuntimeError(msg)
 
-        from vtkmodules.vtkIOExport import vtkGLTFExporter
+        from vtkmodules.vtkIOExport import vtkGLTFExporter  # noqa: PLC0415
 
         # rotate scene to gltf compatible view
         renamed_arrays = []  # any renamed normal arrays
@@ -908,7 +909,7 @@ def export_vrml(self, filename: str | Path) -> None:
         >>> pl.export_vrml('sample')  # doctest:+SKIP
 
         """
-        from vtkmodules.vtkIOExport import vtkVRMLExporter
+        from vtkmodules.vtkIOExport import vtkVRMLExporter  # noqa: PLC0415
 
         if self.render_window is None:
             msg = 'This plotter has been closed and cannot be shown.'
@@ -1216,7 +1217,7 @@ def _to_pos(elevation: float, azimuth: float) -> tuple[float, float, float]:
 
     def disable_3_lights(self) -> None:
         """Please use ``enable_lightkit``, this method has been deprecated."""
-        from pyvista.core.errors import DeprecationError
+        from pyvista.core.errors import DeprecationError  # noqa: PLC0415
 
         msg = 'DEPRECATED: Please use ``enable_lightkit``'
         raise DeprecationError(msg)
@@ -4404,8 +4405,6 @@ def add_volume(  # noqa: PLR0917
             name = f'{type(volume).__name__}({volume.memory_address})'
 
         if isinstance(volume, pyvista.MultiBlock):
-            from itertools import cycle
-
             cycler = cycle(['Reds', 'Greens', 'Blues', 'Greys', 'Oranges', 'Purples'])
             # Now iteratively plot each element of the multiblock dataset
             actors = []
@@ -5324,7 +5323,7 @@ def open_movie(
 
         """
         try:
-            from imageio import get_writer
+            from imageio import get_writer  # noqa: PLC0415
         except ModuleNotFoundError:  # pragma: no cover
             msg = 'Install imageio to use `open_movie` with:\n\n   pip install imageio'
             raise ModuleNotFoundError(msg) from None
@@ -5402,8 +5401,8 @@ def open_gif(  # noqa: PLR0917
 
         """
         try:
-            from imageio import __version__
-            from imageio import get_writer
+            from imageio import __version__  # noqa: PLC0415
+            from imageio import get_writer  # noqa: PLC0415
         except ModuleNotFoundError:  # pragma: no cover
             msg = 'Install imageio to use `open_gif` with:\n\n   pip install imageio'
             raise ModuleNotFoundError(msg) from None
@@ -5848,7 +5847,7 @@ def add_point_labels(  # noqa: PLR0917
         points, algo = algorithm_to_mesh_handler(points)
         if algo is not None:
             if pyvista.vtk_version_info < (9, 1):  # pragma: no cover
-                from pyvista.core.errors import VTKVersionError
+                from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
                 msg = 'To use vtkAlgorithms with `add_point_labels` requires VTK 9.1 or later.'
                 raise VTKVersionError(msg)
@@ -6158,7 +6157,7 @@ def _save_image(
             raise ValueError(msg)
         # write screenshot to file if requested
         if isinstance(filename, (str, Path, io.BytesIO)):
-            from PIL import Image
+            from PIL import Image  # noqa: PLC0415
 
             if isinstance(filename, (str, Path)):
                 filename = Path(filename)
@@ -6225,7 +6224,7 @@ def save_graphic(  # noqa: PLR0917
         >>> pl.save_graphic('img.svg')  # doctest:+SKIP
 
         """
-        from vtkmodules.vtkIOExportGL2PS import vtkGL2PSExporter
+        from vtkmodules.vtkIOExportGL2PS import vtkGL2PSExporter  # noqa: PLC0415
 
         if self.render_window is None:
             msg = 'This plotter is closed and unable to save a screenshot.'
@@ -6521,7 +6520,7 @@ def orbit_on_path(  # noqa: PLR0917
 
         if progress_bar:
             try:
-                from tqdm import tqdm
+                from tqdm import tqdm  # noqa: PLC0415
             except ImportError:  # pragma: no cover
                 msg = 'Please install `tqdm` to use ``progress_bar=True``'
                 raise ImportError(msg)
@@ -6572,7 +6571,7 @@ def export_obj(self, filename: str | Path) -> None:
         >>> pl.export_obj('scene.obj')  # doctest:+SKIP
 
         """
-        from vtkmodules.vtkIOExport import vtkOBJExporter
+        from vtkmodules.vtkIOExport import vtkOBJExporter  # noqa: PLC0415
 
         if self.render_window is None:
             msg = 'This plotter must still have a render window open.'
@@ -7241,7 +7240,7 @@ def fun(plotter):
 
         jupyter_disp = None
         if self.notebook:
-            from pyvista.jupyter.notebook import handle_plotter
+            from pyvista.jupyter.notebook import handle_plotter  # noqa: PLC0415
 
             if jupyter_backend is None:
                 jupyter_backend = self._theme.jupyter_backend
@@ -7333,7 +7332,7 @@ def fun(plotter):
         if jupyter_disp is not None and not return_viewer:
             # Default behaviour is to display the Jupyter viewer
             try:
-                from IPython import display
+                from IPython import display  # noqa: PLC0415
             except ImportError:  # pragma: no cover
                 msg = 'Install IPython to display an image in a notebook'
                 raise ImportError(msg)
---FILE---
@@ -573,7 +573,7 @@ class _Prop3DMixin(ABC):
     """
 
     def __init__(self) -> None:
-        from pyvista import Actor  # Avoid circular import
+        from pyvista import Actor  # Avoid circular import  # noqa: PLC0415
 
         self._prop3d = Actor()
 
---FILE---
@@ -592,7 +592,7 @@ def wrap(self) -> Texture.WrapType:  # numpydoc ignore=RT01
 
         """
         if not hasattr(self, 'GetWrap'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = '`wrap` requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
@@ -602,7 +602,7 @@ def wrap(self) -> Texture.WrapType:  # numpydoc ignore=RT01
     @wrap.setter
     def wrap(self, value: Texture.WrapType | int):
         if not hasattr(self, 'SetWrap'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = '`wrap` requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
---FILE---
@@ -131,7 +131,7 @@ def set_plot_theme(theme):
     >>> pv.set_plot_theme('paraview')
 
     """
-    import pyvista
+    import pyvista  # noqa: PLC0415
 
     if isinstance(theme, str):
         theme = theme.lower()
@@ -2129,7 +2129,7 @@ def jupyter_backend(
 
     @jupyter_backend.setter
     def jupyter_backend(self, backend: str):
-        from pyvista.jupyter import _validate_jupyter_backend
+        from pyvista.jupyter import _validate_jupyter_backend  # noqa: PLC0415
 
         self._jupyter_backend = _validate_jupyter_backend(backend)
 
---FILE---
@@ -669,7 +669,7 @@ def opacity_transfer_function(  # noqa: PLR0917
                 if not interpolate:
                     msg = 'No interpolation.'
                     raise ValueError(msg)
-                from scipy.interpolate import interp1d
+                from scipy.interpolate import interp1d  # noqa: PLC0415
 
                 f = interp1d(xo, mapping, kind=kind)
                 vals = f(xx)
@@ -747,7 +747,7 @@ def check_matplotlib_vtk_compatibility():
         If the versions of VTK and Matplotlib cannot be checked.
 
     """
-    import matplotlib as mpl
+    import matplotlib as mpl  # noqa: PLC0415
 
     mpl_vers = tuple(map(int, mpl.__version__.split('.')[:2]))
     if pyvista.vtk_version_info <= (9, 2, 2):
---FILE---
@@ -221,10 +221,10 @@ def compare_images(  # noqa: PLR0917
     >>> pv.compare_images(img1, img2)  # doctest:+SKIP
 
     """
-    from pyvista import ImageData
-    from pyvista import Plotter
-    from pyvista import read
-    from pyvista import wrap
+    from pyvista import ImageData  # noqa: PLC0415
+    from pyvista import Plotter  # noqa: PLC0415
+    from pyvista import read  # noqa: PLC0415
+    from pyvista import wrap  # noqa: PLC0415
 
     def to_img(img):
         if isinstance(img, ImageData):  # pragma: no cover
---FILE---
@@ -39,8 +39,8 @@ def html_rst(
     srcsetpaths=None,
 ):  # pragma: no cover  # numpydoc ignore=PR01,RT01
     """Generate reST for viewer with exported scene."""
-    from sphinx_gallery.scrapers import _get_srcset_st
-    from sphinx_gallery.scrapers import figure_rst
+    from sphinx_gallery.scrapers import _get_srcset_st  # noqa: PLC0415
+    from sphinx_gallery.scrapers import figure_rst  # noqa: PLC0415
 
     if srcsetpaths is None:
         # this should never happen, but figure_rst is public, so
@@ -161,7 +161,7 @@ def __call__(self, block, block_vars, gallery_conf):  # noqa: ARG002
         Called by sphinx-gallery.
 
         """
-        from sphinx_gallery.scrapers import figure_rst
+        from sphinx_gallery.scrapers import figure_rst  # noqa: PLC0415
 
         if not pyvista.BUILDING_GALLERY:
             raise RuntimeError(BUILDING_GALLERY_ERROR_MSG)
---FILE---
@@ -51,7 +51,7 @@ def start_xvfb(wait=3, window_size=None):
         PyVistaDeprecationWarning,
     )
 
-    from pyvista import global_theme
+    from pyvista import global_theme  # noqa: PLC0415
 
     if os.name != 'posix':
         msg = '`start_xvfb` is only supported on Linux'
---FILE---
@@ -170,9 +170,9 @@ def __init__(  # noqa: PLR0917
         gpu=True,  # noqa: FBT002
     ):
         """Generate a :class:`scooby.Report` instance."""
-        from vtkmodules.vtkRenderingCore import vtkRenderWindow
+        from vtkmodules.vtkRenderingCore import vtkRenderWindow  # noqa: PLC0415
 
-        from pyvista.plotting.tools import check_math_text_support
+        from pyvista.plotting.tools import check_math_text_support  # noqa: PLC0415
 
         # Mandatory packages
         core = ['pyvista', 'vtk', 'numpy', 'matplotlib', 'scooby', 'pooch', 'pillow']
---FILE---
@@ -421,7 +421,7 @@ def handler(viewer, src, **kwargs):
     )
 
     if jupyter_extension_enabled:  # pragma: no cover
-        from trame_client.ui.core import iframe_url_builder_jupyter_extension
+        from trame_client.ui.core import iframe_url_builder_jupyter_extension  # noqa: PLC0415
 
         iframe_attrs = iframe_url_builder_jupyter_extension(viewer.layout)
         src = iframe_attrs['src']
@@ -466,7 +466,7 @@ def elegantly_launch(*args, **kwargs):  # numpydoc ignore=PR01
 
     """
     try:
-        import nest_asyncio
+        import nest_asyncio  # noqa: PLC0415
     except ImportError:
         msg = (
             'Please install `nest_asyncio` to automagically launch the trame server '
---FILE---
@@ -51,8 +51,6 @@ def __getattr__(name):
         pyvista.utilities.
 
     """
-    from pyvista.core.errors import PyVistaDeprecationWarning
-
     try:
         return globals()[name]
     except KeyError:
@@ -74,6 +72,8 @@ def __getattr__(name):
         f'as: `{import_path}`.'
     )
 
+    from pyvista.core.errors import PyVistaDeprecationWarning  # noqa: PLC0415
+
     warnings.warn(
         message,
         PyVistaDeprecationWarning,
---FILE---
@@ -631,7 +631,7 @@ def _shape_is_allowed(a: _Shape, b: _Shape) -> bool:
     if not isinstance(shape, list):
         shape = [shape]
 
-    array_shape = np.shape(array)
+    array_shape = np.shape(_cast_to_numpy(array))
     for input_shape in shape:
         valid_shape = _validate_shape_value(input_shape)
         if _shape_is_allowed(array_shape, valid_shape):
---FILE---
@@ -396,7 +396,6 @@ ignore = [
   'ISC001',  # May cause conflicts when used with the formatter
   'N806',
   'PERF203', # https://github.com/pyvista/pyvista/pull/6037
-  'PLC0415',
   'PLR0912', # Too many branches
   'PLR0913', # Too many arguments in function definition
   'PLR0915', # Too many statements
@@ -412,15 +411,15 @@ ignore = [
   'SIM118',  # https://github.com/pyvista/pyvista/pull/5837
   'TRY301',  # https://github.com/pyvista/pyvista/pull/7572
 ]
-unfixable = ['F401']
+unfixable = ['F401', 'PLC0415']
 
 [tool.ruff.lint.flake8-comprehensions]
 allow-dict-calls-with-keyword-arguments = true
 
 [tool.ruff.lint.per-file-ignores]
 # TODO: Add annotations to any files with 'ANN' ignores listed below
 '__init__.py' = ['PLC0414']
-'doc/*' = ['ANN', 'INP']
+'doc/*' = ['ANN', 'INP', 'PLC0415']
 'doc/source/make_tables.py' = [
   'D101',
   'D102',
@@ -430,16 +429,17 @@ allow-dict-calls-with-keyword-arguments = true
   'PTH123',
   'T20',
 ]
-'examples*' = ['ANN', 'INP']
+'examples*' = ['ANN', 'INP', 'PLC0415']
 'examples/*' = [
-  'B015',   # https://github.com/pyvista/pyvista/pull/6014
-  'B018',   # https://github.com/pyvista/pyvista/pull/6019
+  'B015',    # https://github.com/pyvista/pyvista/pull/6014
+  'B018',    # https://github.com/pyvista/pyvista/pull/6019
   'D102',
   'D103',
   'D205',
   'D212',
   'D400',
   'D415',
+  'PLC0415', # https://github.com/pyvista/pyvista/pull/7676
   'SIM115',
   'T20',
 ]
@@ -452,6 +452,7 @@ allow-dict-calls-with-keyword-arguments = true
 'pyvista/core/_validation/_cast_array.py' = ['ANN']
 'pyvista/core/_validation/validate.py' = ['ANN202']
 'pyvista/core/_vtk_core.py' = ['ANN', 'PLC0414']
+'pyvista/core/dataobject.py' = ['PLC0415']
 'pyvista/core/errors.py' = ['ANN']
 'pyvista/core/filters/*' = ['ANN', 'PYI019']
 'pyvista/core/objects.py' = ['ANN']
@@ -508,7 +509,7 @@ allow-dict-calls-with-keyword-arguments = true
 'pyvista/plotting/prop_collection.py' = ['ANN']
 'pyvista/plotting/render_passes.py' = ['ANN']
 'pyvista/plotting/render_window_interactor.py' = ['ANN']
-'pyvista/plotting/renderer.py' = ['ANN']
+'pyvista/plotting/renderer.py' = ['ANN', 'PLC0415']
 'pyvista/plotting/renderers.py' = ['ANN']
 'pyvista/plotting/scalar_bars.py' = ['ANN']
 'pyvista/plotting/text.py' = ['ANN']
@@ -519,11 +520,11 @@ allow-dict-calls-with-keyword-arguments = true
 'pyvista/plotting/utilities/algorithms.py' = ['N802', 'N803']
 'pyvista/plotting/volume.py' = ['ANN']
 'pyvista/plotting/volume_property.py' = ['ANN']
-'pyvista/plotting/widgets.py' = ['ANN']
+'pyvista/plotting/widgets.py' = ['ANN', 'PLC0415']
 'pyvista/report.py' = ['ANN']
 'pyvista/trame/*' = ['ANN', 'FBT', 'PLR0917']
 'pyvista/utilities/*' = ['ANN', 'F401'] # deprecated modules
-'tests/*' = ['ANN', 'D', 'FBT', 'INP', 'PLR0917', 'T20']
+'tests/*' = ['ANN', 'D', 'FBT', 'INP', 'PLC0415', 'PLR0917', 'T20']
 'tests/examples/test_dataset_loader.py' = [
   'PTH102',
   'PTH107',
---FILE---
@@ -104,8 +104,8 @@ def __getattr__(name):
         If the attribute is not found.
 
     """
-    import importlib
-    import inspect
+    import importlib  # noqa: PLC0415
+    import inspect  # noqa: PLC0415
 
     allow = {
         'demos',
@@ -119,7 +119,7 @@ def __getattr__(name):
 
     # avoid recursive import
     if 'pyvista.plotting' not in sys.modules:
-        import pyvista.plotting  # noqa: F401
+        import pyvista.plotting  # noqa: F401, PLC0415
 
     try:
         feature = inspect.getattr_static(sys.modules['pyvista.plotting'], name)
---FILE---
@@ -13,6 +13,8 @@
 
 from typing_extensions import ParamSpec
 
+from pyvista._version import version_info
+
 _MAX_POSITIONAL_ARGS = 3  # Should match value in pyproject.toml
 
 
@@ -59,8 +61,6 @@ def _deprecate_positional_args(
     """
 
     def _inner_deprecate_positional_args(f: Callable[P, T]) -> Callable[P, T]:
-        from pyvista._version import version_info
-
         def qualified_name() -> str:
             return f.__qualname__ if hasattr(f, '__qualname__') else f.__name__
 
@@ -225,7 +225,7 @@ def call_site() -> str:
                         return f'{file}:{frame.lineno}'
 
                     def warn_positional_args() -> None:
-                        from pyvista.core.errors import PyVistaDeprecationWarning
+                        from pyvista.core.errors import PyVistaDeprecationWarning  # noqa: PLC0415
 
                         msg = (
                             f'\n{call_site()}: '
---FILE---
@@ -708,7 +708,7 @@ def validate_transform3x3(
             pass
         except TypeError:
             try:
-                from scipy.spatial.transform import Rotation
+                from scipy.spatial.transform import Rotation  # noqa: PLC0415
             except ModuleNotFoundError:  # pragma: no cover
                 pass
             else:
@@ -1277,7 +1277,7 @@ def _validate_color_sequence(
 
     If `n_colors` is None, no broadcasting or length-checking is performed.
     """
-    from pyvista.plotting.colors import Color
+    from pyvista.plotting.colors import Color  # noqa: PLC0415
 
     try:
         # Assume we have one color
---FILE---
@@ -578,7 +578,7 @@ class vtkPythonItem:  # type: ignore[no-redef]  # noqa: N801
 
         def __init__(self):  # pragma: no cover
             """Raise version error on init."""
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Chart backgrounds require the vtkPythonContext2D module'
             raise VTKVersionError(msg)
@@ -676,7 +676,7 @@ def check_attribute(target, attr):
         if vtk_version_info >= (9, 4) and sys.meta_path is not None:
             # Raise error if accessing attributes from VTK's pythonic snake_case API
 
-            import pyvista as pv
+            import pyvista as pv  # noqa: PLC0415
 
             state = pv._VTK_SNAKE_CASE_STATE
             if state != 'allow':
---FILE---
@@ -1175,7 +1175,7 @@ def gaussian_splatting(  # type: ignore[misc]
         >>> threshed.plot(opacity=0.5, show_scalar_bar=False)
 
         """
-        from pyvista.core import _validation
+        from pyvista.core import _validation  # noqa: PLC0415
 
         _validation.check_range(radius, [0.0, 1.0], name='radius')
         dimensions_ = _validation.validate_array3(dimensions, name='dimensions')
@@ -3606,7 +3606,7 @@ def plot_over_line(  # type: ignore[misc]  # noqa: PLR0917
         See the :ref:`plot_over_line_example` example.
 
         """
-        from matplotlib import pyplot as plt
+        from matplotlib import pyplot as plt  # noqa: PLC0415
 
         # Sample on line
         sampled = DataSetFilters.sample_over_line(
@@ -3959,7 +3959,7 @@ def plot_over_circular_arc(  # type: ignore[misc]  # noqa: PLR0917
         ... )  # doctest:+SKIP
 
         """
-        from matplotlib import pyplot as plt
+        from matplotlib import pyplot as plt  # noqa: PLC0415
 
         # Sample on circular arc
         sampled = DataSetFilters.sample_over_circular_arc(
@@ -4100,7 +4100,7 @@ def plot_over_circular_arc_normal(  # type: ignore[misc]  # noqa: PLR0917
         ... )  # doctest:+SKIP
 
         """
-        from matplotlib import pyplot as plt
+        from matplotlib import pyplot as plt  # noqa: PLC0415
 
         # Sample on circular arc
         sampled = DataSetFilters.sample_over_circular_arc_normal(
@@ -7236,10 +7236,10 @@ def color_labels(  # type: ignore[misc]
 
         """
         # Lazy import since these are from plotting module
-        import matplotlib.colors
+        import matplotlib.colors  # noqa: PLC0415
 
-        from pyvista.core._validation.validate import _validate_color_sequence
-        from pyvista.plotting.colors import get_cmap_safe
+        from pyvista.core._validation.validate import _validate_color_sequence  # noqa: PLC0415
+        from pyvista.plotting.colors import get_cmap_safe  # noqa: PLC0415
 
         def _local_validate_color_sequence(
             seq: ColorLike | Sequence[ColorLike],
---FILE---
@@ -995,7 +995,7 @@ def contour_labeled(  # noqa: PLR0917
         )
 
         if not hasattr(_vtk, 'vtkSurfaceNets3D'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Surface nets 3D require VTK 9.3.0 or newer.'
             raise VTKVersionError(msg)
@@ -1601,7 +1601,7 @@ def _is_small_number(num) -> bool | np.bool_:
                 alg_.SmoothingOff()
 
         if not hasattr(_vtk, 'vtkSurfaceNets3D'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Surface nets 3D require VTK 9.3.0 or newer.'
             raise VTKVersionError(msg)
---FILE---
@@ -2616,7 +2616,7 @@ def multi_ray_trace(  # type:ignore[misc]  # noqa: PLR0917
             raise NotAllTrianglesError(msg)
 
         try:
-            import trimesh
+            import trimesh  # noqa: PLC0415
 
             if not trimesh.ray.has_embree:
                 raise ImportError
---FILE---
@@ -141,7 +141,7 @@ def clean(  # noqa: PLR0917
 
         """
         try:
-            from vtkmodules.vtkFiltersCore import vtkStaticCleanUnstructuredGrid
+            from vtkmodules.vtkFiltersCore import vtkStaticCleanUnstructuredGrid  # noqa: PLC0415
         except ImportError:  # pragma no cover
             msg = 'UnstructuredGrid.clean requires VTK >= 9.2.2'
             raise VTKVersionError(msg) from None
---FILE---
@@ -335,7 +335,7 @@ def to_pandas(self):
 
         """
         try:
-            import pandas as pd
+            import pandas as pd  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Install ``pandas`` to use this feature.'
             raise ImportError(msg)
---FILE---
@@ -875,7 +875,7 @@ def set_default_active_vectors(mesh: pyvista.DataSet) -> _ActiveArrayExistsInfoT
         The field and name of the active array.
 
     """
-    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple
+    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple  # noqa: PLC0415
 
     if mesh.active_vectors_name is None:
         point_data = mesh.point_data
@@ -943,7 +943,7 @@ def set_default_active_scalars(mesh: pyvista.DataSet) -> _ActiveArrayExistsInfoT
         The field and name of the active array.
 
     """
-    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple
+    from pyvista.core.dataset import _ActiveArrayExistsInfoTuple  # noqa: PLC0415
 
     if mesh.active_scalars_name is None:
         point_data = mesh.point_data
---FILE---
@@ -170,7 +170,7 @@ def create_mixed_cells(mixed_cell_dict, nr_points=None):
     ... )
 
     """
-    from .cell_type_helper import enum_cell_type_nr_points_map
+    from .cell_type_helper import enum_cell_type_nr_points_map  # noqa: PLC0415
 
     if not np.all([k in enum_cell_type_nr_points_map for k in mixed_cell_dict.keys()]):
         msg = 'Found unknown or unsupported VTK cell type in your requested cells'
@@ -260,7 +260,7 @@ def get_mixed_cells(vtkobj):
         like VTK_POLYGON.
 
     """
-    from .cell_type_helper import enum_cell_type_nr_points_map
+    from .cell_type_helper import enum_cell_type_nr_points_map  # noqa: PLC0415
 
     return_dict = {}  # type: ignore[var-annotated]
 
---FILE---
@@ -37,7 +37,7 @@ def linkcode_resolve(domain: str, info: dict[str, str], edit: bool = False) -> s
     Adapted from mne (mne/utils/docs.py), which was adapted from SciPy (doc/source/conf.py).
 
     """
-    import pyvista
+    import pyvista  # noqa: PLC0415
 
     if domain != 'py':
         return None
---FILE---
@@ -836,7 +836,7 @@ def sample_function(  # noqa: PLR0917
 
     """
     # internal import to avoide circular dependency
-    from pyvista.core.filters import _update_alg
+    from pyvista.core.filters import _update_alg  # noqa: PLC0415
 
     samp = _vtk.vtkSampleFunction()
     samp.SetImplicitFunction(function)
---FILE---
@@ -152,9 +152,9 @@ def set_vtkwriter_mode(vtk_writer: _VTKWriterType, use_binary: bool = True) -> _
         The configured vtk writer instance.
 
     """
-    from vtkmodules.vtkIOGeometry import vtkSTLWriter
-    from vtkmodules.vtkIOLegacy import vtkDataWriter
-    from vtkmodules.vtkIOPLY import vtkPLYWriter
+    from vtkmodules.vtkIOGeometry import vtkSTLWriter  # noqa: PLC0415
+    from vtkmodules.vtkIOLegacy import vtkDataWriter  # noqa: PLC0415
+    from vtkmodules.vtkIOPLY import vtkPLYWriter  # noqa: PLC0415
 
     if isinstance(vtk_writer, (vtkDataWriter, vtkPLYWriter, vtkSTLWriter)):
         if use_binary:
@@ -291,7 +291,7 @@ def read(  # noqa: PLR0911, PLR0917
         if force_ext is not None:
             msg = 'This file was not able to be automatically read by pyvista.'
             raise OSError(msg)
-        from meshio._exceptions import ReadError
+        from meshio._exceptions import ReadError  # noqa: PLC0415
 
         try:
             return read_meshio(filename)
@@ -444,13 +444,13 @@ def read_exodus(  # noqa: PLR0917
     >>> data = pv.read_exodus('mymesh.exo')  # doctest:+SKIP
 
     """
-    from .helpers import wrap
+    from .helpers import wrap  # noqa: PLC0415
 
     # lazy import here to avoid loading module on import pyvista
     try:
-        from vtkmodules.vtkIOExodus import vtkExodusIIReader
+        from vtkmodules.vtkIOExodus import vtkExodusIIReader  # noqa: PLC0415
     except ImportError:
-        from vtk import vtkExodusIIReader  # type: ignore[no-redef]
+        from vtk import vtkExodusIIReader  # type: ignore[no-redef]  # noqa: PLC0415
 
     reader = vtkExodusIIReader()
     reader.SetFileName(str(filename))
@@ -945,7 +945,7 @@ def is_meshio_mesh(obj: object) -> bool:
 
     """
     try:
-        import meshio
+        import meshio  # noqa: PLC0415
 
         return isinstance(obj, meshio.Mesh)
     except ImportError:
@@ -972,11 +972,11 @@ def from_meshio(mesh: meshio.Mesh) -> UnstructuredGrid:
 
     """
     try:  # meshio<5.0 compatibility
-        from meshio.vtk._vtk import meshio_to_vtk_type
-        from meshio.vtk._vtk import vtk_type_to_numnodes
+        from meshio.vtk._vtk import meshio_to_vtk_type  # noqa: PLC0415
+        from meshio.vtk._vtk import vtk_type_to_numnodes  # noqa: PLC0415
     except ImportError:  # pragma: no cover
-        from meshio._vtk_common import meshio_to_vtk_type
-        from meshio.vtk._vtk_42 import vtk_type_to_numnodes
+        from meshio._vtk_common import meshio_to_vtk_type  # noqa: PLC0415
+        from meshio.vtk._vtk_42 import vtk_type_to_numnodes  # noqa: PLC0415
 
     if len(mesh.cells) == 0:
         # Empty mesh
@@ -1079,17 +1079,17 @@ def to_meshio(mesh: DataSet) -> meshio.Mesh:
 
     """
     try:
-        import meshio
+        import meshio  # noqa: PLC0415
 
     except ImportError:  # pragma: no cover
         msg = 'To use this feature install meshio with:\n\npip install meshio'
         raise ImportError(msg)
 
     try:  # for meshio<5.0 compatibility
-        from meshio.vtk._vtk import vtk_to_meshio_type
+        from meshio.vtk._vtk import vtk_to_meshio_type  # noqa: PLC0415
 
     except:  # pragma: no cover
-        from meshio._vtk_common import vtk_to_meshio_type
+        from meshio._vtk_common import vtk_to_meshio_type  # noqa: PLC0415
 
     # Cast to unstructured grid
     mesh = mesh.cast_to_unstructured_grid()
@@ -1223,7 +1223,7 @@ def read_meshio(filename: str | Path, file_format: str | None = None) -> meshio.
 
     """
     try:
-        import meshio
+        import meshio  # noqa: PLC0415
     except ImportError:  # pragma: no cover
         msg = 'To use this feature install meshio with:\n\npip install meshio'
         raise ImportError(msg)
@@ -1298,7 +1298,7 @@ def _try_imageio_imread(filename: str | Path) -> imageio.core.util.Array:
 
     """
     try:
-        from imageio.v2 import imread
+        from imageio.v2 import imread  # noqa: PLC0415
     except ModuleNotFoundError:  # pragma: no cover
         msg = (
             'Problem reading the image with VTK. Install imageio to try to read the '
---FILE---
@@ -1528,7 +1528,7 @@ def center(self: DiscSource, center: VectorLike[float]) -> None:
         if pyvista.vtk_version_info >= (9, 2):  # pragma: no cover
             self.SetCenter(*center)
         else:  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'To change vtkDiskSource with `center` requires VTK 9.2 or later.'
             raise VTKVersionError(msg)
@@ -1874,7 +1874,7 @@ def center(self: SphereSource, center: VectorLike[float]) -> None:
         if pyvista.vtk_version_info >= (9, 2):
             self.SetCenter(*center)
         else:  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'To change vtkSphereSource with `center` requires VTK 9.2 or later.'
             raise VTKVersionError(msg)
---FILE---
@@ -267,7 +267,7 @@ def __call__(self, obj, *args) -> None:  # noqa: ARG002
 
     def __enter__(self):
         """Enter event for ``with`` context."""
-        from tqdm import tqdm
+        from tqdm import tqdm  # noqa: PLC0415
 
         # check if in main thread
         if threading.current_thread().__class__.__name__ == '_MainThread':
---FILE---
@@ -40,8 +40,8 @@ def _lazy_vtk_instantiation(module_name, class_name):
 
 def lazy_vtkPOpenFOAMReader():
     """Lazy import of the :vtk:`vtkPOpenFOAMReader`."""
-    from vtkmodules.vtkIOParallel import vtkPOpenFOAMReader
-    from vtkmodules.vtkParallelCore import vtkDummyController
+    from vtkmodules.vtkIOParallel import vtkPOpenFOAMReader  # noqa: PLC0415
+    from vtkmodules.vtkParallelCore import vtkDummyController  # noqa: PLC0415
 
     # Workaround waiting for the fix to be upstream (MR 9195 gitlab.kitware.com/vtk/vtk)
     reader = vtkPOpenFOAMReader()
@@ -421,7 +421,7 @@ def read(self):
             PyVista Dataset.
 
         """
-        from pyvista.core.filters import _update_alg  # avoid circular import
+        from pyvista.core.filters import _update_alg  # avoid circular import  # noqa: PLC0415
 
         _update_alg(self.reader, progress_bar=self._progress_bar, message=self._progress_msg)
         data = wrap(self.reader.GetOutputDataObject(0))
@@ -2674,8 +2674,8 @@ def GetProgress(self):
 
     def Update(self) -> None:
         """Read the GIF and store internally to `_data_object`."""
-        from PIL import Image
-        from PIL import ImageSequence
+        from PIL import Image  # noqa: PLC0415
+        from PIL import ImageSequence  # noqa: PLC0415
 
         img = Image.open(self._filename)
         self._data_object = pyvista.ImageData(dimensions=(img.size[0], img.size[1], 1))
@@ -2875,7 +2875,7 @@ def read(self, grid: bool = True):  # noqa: FBT001, FBT002
             Output as a grid if ``True``, otherwise return the polydata.
 
         """
-        from pyvista.core.filters import _update_alg  # avoid circular import
+        from pyvista.core.filters import _update_alg  # avoid circular import  # noqa: PLC0415
 
         _update_alg(self.reader, progress_bar=self._progress_bar, message=self._progress_msg)
         data = (
---FILE---
@@ -113,7 +113,7 @@ def _state(self, state: T) -> None:
 
     @final
     def _validate_state(self, state: T) -> T:
-        from pyvista import _validation
+        from pyvista import _validation  # noqa: PLC0415
 
         _validation.check_contains(self._valid_states, must_contain=state, name='state')
         return state
@@ -298,13 +298,13 @@ class _vtkSnakeCase(_StateManager[_VtkSnakeCaseOptions]):  # noqa: N801
 
     @property
     def _state(self) -> _VtkSnakeCaseOptions:
-        import pyvista as pv
+        import pyvista as pv  # noqa: PLC0415
 
         return pv._VTK_SNAKE_CASE_STATE
 
     @_state.setter
     def _state(self, state: _VtkSnakeCaseOptions) -> None:
-        import pyvista as pv
+        import pyvista as pv  # noqa: PLC0415
 
         pv._VTK_SNAKE_CASE_STATE = state
 
---FILE---
@@ -2418,7 +2418,7 @@ def as_rotation(
 
         """
         try:
-            from scipy.spatial.transform import Rotation
+            from scipy.spatial.transform import Rotation  # noqa: PLC0415
         except ImportError:
             msg = "The 'scipy' package must be installed to use `as_rotation`"
             raise ImportError(msg)
---FILE---
@@ -82,7 +82,7 @@ def text_3d(string, depth=0.5):
     :ref:`create_pixel_art_example`
 
     """
-    from vtkmodules.vtkRenderingFreeType import vtkVectorText
+    from vtkmodules.vtkRenderingFreeType import vtkVectorText  # noqa: PLC0415
 
     vec_text = vtkVectorText()
     vec_text.SetText(string)
---FILE---
@@ -46,7 +46,7 @@ def __getattr__(name):
         ``pyvista.utilities``.
 
     """
-    from pyvista.core.errors import PyVistaDeprecationWarning
+    from pyvista.core.errors import PyVistaDeprecationWarning  # noqa: PLC0415
 
     for module in _MODULES:
         feature, import_path = _try_import(module, name)
---FILE---
@@ -302,7 +302,7 @@ class _SingleFile(_SingleFilePropsProtocol):
     """Wrap a single file."""
 
     def __init__(self, path):
-        from pyvista.examples.downloads import USER_DATA_PATH
+        from pyvista.examples.downloads import USER_DATA_PATH  # noqa: PLC0415
 
         self._path = (
             path if path is None or os.path.isabs(path) else os.path.join(USER_DATA_PATH, path)
@@ -426,12 +426,12 @@ def __init__(
     ):
         _SingleFile.__init__(self, path)
 
-        from pyvista.examples.downloads import SOURCE
-        from pyvista.examples.downloads import USER_DATA_PATH
-        from pyvista.examples.downloads import _download_archive_file_or_folder
-        from pyvista.examples.downloads import download_file
-        from pyvista.examples.downloads import file_from_files
-        from pyvista.examples.examples import dir_path
+        from pyvista.examples.downloads import SOURCE  # noqa: PLC0415
+        from pyvista.examples.downloads import USER_DATA_PATH  # noqa: PLC0415
+        from pyvista.examples.downloads import _download_archive_file_or_folder  # noqa: PLC0415
+        from pyvista.examples.downloads import download_file  # noqa: PLC0415
+        from pyvista.examples.downloads import file_from_files  # noqa: PLC0415
+        from pyvista.examples.examples import dir_path  # noqa: PLC0415
 
         if Path(path).is_absolute():
             # Absolute path must point to a built-in dataset
---FILE---
@@ -28,6 +28,7 @@
 import os
 from pathlib import Path
 from pathlib import PureWindowsPath
+import pickle
 import shutil
 import sys
 from typing import cast
@@ -5530,8 +5531,6 @@ def download_osmnx_graph(load=True):  # noqa: FBT002
 
 
 def _osmnx_graph_read_func(filename):
-    import pickle
-
     return pickle.load(Path(filename).open('rb'))
 
 
@@ -7993,7 +7992,7 @@ def import_colors_dict(module_path):
             module = importlib.util.module_from_spec(spec)
             sys.modules[spec.name] = module
             spec.loader.exec_module(module)  # type:ignore[union-attr]
-            from colors import colors
+            from colors import colors  # noqa: PLC0415
 
             return dict(sorted(colors.items()))
         else:
---FILE---
@@ -15,7 +15,7 @@ def _download_dataset_texture(
 ):
     dataset = _download_dataset(loader, load=load)
     if texture:
-        from pyvista.plotting.texture import Texture
+        from pyvista.plotting.texture import Texture  # noqa: PLC0415
 
         return Texture(dataset)  # type: ignore[abstract]
     return dataset
---FILE---
@@ -47,7 +47,7 @@ def _validate_jupyter_backend(
 
     if backend in ['server', 'client', 'trame', 'html']:
         try:
-            from pyvista.trame.jupyter import show_trame as show_trame
+            from pyvista.trame.jupyter import show_trame as show_trame  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Please install trame dependencies: pip install "pyvista[jupyter]"'
             raise ImportError(msg)
---FILE---
@@ -48,7 +48,7 @@ def handle_plotter(
 
     try:
         if backend in ['server', 'client', 'trame', 'html']:
-            from pyvista.trame.jupyter import show_trame
+            from pyvista.trame.jupyter import show_trame  # noqa: PLC0415
 
             return show_trame(plotter, mode=backend, **kwargs)
 
@@ -65,7 +65,7 @@ def show_static_image(
     screenshot: str | Path | io.BytesIO | bool | None,  # noqa: FBT001
 ) -> Image:  # numpydoc ignore=RT01
     """Display a static image to be displayed within a jupyter notebook."""
-    import PIL.Image
+    import PIL.Image  # noqa: PLC0415
 
     if plotter.last_image is None:
         # Must render here, otherwise plotter will segfault.
---FILE---
@@ -251,7 +251,7 @@ def __init__(  # noqa: PLR0917
         if culling is not None:
             self.culling = culling
         if vtk_version_info < (9, 3) and edge_opacity is not None:  # pragma: no cover
-            import warnings
+            import warnings  # noqa: PLC0415
 
             warnings.warn(
                 '`edge_opacity` cannot be used under VTK v9.3.0. '
@@ -1186,7 +1186,7 @@ def anisotropy(self) -> float:  # numpydoc ignore=RT01
 
         """
         if not hasattr(self, 'GetAnisotropy'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Anisotropy requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
@@ -1195,7 +1195,7 @@ def anisotropy(self) -> float:  # numpydoc ignore=RT01
     @anisotropy.setter
     def anisotropy(self, value: float):
         if not hasattr(self, 'SetAnisotropy'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = 'Anisotropy requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
@@ -1226,7 +1226,7 @@ def plot(self, **kwargs) -> None:
         >>> prop.plot()
 
         """
-        from pyvista import examples  # avoid circular import
+        from pyvista import examples  # avoid circular import  # noqa: PLC0415
 
         before_close_callback = kwargs.pop('before_close_callback', None)
 
@@ -1262,7 +1262,7 @@ def copy(self) -> Property:
 
     def __repr__(self):
         """Representation of this property."""
-        from pyvista.core.errors import VTKVersionError
+        from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
         props = [
             f'{type(self).__name__} ({hex(id(self))})',
---FILE---
@@ -32,7 +32,7 @@ def __init__(  # noqa: PLR0917
     ):
         """Initialize BackgroundRenderer with an image."""
         # avoiding circular import
-        from . import _vtk
+        from . import _vtk  # noqa: PLC0415
 
         # read the image first as we don't need to create a render if
         # the image path is invalid
---FILE---
@@ -495,7 +495,7 @@ def __getitem__(self, index):
 
     def __len__(self):
         """Return the number of blocks in this dataset."""
-        from pyvista import MultiBlock  # avoid circular
+        from pyvista import MultiBlock  # avoid circular  # noqa: PLC0415
 
         # start with 1 as there is always a composite dataset and this is the
         # root of the tree
---FILE---
@@ -14,6 +14,7 @@
 import ctypes
 from functools import wraps
 import io
+from itertools import cycle
 import logging
 import os
 from pathlib import Path
@@ -502,7 +503,7 @@ def import_gltf(self, filename: str | Path, set_camera: bool = True) -> None:  #
             raise FileNotFoundError(msg)
 
         # lazy import here to avoid importing unused modules
-        from vtkmodules.vtkIOImport import vtkGLTFImporter
+        from vtkmodules.vtkIOImport import vtkGLTFImporter  # noqa: PLC0415
 
         importer = vtkGLTFImporter()
         if pyvista.vtk_version_info < (9, 2, 2):  # pragma no cover
@@ -536,7 +537,7 @@ def import_vrml(self, filename: str | Path) -> None:
         See :ref:`load_vrml_example` for a full example using this method.
 
         """
-        from vtkmodules.vtkIOImport import vtkVRMLImporter
+        from vtkmodules.vtkIOImport import vtkVRMLImporter  # noqa: PLC0415
 
         filename = Path(filename).expanduser().resolve()
         if not filename.is_file():
@@ -572,7 +573,7 @@ def import_3ds(self, filename: str | Path) -> None:
         >>> pl.show()
 
         """
-        from vtkmodules.vtkIOImport import vtk3DSImporter
+        from vtkmodules.vtkIOImport import vtk3DSImporter  # noqa: PLC0415
 
         filename = Path(filename).expanduser().resolve()
         if not Path(filename).is_file():
@@ -619,7 +620,7 @@ def import_obj(self, filename: str | Path, filename_mtl: str | Path | None = Non
         >>> pl.show(cpos='xy')
 
         """
-        from vtkmodules.vtkIOImport import vtkOBJImporter
+        from vtkmodules.vtkIOImport import vtkOBJImporter  # noqa: PLC0415
 
         filename = Path(filename).expanduser().resolve()
         if not filename.is_file():
@@ -677,7 +678,7 @@ def export_html(self, filename: str | Path | None) -> io.StringIO | None:
 
         """
         try:
-            from trame_vtk.tools.vtksz2html import write_html
+            from trame_vtk.tools.vtksz2html import write_html  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Please install trame dependencies: pip install "pyvista[jupyter]"'
             raise ImportError(msg)
@@ -725,9 +726,9 @@ def export_vtksz(
 
         """
         try:
-            from pyvista.trame import PyVistaLocalView
-            from pyvista.trame.jupyter import elegantly_launch
-            from pyvista.trame.views import get_server
+            from pyvista.trame import PyVistaLocalView  # noqa: PLC0415
+            from pyvista.trame.jupyter import elegantly_launch  # noqa: PLC0415
+            from pyvista.trame.views import get_server  # noqa: PLC0415
         except ImportError:  # pragma: no cover
             msg = 'Please install trame dependencies: pip install "pyvista[jupyter]"'
             raise ImportError(msg)
@@ -824,7 +825,7 @@ def export_gltf(  # noqa: PLR0917
             msg = 'This plotter has been closed and is unable to export the scene.'
             raise RuntimeError(msg)
 
-        from vtkmodules.vtkIOExport import vtkGLTFExporter
+        from vtkmodules.vtkIOExport import vtkGLTFExporter  # noqa: PLC0415
 
         # rotate scene to gltf compatible view
         renamed_arrays = []  # any renamed normal arrays
@@ -908,7 +909,7 @@ def export_vrml(self, filename: str | Path) -> None:
         >>> pl.export_vrml('sample')  # doctest:+SKIP
 
         """
-        from vtkmodules.vtkIOExport import vtkVRMLExporter
+        from vtkmodules.vtkIOExport import vtkVRMLExporter  # noqa: PLC0415
 
         if self.render_window is None:
             msg = 'This plotter has been closed and cannot be shown.'
@@ -1216,7 +1217,7 @@ def _to_pos(elevation: float, azimuth: float) -> tuple[float, float, float]:
 
     def disable_3_lights(self) -> None:
         """Please use ``enable_lightkit``, this method has been deprecated."""
-        from pyvista.core.errors import DeprecationError
+        from pyvista.core.errors import DeprecationError  # noqa: PLC0415
 
         msg = 'DEPRECATED: Please use ``enable_lightkit``'
         raise DeprecationError(msg)
@@ -4404,8 +4405,6 @@ def add_volume(  # noqa: PLR0917
             name = f'{type(volume).__name__}({volume.memory_address})'
 
         if isinstance(volume, pyvista.MultiBlock):
-            from itertools import cycle
-
             cycler = cycle(['Reds', 'Greens', 'Blues', 'Greys', 'Oranges', 'Purples'])
             # Now iteratively plot each element of the multiblock dataset
             actors = []
@@ -5324,7 +5323,7 @@ def open_movie(
 
         """
         try:
-            from imageio import get_writer
+            from imageio import get_writer  # noqa: PLC0415
         except ModuleNotFoundError:  # pragma: no cover
             msg = 'Install imageio to use `open_movie` with:\n\n   pip install imageio'
             raise ModuleNotFoundError(msg) from None
@@ -5402,8 +5401,8 @@ def open_gif(  # noqa: PLR0917
 
         """
         try:
-            from imageio import __version__
-            from imageio import get_writer
+            from imageio import __version__  # noqa: PLC0415
+            from imageio import get_writer  # noqa: PLC0415
         except ModuleNotFoundError:  # pragma: no cover
             msg = 'Install imageio to use `open_gif` with:\n\n   pip install imageio'
             raise ModuleNotFoundError(msg) from None
@@ -5848,7 +5847,7 @@ def add_point_labels(  # noqa: PLR0917
         points, algo = algorithm_to_mesh_handler(points)
         if algo is not None:
             if pyvista.vtk_version_info < (9, 1):  # pragma: no cover
-                from pyvista.core.errors import VTKVersionError
+                from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
                 msg = 'To use vtkAlgorithms with `add_point_labels` requires VTK 9.1 or later.'
                 raise VTKVersionError(msg)
@@ -6158,7 +6157,7 @@ def _save_image(
             raise ValueError(msg)
         # write screenshot to file if requested
         if isinstance(filename, (str, Path, io.BytesIO)):
-            from PIL import Image
+            from PIL import Image  # noqa: PLC0415
 
             if isinstance(filename, (str, Path)):
                 filename = Path(filename)
@@ -6225,7 +6224,7 @@ def save_graphic(  # noqa: PLR0917
         >>> pl.save_graphic('img.svg')  # doctest:+SKIP
 
         """
-        from vtkmodules.vtkIOExportGL2PS import vtkGL2PSExporter
+        from vtkmodules.vtkIOExportGL2PS import vtkGL2PSExporter  # noqa: PLC0415
 
         if self.render_window is None:
             msg = 'This plotter is closed and unable to save a screenshot.'
@@ -6521,7 +6520,7 @@ def orbit_on_path(  # noqa: PLR0917
 
         if progress_bar:
             try:
-                from tqdm import tqdm
+                from tqdm import tqdm  # noqa: PLC0415
             except ImportError:  # pragma: no cover
                 msg = 'Please install `tqdm` to use ``progress_bar=True``'
                 raise ImportError(msg)
@@ -6572,7 +6571,7 @@ def export_obj(self, filename: str | Path) -> None:
         >>> pl.export_obj('scene.obj')  # doctest:+SKIP
 
         """
-        from vtkmodules.vtkIOExport import vtkOBJExporter
+        from vtkmodules.vtkIOExport import vtkOBJExporter  # noqa: PLC0415
 
         if self.render_window is None:
             msg = 'This plotter must still have a render window open.'
@@ -7241,7 +7240,7 @@ def fun(plotter):
 
         jupyter_disp = None
         if self.notebook:
-            from pyvista.jupyter.notebook import handle_plotter
+            from pyvista.jupyter.notebook import handle_plotter  # noqa: PLC0415
 
             if jupyter_backend is None:
                 jupyter_backend = self._theme.jupyter_backend
@@ -7333,7 +7332,7 @@ def fun(plotter):
         if jupyter_disp is not None and not return_viewer:
             # Default behaviour is to display the Jupyter viewer
             try:
-                from IPython import display
+                from IPython import display  # noqa: PLC0415
             except ImportError:  # pragma: no cover
                 msg = 'Install IPython to display an image in a notebook'
                 raise ImportError(msg)
---FILE---
@@ -573,7 +573,7 @@ class _Prop3DMixin(ABC):
     """
 
     def __init__(self) -> None:
-        from pyvista import Actor  # Avoid circular import
+        from pyvista import Actor  # Avoid circular import  # noqa: PLC0415
 
         self._prop3d = Actor()
 
---FILE---
@@ -592,7 +592,7 @@ def wrap(self) -> Texture.WrapType:  # numpydoc ignore=RT01
 
         """
         if not hasattr(self, 'GetWrap'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = '`wrap` requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
@@ -602,7 +602,7 @@ def wrap(self) -> Texture.WrapType:  # numpydoc ignore=RT01
     @wrap.setter
     def wrap(self, value: Texture.WrapType | int):
         if not hasattr(self, 'SetWrap'):  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError
+            from pyvista.core.errors import VTKVersionError  # noqa: PLC0415
 
             msg = '`wrap` requires VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
---FILE---
@@ -131,7 +131,7 @@ def set_plot_theme(theme):
     >>> pv.set_plot_theme('paraview')
 
     """
-    import pyvista
+    import pyvista  # noqa: PLC0415
 
     if isinstance(theme, str):
         theme = theme.lower()
@@ -2129,7 +2129,7 @@ def jupyter_backend(
 
     @jupyter_backend.setter
     def jupyter_backend(self, backend: str):
-        from pyvista.jupyter import _validate_jupyter_backend
+        from pyvista.jupyter import _validate_jupyter_backend  # noqa: PLC0415
 
         self._jupyter_backend = _validate_jupyter_backend(backend)
 
---FILE---
@@ -669,7 +669,7 @@ def opacity_transfer_function(  # noqa: PLR0917
                 if not interpolate:
                     msg = 'No interpolation.'
                     raise ValueError(msg)
-                from scipy.interpolate import interp1d
+                from scipy.interpolate import interp1d  # noqa: PLC0415
 
                 f = interp1d(xo, mapping, kind=kind)
                 vals = f(xx)
@@ -747,7 +747,7 @@ def check_matplotlib_vtk_compatibility():
         If the versions of VTK and Matplotlib cannot be checked.
 
     """
-    import matplotlib as mpl
+    import matplotlib as mpl  # noqa: PLC0415
 
     mpl_vers = tuple(map(int, mpl.__version__.split('.')[:2]))
     if pyvista.vtk_version_info <= (9, 2, 2):
---FILE---
@@ -221,10 +221,10 @@ def compare_images(  # noqa: PLR0917
     >>> pv.compare_images(img1, img2)  # doctest:+SKIP
 
     """
-    from pyvista import ImageData
-    from pyvista import Plotter
-    from pyvista import read
-    from pyvista import wrap
+    from pyvista import ImageData  # noqa: PLC0415
+    from pyvista import Plotter  # noqa: PLC0415
+    from pyvista import read  # noqa: PLC0415
+    from pyvista import wrap  # noqa: PLC0415
 
     def to_img(img):
         if isinstance(img, ImageData):  # pragma: no cover
---FILE---
@@ -39,8 +39,8 @@ def html_rst(
     srcsetpaths=None,
 ):  # pragma: no cover  # numpydoc ignore=PR01,RT01
     """Generate reST for viewer with exported scene."""
-    from sphinx_gallery.scrapers import _get_srcset_st
-    from sphinx_gallery.scrapers import figure_rst
+    from sphinx_gallery.scrapers import _get_srcset_st  # noqa: PLC0415
+    from sphinx_gallery.scrapers import figure_rst  # noqa: PLC0415
 
     if srcsetpaths is None:
         # this should never happen, but figure_rst is public, so
@@ -161,7 +161,7 @@ def __call__(self, block, block_vars, gallery_conf):  # noqa: ARG002
         Called by sphinx-gallery.
 
         """
-        from sphinx_gallery.scrapers import figure_rst
+        from sphinx_gallery.scrapers import figure_rst  # noqa: PLC0415
 
         if not pyvista.BUILDING_GALLERY:
             raise RuntimeError(BUILDING_GALLERY_ERROR_MSG)
---FILE---
@@ -51,7 +51,7 @@ def start_xvfb(wait=3, window_size=None):
         PyVistaDeprecationWarning,
     )
 
-    from pyvista import global_theme
+    from pyvista import global_theme  # noqa: PLC0415
 
     if os.name != 'posix':
         msg = '`start_xvfb` is only supported on Linux'
---FILE---
@@ -170,9 +170,9 @@ def __init__(  # noqa: PLR0917
         gpu=True,  # noqa: FBT002
     ):
         """Generate a :class:`scooby.Report` instance."""
-        from vtkmodules.vtkRenderingCore import vtkRenderWindow
+        from vtkmodules.vtkRenderingCore import vtkRenderWindow  # noqa: PLC0415
 
-        from pyvista.plotting.tools import check_math_text_support
+        from pyvista.plotting.tools import check_math_text_support  # noqa: PLC0415
 
         # Mandatory packages
         core = ['pyvista', 'vtk', 'numpy', 'matplotlib', 'scooby', 'pooch', 'pillow']
---FILE---
@@ -421,7 +421,7 @@ def handler(viewer, src, **kwargs):
     )
 
     if jupyter_extension_enabled:  # pragma: no cover
-        from trame_client.ui.core import iframe_url_builder_jupyter_extension
+        from trame_client.ui.core import iframe_url_builder_jupyter_extension  # noqa: PLC0415
 
         iframe_attrs = iframe_url_builder_jupyter_extension(viewer.layout)
         src = iframe_attrs['src']
@@ -466,7 +466,7 @@ def elegantly_launch(*args, **kwargs):  # numpydoc ignore=PR01
 
     """
     try:
-        import nest_asyncio
+        import nest_asyncio  # noqa: PLC0415
     except ImportError:
         msg = (
             'Please install `nest_asyncio` to automagically launch the trame server '
---FILE---
@@ -51,8 +51,6 @@ def __getattr__(name):
         pyvista.utilities.
 
     """
-    from pyvista.core.errors import PyVistaDeprecationWarning
-
     try:
         return globals()[name]
     except KeyError:
@@ -74,6 +72,8 @@ def __getattr__(name):
         f'as: `{import_path}`.'
     )
 
+    from pyvista.core.errors import PyVistaDeprecationWarning  # noqa: PLC0415
+
     warnings.warn(
         message,
         PyVistaDeprecationWarning,
---FILE---
@@ -235,9 +235,9 @@ def plot(  # noqa: PLR0917
         show_axes = pl.theme.axes.show
     if show_axes:
         if pl.theme.axes.box:
-            pl.add_box_axes()
+            pl.add_box_axes()  # type: ignore[call-arg]
         else:
-            pl.add_axes()
+            pl.add_axes()  # type: ignore[call-arg]
 
     if anti_aliasing:
         if anti_aliasing is True:
@@ -287,25 +287,25 @@ def plot(  # noqa: PLR0917
         pl.add_text(text)
 
     if show_grid:
-        pl.show_grid()
+        pl.show_grid()  # type: ignore[call-arg]
     elif show_bounds:
-        pl.show_bounds()
+        pl.show_bounds()  # type: ignore[call-arg]
 
     if cpos is None:
-        cpos = pl.get_default_cam_pos()
+        cpos = pl.get_default_cam_pos()  # type: ignore[call-arg]
         pl.camera_position = cpos
         pl.camera_set = False
     else:
         pl.camera_position = cpos
 
     if eye_dome_lighting:
-        pl.enable_eye_dome_lighting()
+        pl.enable_eye_dome_lighting()  # type: ignore[call-arg]
 
     if parallel_projection:
-        pl.enable_parallel_projection()
+        pl.enable_parallel_projection()  # type: ignore[call-arg]
 
     if ssao:
-        pl.enable_ssao()
+        pl.enable_ssao()  # type: ignore[call-arg]
 
     if zoom is not None:
         pl.camera.zoom(zoom)
---FILE---
@@ -258,7 +258,7 @@ def translate(
 
         """
         if inplace:
-            self.points += np.asarray(xyz)
+            self.points = self.points + np.asarray(xyz)  # type: ignore[assignment]
             return self
         return pyvista.DataObjectFilters.translate(
             self,
---FILE---
@@ -202,8 +202,8 @@ def voxelize(  # noqa: PLR0917
         # Normalise cells to unit size
         ugrid_norm = ugrid.copy()
         surface_norm = surface.copy()
-        ugrid_norm.points /= np.array(density)
-        surface_norm.points /= np.array(density)
+        ugrid_norm.points = ugrid_norm.points / np.array(density)  # type: ignore[assignment]
+        surface_norm.points = surface_norm.points / np.array(density)  # type: ignore[assignment]
         # Select cells if they're within one unit of the surface
         ugrid_norm = ugrid_norm.compute_implicit_distance(surface_norm)
         mask = ugrid_norm['implicit_distance'] < 1
---FILE---
@@ -308,7 +308,7 @@ def CylinderStructured(  # noqa: PLR0917
     grid.dimensions = [nr, theta_resolution + 1, z_resolution]
 
     # Center at origin
-    grid.points -= np.array(grid.center)
+    grid.points = grid.points - np.array(grid.center)  # type: ignore[assignment]
 
     # rotate initially to face +X direction
     grid.rotate_y(90, inplace=True)
@@ -387,7 +387,7 @@ def Arrow(  # noqa: PLR0917
     if scale == 'auto':
         scale = float(np.linalg.norm(direction))
     if isinstance(scale, (float, int)):
-        surf.points *= scale
+        surf.points = surf.points * scale  # type: ignore[assignment]
     elif scale is not None:
         msg = "Scale must be either float, int or 'auto'."  # type: ignore[unreachable]
         raise TypeError(msg)
@@ -2297,7 +2297,7 @@ def PlatonicSolid(
     solid.cell_data['FaceIndex'] = cell_data
     # scale and translate
     solid.scale(radius, inplace=True)
-    solid.points += np.asanyarray(center) - solid.center
+    solid.points = solid.points + (np.asanyarray(center) - solid.center)  # type: ignore[assignment]
     return solid
 
 
---FILE---
@@ -85,7 +85,7 @@ def translate(
 
     surf.transform(trans, inplace=True)
     if not np.allclose(center, [0.0, 0.0, 0.0]):
-        surf.points += np.array(center, dtype=surf.points.dtype)
+        surf.points = surf.points + np.array(center, dtype=surf.points.dtype)  # type: ignore[assignment]
 
 
 if _vtk.vtk_version_info < (9, 3):
@@ -1201,7 +1201,7 @@ def _transform_output(self: Text3DSource) -> None:
         out.points[:, 2] *= scale_d
 
         # Center points at origin
-        out.points -= out.center
+        out.points = out.points - out.center  # type: ignore[assignment]
 
         # Move to final position.
         # Only rotate if non-default normal.
@@ -1210,7 +1210,7 @@ def _transform_output(self: Text3DSource) -> None:
             out.rotate_z(90, inplace=True)
             translate(out, self.center, self.normal)
         else:
-            out.points += self.center
+            out.points = out.points + self.center  # type: ignore[assignment]
 
 
 @no_new_attr
@@ -3760,7 +3760,7 @@ def _normalize_part(part: PolyData) -> PolyData:
         """Scale and translate part to have origin-centered bounding box with edge length one."""
         # Center points at origin
         # mypy ignore since pyvista_ndarray is not compatible with np.ndarray, see GH#5434
-        part.points -= part.center
+        part.points = part.points - part.center  # type: ignore[assignment]
 
         # Scale so bounding box edges have length one
         bnds = part.bounds
---FILE---
@@ -255,7 +255,7 @@ def __init__(
     ) -> None:
         super().__init__()
         self.multiply_mode = multiply_mode
-        self.point = point
+        self.point = point  # type: ignore[assignment]
         self.check_finite = True
         if trans is not None:
             if isinstance(trans, Sequence):
@@ -266,7 +266,7 @@ def __init__(
                     # Init from sequence of transformations
                     [self.compose(t) for t in trans]
             else:
-                self.matrix = trans
+                self.matrix = trans  # type: ignore[assignment]
 
     def __add__(self: Transform, other: VectorLike[float]) -> Transform:
         """:meth:`translate` this transform using post-multiply semantics."""
---FILE---
@@ -0,0 +1 @@
+# This file ensures .ipynb_checkpoints are properly ignored
---FILE---
@@ -1 +0,0 @@
-# This file ensures .ipynb_checkpoints are properly ignored
---FILE---
@@ -413,22 +413,22 @@ def cast_to_unstructured_grid(self) -> pyvista.UnstructuredGrid:
         return self.cast_to_polydata(deep=False).cast_to_unstructured_grid()
 
     @wraps(DataSet.plot)  # type: ignore[has-type]
-    def plot(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
+    def plot(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and plot."""
         pdata = self.cast_to_polydata(deep=False)
         kwargs.setdefault('style', 'points')
         return pdata.plot(*args, **kwargs)
 
     @wraps(PolyDataFilters.threshold)  # type: ignore[has-type]
-    def threshold(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
+    def threshold(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
         Need this because cell-wise operations fail for PointSets.
         """
         return self.cast_to_polydata(deep=False).threshold(*args, **kwargs).cast_to_pointset()
 
     @wraps(PolyDataFilters.threshold_percent)  # type:ignore[has-type]
-    def threshold_percent(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
+    def threshold_percent(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
         Need this because cell-wise operations fail for PointSets.
@@ -438,7 +438,7 @@ def threshold_percent(self, *args, **kwargs):  # type: ignore[override]  # numpy
         )
 
     @wraps(PolyDataFilters.explode)
-    def explode(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
+    def explode(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and explode.
 
         The explode filter relies on cells.
@@ -447,7 +447,7 @@ def explode(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore
         return self.cast_to_polydata(deep=False).explode(*args, **kwargs).cast_to_pointset()
 
     @wraps(PolyDataFilters.delaunay_3d)  # type: ignore[has-type]
-    def delaunay_3d(self, *args, **kwargs):  # type: ignore[override]  # numpydoc ignore=RT01
+    def delaunay_3d(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and run delaunay_3d."""
         return self.cast_to_polydata(deep=False).delaunay_3d(*args, **kwargs)
 
@@ -3113,7 +3113,7 @@ def _from_cells_points(
             raise ValueError(msg)
 
         else:
-            n_cells = np.prod([n - 1 for n in dims])  # type: ignore[arg-type]
+            n_cells = np.prod([n - 1 for n in dims])
 
         if isinstance(cells, dict):
             celltypes = list(cells)
---FILE---
@@ -202,8 +202,8 @@ def voxelize(  # noqa: PLR0917
         # Normalise cells to unit size
         ugrid_norm = ugrid.copy()
         surface_norm = surface.copy()
-        ugrid_norm.points = ugrid_norm.points / np.array(density)  # type: ignore[assignment]
-        surface_norm.points = surface_norm.points / np.array(density)  # type: ignore[assignment]
+        ugrid_norm.points = ugrid_norm.points / np.array(density)
+        surface_norm.points = surface_norm.points / np.array(density)
         # Select cells if they're within one unit of the surface
         ugrid_norm = ugrid_norm.compute_implicit_distance(surface_norm)
         mask = ugrid_norm['implicit_distance'] < 1
---FILE---
@@ -2613,7 +2613,7 @@ def __init__(self, path):
         super().__init__(path)
 
     @wraps(BaseReader.read)
-    def read(self):  # type: ignore[override]
+    def read(self):
         """Wrap the base reader to handle the vtk 9.1 --> 9.2 change."""
         try:
             with pyvista.VtkErrorCatcher(raise_errors=True):
@@ -2685,10 +2685,11 @@ def Update(self) -> None:
         for i, frame in enumerate(ImageSequence.Iterator(img)):
             self._current_frame = i
             data = np.array(frame.convert('RGB').getdata(), dtype=np.uint8)
-            self._data_object.point_data.set_array(data, f'frame{i}')
+            if self._data_object is not None:
+                self._data_object.point_data.set_array(data, f'frame{i}')
             self.UpdateObservers(6)
 
-        if 'frame0' in self._data_object.point_data:
+        if self._data_object is not None and 'frame0' in self._data_object.point_data:
             self._data_object.point_data.active_scalars_name = 'frame0'
 
         img.close()
---FILE---
@@ -1 +0,0 @@
-# This file ensures .ipynb_checkpoints are properly ignored
---FILE---
@@ -667,7 +667,7 @@ def __init__(
         self.__offsets: _vtk.vtkIdTypeArray | None = None
         self.__connectivity: _vtk.vtkIdTypeArray | None = None
         if cells is not None:
-            self.cells = cells
+            self.cells = cells  # type: ignore[assignment]
 
         # deprecated 0.44.0, convert to error in 0.47.0, remove 0.48.0
         for k, v in (('n_cells', n_cells), ('deep', deep)):
---FILE---
@@ -449,7 +449,7 @@ def active_vectors_name(self: Self, name: str | None) -> None:
         """
         self.set_active_vectors(name)
 
-    @property
+    @property  # type: ignore[override]
     def active_scalars_name(self: Self) -> str | None:
         """Return the name of the active scalars.
 
@@ -2938,7 +2938,7 @@ def active_texture_coordinates(
             Active texture coordinates on the points.
 
         """
-        self.point_data.active_texture_coordinates = texture_coordinates
+        self.point_data.active_texture_coordinates = texture_coordinates  # type: ignore[assignment]
 
     @property
     def is_empty(self) -> bool:  # numpydoc ignore=RT01
---FILE---
@@ -208,7 +208,7 @@ def transform(  # type: ignore[misc]  # noqa: PLR0917
         # (creating a new copy would be harmful much more often)
         converted_ints = False
         if not np.issubdtype(self.points.dtype, np.floating):
-            self.points = self.points.astype(np.float32)
+            self.points = self.points.astype(np.float32)  # type: ignore[misc]
             converted_ints = True
         if transform_all_input_vectors:
             # all vector-shaped data will be transformed
---FILE---
@@ -7788,7 +7788,7 @@ def _preprocess_polydata(poly_in):
                 raise TypeError(msg)
 
             reference_volume = pyvista.ImageData()
-            reference_volume.dimensions = dimensions
+            reference_volume.dimensions = dimensions  # type: ignore[assignment]
             # Dimensions are now fixed, now adjust spacing to match poly data bounds
             # Since we are dealing with voxels as points, we want the bounds of the
             # points to be 1/2 spacing width smaller than the polydata bounds
---FILE---
@@ -2464,7 +2464,7 @@ def _get_num_components(array_):
         dims_mask, _ = self._validate_dimensional_operation(
             operation_mask=dimensionality,
             operator=operator.add,
-            operation_size=all_pad_sizes[::2] + all_pad_sizes[1::2],
+            operation_size=all_pad_sizes[::2] + all_pad_sizes[1::2],  # type: ignore[arg-type]
         )
         all_pad_sizes = all_pad_sizes * np.repeat(dims_mask, 2)
 
@@ -2818,7 +2818,7 @@ def label_connectivity(
             0,
             0,
             field.value,
-            scalars,
+            scalars,  # type: ignore[arg-type]
         )  # args: (idx, port, connection, field, name)
 
         if extraction_mode == 'all':
@@ -3523,7 +3523,7 @@ def resample(  # type: ignore[misc]
             if dimensions is not None:
                 dimensions_ = np.array(dimensions)
                 dimensions_ = dimensions_ - 1 if processing_cell_scalars else dimensions_
-                reference_image.dimensions = dimensions_
+                reference_image.dimensions = dimensions_  # type: ignore[misc]
             new_dimensions = np.array(reference_image.dimensions)
 
         # Compute the magnification factors to use with the filter
---FILE---
@@ -195,7 +195,7 @@ def concatenate(self, other, axis, tolerance=0.0):
         # assemble output
         joined = pyvista.StructuredGrid()
         joined.dimensions = list(new_dims)
-        joined.points = new_points.reshape((-1, 3), order='F')
+        joined.points = new_points.reshape((-1, 3), order='F')  # type: ignore[misc]
         joined.point_data.update(new_point_data)
         joined.cell_data.update(new_cell_data)
 
---FILE---
@@ -661,13 +661,13 @@ def __init__(  # noqa: PLR0917
                 raise TypeError(msg)
         else:
             if dimensions is not None:
-                self.dimensions = dimensions
-            self.origin = origin
-            self.spacing = spacing
+                self.dimensions = dimensions  # type: ignore[assignment]
+            self.origin = origin  # type: ignore[assignment]
+            self.spacing = spacing  # type: ignore[assignment]
             if direction_matrix is not None:
-                self.direction_matrix = direction_matrix
+                self.direction_matrix = direction_matrix  # type: ignore[assignment]
             if offset is not None:
-                self.offset = offset
+                self.offset = offset  # type: ignore[assignment]
 
     def __repr__(self: Self) -> str:
         """Return the default representation."""
@@ -1093,9 +1093,9 @@ def index_to_physical_matrix(
                 'Shear is not supported when setting `ImageData` `index_to_physical_matrix`.'
             )
 
-        self.origin = T
+        self.origin = T  # type: ignore[assignment]
         self.direction_matrix = R * N
-        self.spacing = S
+        self.spacing = S  # type: ignore[assignment]
 
     @property
     def physical_to_index_matrix(self: Self) -> NumpyArray[float]:
---FILE---
@@ -213,7 +213,7 @@ def points_to_double(self) -> _PointSet:
 
         """
         if self.points.dtype != np.double:
-            self.points = self.points.astype(np.double)
+            self.points = self.points.astype(np.double)  # type: ignore[assignment]
         return self
 
     # todo: `transform_all_input_vectors` is not handled when modifying inplace
@@ -2602,7 +2602,7 @@ def __init__(self, uinput=None, y=None, z=None, *args, deep: bool = False, **kwa
         ):
             self._from_arrays(uinput, y, z, **kwargs)
         elif isinstance(uinput, np.ndarray) and y is None and z is None:
-            self.points = uinput
+            self.points = uinput  # type: ignore[assignment]
         elif uinput is None:
             # do nothing, initialize as empty structured grid
             pass
@@ -2924,7 +2924,7 @@ def cast_to_explicit_structured_grid(self) -> ExplicitStructuredGrid:
             for key in s1:
                 grid.cell_data.pop(key, None)
 
-        return grid
+        return grid  # type: ignore[return-value]
 
     def _reshape_point_array(self, array: NumpyArray[float]) -> NumpyArray[float]:
         """Reshape point data to a 3-D matrix."""
---FILE---
@@ -815,7 +815,7 @@ def read_keywords(filename: str | Path, other_keywords: Sequence[str]) -> dict[s
         grid.hide_cells(~active, inplace=True)  # type: ignore[arg-type]
 
     # Store unused keywords in user dict
-    grid.user_dict = {k: v for k, v in keywords.items() if k not in property_keywords}
+    grid.user_dict = {k: v for k, v in keywords.items() if k not in property_keywords}  # type: ignore[assignment]
 
     return grid
 
---FILE---
@@ -85,7 +85,7 @@ def translate(
 
     surf.transform(trans, inplace=True)
     if not np.allclose(center, [0.0, 0.0, 0.0]):
-        surf.points = surf.points + np.array(center, dtype=surf.points.dtype)  # type: ignore[assignment]
+        surf.points = surf.points + np.array(center, dtype=surf.points.dtype)  # type: ignore[misc]
 
 
 if _vtk.vtk_version_info < (9, 3):
@@ -142,8 +142,8 @@ def __init__(  # noqa: PLR0917
         ) -> None:
             """Initialize the capsule source class."""
             super().__init__()
-            self.center = center
-            self.direction = direction
+            self.center = center  # type: ignore[assignment]
+            self.direction = direction  # type: ignore[assignment]
             self.radius = radius
             self.cylinder_length = cylinder_length
             self.theta_resolution = theta_resolution
@@ -368,8 +368,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the cone source class."""
         super().__init__()
-        self.center = center
-        self.direction = direction
+        self.center = center  # type: ignore[assignment]
+        self.direction = direction  # type: ignore[assignment]
         self.height = height
         self.capping = capping
         if angle is not None and radius is not None:
@@ -647,8 +647,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the cylinder source class."""
         super().__init__()
-        self.center = center
-        self.direction = direction
+        self.center = center  # type: ignore[assignment]
+        self.direction = direction  # type: ignore[assignment]
         self.radius = radius
         self.height = height
         self.resolution = resolution
@@ -862,7 +862,7 @@ def __init__(self: MultipleLinesSource, points: MatrixLike[float] | None = None)
         if points is None:
             points = [[-0.5, 0.0, 0.0], [0.5, 0.0, 0.0]]
         super().__init__()
-        self.points = points
+        self.points = points  # type: ignore[assignment]
 
     @property
     def points(self: MultipleLinesSource) -> NumpyArray[float]:
@@ -979,8 +979,8 @@ def __init__(  # noqa: PLR0917
         # Set params
         self.string = '' if string is None else string
         self._process_empty_string = process_empty_string
-        self.center = center
-        self.normal = normal
+        self.center = center  # type: ignore[assignment]
+        self.normal = normal  # type: ignore[assignment]
         self._height = height
         self._width = width
         self._depth = depth
@@ -1132,7 +1132,7 @@ def update(self: Text3DSource) -> None:
             # become uninitialized (+/- VTK_DOUBLE_MAX) if set to empty a second time
             if is_empty_string and self.process_empty_string:
                 # Add a single point to 'fix' the bounds
-                self._output.points = (0.0, 0.0, 0.0)
+                self._output.points = (0.0, 0.0, 0.0)  # type: ignore[assignment]
 
             self._transform_output()
             self._modified = False
@@ -1270,9 +1270,9 @@ def __init__(  # noqa: PLR0917
         """Initialize the cube source class."""
         super().__init__()
         if bounds is not None:
-            self.bounds = bounds
+            self.bounds = bounds  # type: ignore[assignment]
         else:
-            self.center = center
+            self.center = center  # type: ignore[assignment]
             self.x_length = x_length
             self.y_length = y_length
             self.z_length = z_length
@@ -1494,7 +1494,7 @@ def __init__(  # noqa: PLR0917
         """Initialize the disc source class."""
         super().__init__()
         if center is not None:
-            self.center = center
+            self.center = center  # type: ignore[assignment]
         self.inner = inner
         self.outer = outer
         self.r_res = r_res
@@ -1670,8 +1670,8 @@ def __init__(
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.pointa = pointa
-        self.pointb = pointb
+        self.pointa = pointa  # type: ignore[assignment]
+        self.pointb = pointb  # type: ignore[assignment]
         self.resolution = resolution
 
     @property
@@ -1838,7 +1838,7 @@ def __init__(  # noqa: PLR0917
         super().__init__()
         self.radius = radius
         if center is not None:  # pragma: no cover
-            self.center = center
+            self.center = center  # type: ignore[assignment]
         self.theta_resolution = theta_resolution
         self.phi_resolution = phi_resolution
         self.start_theta = start_theta
@@ -2106,9 +2106,9 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the polygon source class."""
         super().__init__()
-        self.center = center
+        self.center = center  # type: ignore[assignment]
         self.radius = radius
-        self.normal = normal
+        self.normal = normal  # type: ignore[assignment]
         self.n_sides = n_sides
         self.fill = fill
 
@@ -2398,10 +2398,10 @@ def __init__(  # noqa: PLR0917
         super().__init__()
         self.i_resolution = i_resolution
         self.j_resolution = j_resolution
-        self.center = center
-        self.origin = origin
-        self.point_a = point_a
-        self.point_b = point_b
+        self.center = center  # type: ignore[misc]
+        self.origin = origin  # type: ignore[misc]
+        self.point_a = point_a  # type: ignore[misc]
+        self.point_b = point_b  # type: ignore[misc]
 
     @property
     def i_resolution(self: PlaneSource) -> int:
@@ -2801,7 +2801,7 @@ def __init__(
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.bounds = bounds
+        self.bounds = bounds  # type: ignore[misc]
         self.level = level
         self.quads = quads
 
@@ -2942,8 +2942,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.center = center
-        self.scale = scale
+        self.center = center  # type: ignore[misc]
+        self.scale = scale  # type: ignore[misc]
         self.size = size
         self.theta_roundness = theta_roundness
         self.phi_roundness = phi_roundness
@@ -3302,12 +3302,12 @@ def __init__(
         self._tip_datasets_normalized = [pyvista.PolyData() for _ in range(3)]
 
         # Set geometry-dependent params
-        self.shaft_type = shaft_type
+        self.shaft_type = shaft_type  # type: ignore[misc]
         self.shaft_radius = shaft_radius
-        self.shaft_length = shaft_length
-        self.tip_type = tip_type
+        self.shaft_length = shaft_length  # type: ignore[misc]
+        self.tip_type = tip_type  # type: ignore[misc]
         self.tip_radius = tip_radius
-        self.tip_length = tip_length
+        self.tip_length = tip_length  # type: ignore[misc]
 
         # Set flags
         self._symmetric = symmetric
@@ -3677,7 +3677,7 @@ def _reset_shaft_and_tip_geometry(self: AxesGeometrySource) -> None:
                 new_face = [3, point_id, point_id, point_id]
 
                 # Update mesh
-                part.points = np.append(part.points, flipped_point, axis=0)
+                part.points = np.append(part.points, flipped_point, axis=0)  # type: ignore[misc]
                 part.faces = np.append(part.faces, new_face)
 
     def update(self: AxesGeometrySource) -> None:
@@ -3862,10 +3862,10 @@ def __init__(
         self.sources = tuple(pyvista.PlaneSource() for _ in range(3))
 
         # Init properties
-        self.bounds = bounds
-        self.resolution = resolution
-        self.normal_sign = normal_sign
-        self.names = names
+        self.bounds = bounds  # type: ignore[misc]
+        self.resolution = resolution  # type: ignore[misc]
+        self.normal_sign = normal_sign  # type: ignore[misc]
+        self.names = names  # type: ignore[misc]
 
     @property
     def normal_sign(
---FILE---
@@ -508,20 +508,20 @@ def plot_datasets(dataset_type=None):
     points = pyvista.PolyData([[1.0, 2.0, 2.0], [2.0, 2.0, 2.0]])
 
     line = pyvista.Line()
-    line.points += np.array((2, 0, 0))
+    line.points += np.array((2, 0, 0))  # type: ignore[misc]
     line.clear_data()
 
     tri = pyvista.Triangle()
-    tri.points += np.array([0, 1, 0])
+    tri.points += np.array([0, 1, 0])  # type: ignore[misc]
     circ = pyvista.Circle()
-    circ.points += np.array([1.5, 1.5, 0])
+    circ.points += np.array([1.5, 1.5, 0])  # type: ignore[misc]
 
     poly = tri + circ
 
     ###########################################################################
     # unstructuredgrid
     pyr = pyvista.Pyramid()
-    pyr.points *= 0.7
+    pyr.points *= 0.7  # type: ignore[misc]
     cube = pyvista.Cube(center=(2, 0, 0))
     ugrid = circ + pyr + cube + tri
 
@@ -552,7 +552,7 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'ImageData']:
         pl.add_mesh(image)
         pl.add_mesh(image.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'
+        pl.camera_position = 'xy'  # type: ignore[assignment]
 
     # RectilinearGrid
     if dataset_type is None:
@@ -561,7 +561,7 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'RectilinearGrid']:
         pl.add_mesh(rec_grid)
         pl.add_mesh(rec_grid.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'
+        pl.camera_position = 'xy'  # type: ignore[assignment]
 
     # StructuredGrid
     if dataset_type is None:
@@ -570,6 +570,6 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'StructuredGrid']:
         pl.add_mesh(struct_grid)
         pl.add_mesh(struct_grid.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'
+        pl.camera_position = 'xy'  # type: ignore[assignment]
 
     pl.show()
---FILE---
@@ -314,7 +314,7 @@ def plot_logo(  # noqa: PLR0917
 
     # finalize plot and show it
     plotter.set_background(kwargs.pop('background', 'white'))
-    plotter.camera_position = 'xy'
+    plotter.camera_position = 'xy'  # type: ignore[assignment]
     if 'zoom' in kwargs:
         plotter.camera.zoom(kwargs.pop('zoom'))
 
---FILE---
@@ -50,7 +50,7 @@ def _sphere_with_texture_map(radius=1.0, lat_resolution=50, lon_resolution=100):
     texture_coords = np.empty((sphere.n_points, 2))
     texture_coords[:, 0] = phi.ravel('F') / phi.max()
     texture_coords[:, 1] = theta[::-1, :].ravel('F') / theta.max()
-    sphere.active_texture_coordinates = texture_coords
+    sphere.active_texture_coordinates = texture_coords  # type: ignore[assignment]
     return sphere.extract_surface(pass_pointid=False, pass_cellid=False)
 
 
@@ -471,7 +471,7 @@ def load_saturn_rings(inner=0.25, outer=0.5, c_res=6):  # pragma: no cover
     radius = np.sqrt(disc.points[:, 0] ** 2 + disc.points[:, 1] ** 2)
     texture_coordinates[:, 0] = (radius - inner) / (outer - inner)
     texture_coordinates[:, 1] = 0.0
-    disc.active_texture_coordinates = texture_coordinates
+    disc.active_texture_coordinates = texture_coordinates  # type: ignore[assignment]
     return disc
 
 
---FILE---
@@ -1238,7 +1238,7 @@ def plot(self, **kwargs) -> None:
             cubemap = examples.download_sky_box_cube_map()
             pl.set_environment_texture(cubemap)
 
-        pl.camera_position = 'xy'
+        pl.camera_position = 'xy'  # type: ignore[assignment]
         pl.show(before_close_callback=before_close_callback)
 
     def copy(self) -> Property:
---FILE---
@@ -158,11 +158,11 @@ def _get_tuple(actor_or_actors):
         self.label_size = label_size
         self.label_position = label_position
 
-        self.position = position
-        self.orientation = orientation
+        self.position = position  # type: ignore[assignment]
+        self.orientation = orientation  # type: ignore[assignment]
         self.scale = scale  # type: ignore[assignment]
-        self.origin = origin
-        self.user_matrix = user_matrix
+        self.origin = origin  # type: ignore[assignment]
+        self.user_matrix = user_matrix  # type: ignore[assignment]
 
         self._name = name  # type: ignore[assignment]
 
@@ -183,7 +183,7 @@ def _post_set_update(self):
             if isinstance(part, (Prop3D, _Prop3DMixin)) and not np.array_equal(
                 part.user_matrix, new_matrix
             ):
-                part.user_matrix = new_matrix
+                part.user_matrix = new_matrix  # type: ignore[misc]
 
     def _get_bounds(self) -> BoundsTuple:  # numpydoc ignore=RT01
         return BoundsTuple(*self.GetBounds())
@@ -1586,7 +1586,7 @@ def __init__(
         self.opacity = opacity  # type: ignore[assignment]
         self.label_mode = label_mode
         self.label_offset = label_offset
-        self.label_edge = label_edge
+        self.label_edge = label_edge  # type: ignore[assignment]
 
         # Set default properties
         for actor in self._plane_actors:
---FILE---
@@ -789,7 +789,7 @@ def apply_cmap(
         if flip:
             values = values[::-1]
 
-        self.values = values
+        self.values = values  # type: ignore[assignment]
         self._values_manual = False
 
         # reapply the opacity
---FILE---
@@ -515,7 +515,7 @@ def import_gltf(self, filename: str | Path, set_camera: bool = True) -> None:  #
 
         # set camera position to a three.js viewing perspective
         if set_camera:
-            self.camera_position = 'xy'
+            self.camera_position = 'xy'  # type: ignore[assignment]
 
     def import_vrml(self, filename: str | Path) -> None:
         """Import a VRML file into the plotter.
@@ -1975,7 +1975,7 @@ def window_size_context(
             return
         size_before = self.window_size
         if window_size is not None:
-            self.window_size = window_size
+            self.window_size = window_size  # type: ignore[assignment]
         try:
             yield self
         finally:
@@ -3749,7 +3749,7 @@ def add_mesh(  # noqa: PLR0917
                 silhouette_actor = self.add_silhouette(algo or mesh, **silhouette)
             else:
                 silhouette_actor = self.add_silhouette(algo or mesh)
-            silhouette_actor.user_matrix = user_matrix
+            silhouette_actor.user_matrix = user_matrix  # type: ignore[assignment]
 
         scalar_bar_args = cast('ScalarBarArgs', scalar_bar_args)
         # Try to plot something if no preference given
@@ -3837,7 +3837,7 @@ def add_mesh(  # noqa: PLR0917
         set_algorithm_input(self.mapper, algo or mesh)
 
         actor = Actor(mapper=self.mapper)
-        actor.user_matrix = user_matrix
+        actor.user_matrix = user_matrix  # type: ignore[assignment]
 
         if texture is not None:
             if isinstance(texture, np.ndarray):
@@ -4390,7 +4390,7 @@ def add_volume(  # noqa: PLR0917
                 elif len(resolution) != 3:
                     msg = 'Invalid resolution dimensions.'
                     raise ValueError(msg)
-                volume.spacing = resolution
+                volume.spacing = resolution  # type: ignore[assignment]
             _validation.check_instance(
                 volume, (pyvista.DataSet, pyvista.MultiBlock), name='volume'
             )
@@ -4599,7 +4599,7 @@ def add_volume(  # noqa: PLR0917
 
         self.volume = Volume()
         self.volume.mapper = self.mapper
-        self.volume.user_matrix = user_matrix
+        self.volume.user_matrix = user_matrix  # type: ignore[assignment]
 
         self.volume.prop = VolumeProperty(
             lookup_table=self.mapper.lookup_table,
@@ -4759,7 +4759,7 @@ def update_scalar_bar_range(
             if not hasattr(self, 'mapper'):
                 msg = 'This plotter does not have an active mapper.'
                 raise AttributeError(msg)
-            self.mapper.scalar_range = clim
+            self.mapper.scalar_range = clim  # type: ignore[assignment]
             return
 
         try:
@@ -5528,7 +5528,7 @@ def get_image_depth(
             self._image_depth_null = np.logical_or(zval < -far, np.isclose(zval, -far))
 
         if fill_value is not None:
-            zval[self._image_depth_null] = fill_value
+            zval[self._image_depth_null] = fill_value  # type: ignore[index]
 
         return zval
 
---FILE---
@@ -586,7 +586,7 @@ def scale(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
     @scale.setter
     @wraps(Prop3D.scale.fset)  # type: ignore[attr-defined]
     def scale(self, scale: VectorLike[float]) -> None:
-        self._prop3d.scale = scale
+        self._prop3d.scale = scale  # type: ignore[assignment]
         self._post_set_update()
 
     @property
@@ -598,7 +598,7 @@ def position(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
     @position.setter
     @wraps(Prop3D.position.fset)  # type: ignore[attr-defined]
     def position(self, position: VectorLike[float]) -> None:
-        self._prop3d.position = position
+        self._prop3d.position = position  # type: ignore[assignment]
         self._post_set_update()
 
     @property
@@ -610,7 +610,7 @@ def orientation(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
     @orientation.setter
     @wraps(Prop3D.orientation.fset)  # type: ignore[attr-defined]
     def orientation(self, orientation: VectorLike[float]) -> None:
-        self._prop3d.orientation = orientation
+        self._prop3d.orientation = orientation  # type: ignore[assignment]
         self._post_set_update()
 
     @property
@@ -622,7 +622,7 @@ def origin(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
     @origin.setter
     @wraps(Prop3D.origin.fset)  # type: ignore[attr-defined]
     def origin(self, origin: VectorLike[float]) -> None:
-        self._prop3d.origin = origin
+        self._prop3d.origin = origin  # type: ignore[assignment]
         self._post_set_update()
 
     @property
@@ -634,7 +634,7 @@ def user_matrix(self) -> NumpyArray[float]:  # numpydoc ignore=RT01
     @user_matrix.setter
     @wraps(Prop3D.user_matrix.fset)  # type: ignore[attr-defined]
     def user_matrix(self, matrix: TransformLike) -> None:
-        self._prop3d.user_matrix = matrix
+        self._prop3d.user_matrix = matrix  # type: ignore[assignment]
         self._post_set_update()
 
     @property
---FILE---
@@ -527,7 +527,7 @@ def _toggle_chart_interaction(self, mouse_pos):
         # Loop over all renderers to see whether any charts need to be made interactive
         interactive_scene = None
         for renderer in self._plotter.renderers:
-            if interactive_scene is None and renderer.IsInViewport(*mouse_pos):
+            if interactive_scene is None and renderer.IsInViewport(*mouse_pos):  # type: ignore[misc]
                 # No interactive charts yet and mouse is within this renderer's viewport,
                 # so collect all charts indicated by the mouse (typically only one, except
                 # when there are overlapping charts).
---FILE---
@@ -179,7 +179,7 @@ def normalize(poly):
     # This is needed for asymmetric shapes (like a line) because otherwise the legend actor
     # will do its own scaling and skew the shape
     rect = normalize(pyvista.Rectangle())
-    legendface.points = np.append(legendface.points, rect.points, axis=0)
+    legendface.points = np.append(legendface.points, rect.points, axis=0)  # type: ignore[assignment]
     return legendface
 
 
@@ -515,7 +515,7 @@ def camera(self):  # numpydoc ignore=RT01
     @camera.setter
     def camera(self, source) -> None:
         self._camera = source
-        self.SetActiveCamera(self._camera)
+        self.SetActiveCamera(self._camera)  # type: ignore[arg-type]
         self.camera_position = CameraPosition(
             scale_point(source, source.position, invert=True),
             scale_point(source, source.focal_point, invert=True),
@@ -780,7 +780,7 @@ def add_border(self, color='white', width=2.0):
         lines = np.array([[2, 0, 1], [2, 1, 2], [2, 2, 3], [2, 3, 0]]).ravel()
 
         poly = pyvista.PolyData()
-        poly.points = points
+        poly.points = points  # type: ignore[assignment]
         poly.lines = lines
 
         coordinate = _vtk.vtkCoordinate()
---FILE---
@@ -410,8 +410,8 @@ def __init__(
         self._name = name
 
         _Prop3DMixin.__init__(self)
-        self.relative_position = relative_position
-        self.position = position
+        self.relative_position = relative_position  # type: ignore[assignment]
+        self.position = position  # type: ignore[method-assign]
         self.size = size
 
     @property
---FILE---
@@ -1368,9 +1368,9 @@ def __init__(self):
         self._classic.name = 'classic'
         self._classic.slider_length = 0.02
         self._classic.slider_width = 0.04
-        self._classic.slider_color = 'gray'
+        self._classic.slider_color = 'gray'  # type: ignore[assignment]
         self._classic.tube_width = 0.005
-        self._classic.tube_color = 'white'
+        self._classic.tube_color = 'white'  # type: ignore[assignment]
         self._classic.cap_opacity = 1
         self._classic.cap_length = 0.01
         self._classic.cap_width = 0.02
@@ -1379,9 +1379,9 @@ def __init__(self):
         self._modern.name = 'modern'
         self._modern.slider_length = 0.02
         self._modern.slider_width = 0.04
-        self._modern.slider_color = (110, 113, 117)
+        self._modern.slider_color = (110, 113, 117)  # type: ignore[assignment]
         self._modern.tube_width = 0.04
-        self._modern.tube_color = (178, 179, 181)
+        self._modern.tube_color = (178, 179, 181)  # type: ignore[assignment]
         self._modern.cap_opacity = 0
         self._modern.cap_length = 0.01
         self._modern.cap_width = 0.02
@@ -3326,16 +3326,16 @@ def __init__(self):
         """Initialize the theme."""
         super().__init__()
         self.name = 'dark'
-        self.background = 'black'
+        self.background = 'black'  # type: ignore[assignment]
         self.cmap = 'viridis'
-        self.font.color = 'white'
+        self.font.color = 'white'  # type: ignore[assignment]
         self.show_edges = False
-        self.color = 'lightblue'
-        self.outline_color = 'white'
-        self.edge_color = 'white'
-        self.axes.x_color = 'tomato'
-        self.axes.y_color = 'seagreen'
-        self.axes.z_color = 'blue'
+        self.color = 'lightblue'  # type: ignore[assignment]
+        self.outline_color = 'white'  # type: ignore[assignment]
+        self.edge_color = 'white'  # type: ignore[assignment]
+        self.axes.x_color = 'tomato'  # type: ignore[assignment]
+        self.axes.y_color = 'seagreen'  # type: ignore[assignment]
+        self.axes.z_color = 'blue'  # type: ignore[assignment]
 
 
 class ParaViewTheme(Theme):
@@ -3359,18 +3359,18 @@ def __init__(self):
         """Initialize theme."""
         super().__init__()
         self.name = 'paraview'
-        self.background = 'paraview'
+        self.background = 'paraview'  # type: ignore[assignment]
         self.cmap = 'coolwarm'
         self.font.family = 'arial'
         self.font.label_size = 16
-        self.font.color = 'white'
+        self.font.color = 'white'  # type: ignore[assignment]
         self.show_edges = False
-        self.color = 'white'
-        self.outline_color = 'white'
-        self.edge_color = 'black'
-        self.axes.x_color = 'tomato'
-        self.axes.y_color = 'gold'
-        self.axes.z_color = 'green'
+        self.color = 'white'  # type: ignore[assignment]
+        self.outline_color = 'white'  # type: ignore[assignment]
+        self.edge_color = 'black'  # type: ignore[assignment]
+        self.axes.x_color = 'tomato'  # type: ignore[assignment]
+        self.axes.y_color = 'gold'  # type: ignore[assignment]
+        self.axes.z_color = 'green'  # type: ignore[assignment]
 
 
 class DocumentTheme(Theme):
@@ -3404,19 +3404,19 @@ def __init__(self):
         """Initialize the theme."""
         super().__init__()
         self.name = 'document'
-        self.background = 'white'
+        self.background = 'white'  # type: ignore[assignment]
         self.cmap = 'viridis'
         self.font.size = 18
         self.font.title_size = 18
         self.font.label_size = 18
-        self.font.color = 'black'
+        self.font.color = 'black'  # type: ignore[assignment]
         self.show_edges = False
-        self.color = 'lightblue'
-        self.outline_color = 'black'
-        self.edge_color = 'black'
-        self.axes.x_color = 'tomato'
-        self.axes.y_color = 'seagreen'
-        self.axes.z_color = 'blue'
+        self.color = 'lightblue'  # type: ignore[assignment]
+        self.outline_color = 'black'  # type: ignore[assignment]
+        self.edge_color = 'black'  # type: ignore[assignment]
+        self.axes.x_color = 'tomato'  # type: ignore[assignment]
+        self.axes.y_color = 'seagreen'  # type: ignore[assignment]
+        self.axes.z_color = 'blue'  # type: ignore[assignment]
 
 
 class DocumentProTheme(DocumentTheme):
---FILE---
@@ -431,7 +431,7 @@ def handler(viewer, src, **kwargs):
         iframe_attrs = {}
         src = build_url(
             server,
-            ui=plotter._id_name,
+            ui=plotter._id_name,  # type: ignore[assignment]
             server_proxy_enabled=server_proxy_enabled,
             server_proxy_prefix=server_proxy_prefix,
             host=kwargs.get('host', 'localhost'),
---FILE---
@@ -401,7 +401,6 @@ ignore = [
   'PLR0915', # Too many statements
   'PLR2004', # Magic value used in comparison
   'PT030',
-  'PT031',
   'Q0',      # Quotes (temporary)
   'RET505',  # https://github.com/pyvista/pyvista/pull/5911
   'RET506',  # https://github.com/pyvista/pyvista/pull/5911
---FILE---
@@ -353,6 +353,9 @@
 from vtkmodules.vtkFiltersCore import vtkImplicitPolyDataDistance as vtkImplicitPolyDataDistance
 from vtkmodules.vtkFiltersCore import vtkMarchingCubes as vtkMarchingCubes
 from vtkmodules.vtkFiltersCore import vtkMassProperties as vtkMassProperties
+
+with contextlib.suppress(ImportError):  # Introduced VTK 9.4
+    from vtkmodules.vtkFiltersCore import vtkOrientPolyData as vtkOrientPolyData
 from vtkmodules.vtkFiltersCore import vtkPointDataToCellData as vtkPointDataToCellData
 from vtkmodules.vtkFiltersCore import vtkPolyDataNormals as vtkPolyDataNormals
 from vtkmodules.vtkFiltersCore import vtkQuadricDecimation as vtkQuadricDecimation
---FILE---
@@ -1714,15 +1714,27 @@ def _is_small_number(num) -> bool | np.bool_:
             )
 
         if orient_faces and output.n_cells > 0:
-            # Orient the faces but discard the normals array
-            output.compute_normals(
-                cell_normals=True,
-                point_normals=False,
-                consistent_normals=True,
-                auto_orient_normals=True,
-                inplace=True,
-            )
-            del output.cell_data['Normals']
+            if pyvista.vtk_version_info >= (9, 4):
+                filter_ = _vtk.vtkOrientPolyData()
+                filter_.SetInputData(output)
+                filter_.ConsistencyOn()
+                filter_.AutoOrientNormalsOn()
+                filter_.NonManifoldTraversalOn()
+                filter_.Update()
+                oriented = wrap(filter_.GetOutput())
+                output.points = oriented.points
+                output.faces = oriented.faces
+            else:
+                # Orient the faces but discard the normals array
+                output.compute_normals(
+                    cell_normals=True,
+                    point_normals=False,
+                    consistent_normals=True,
+                    auto_orient_normals=True,
+                    non_manifold_traversal=True,
+                    inplace=True,
+                )
+                del output.cell_data['Normals']
         return output
 
     def points_to_cells(  # type: ignore[misc]
---FILE---
@@ -914,13 +914,27 @@ def _generate_rectilinear_coords(
             Rectilinear coordinates over the three dimensions.
 
         """
-        # Use linspace to avoid rounding error accumulation
         dims = self.dimensions
         spacing = self.spacing
         origin = self.origin
-        return [
-            (np.linspace(0, (dims[i] - 1) * spacing[i], dims[i]) + origin[i]) for i in range(3)
-        ]
+        offset = self.offset
+        direction = self.direction_matrix
+
+        # Off-axis rotation is not supported by RectilinearGrid
+        if np.allclose(np.abs(direction), np.eye(3)):
+            sign = np.diagonal(direction)
+        else:
+            sign = np.array((1.0, 1.0, 1.0))
+            msg = (
+                'The direction matrix is not a diagonal matrix and cannot be used when casting to '
+                'RectilinearGrid.\nThe direction is ignored. Consider casting to StructuredGrid '
+                'instead.'
+            )
+            warnings.warn(msg, RuntimeWarning)
+
+        # Use linspace to avoid rounding error accumulation
+        ijk = [np.linspace(offset[i], offset[i] + dims[i] - 1, dims[i]) for i in range(3)]
+        return [ijk[axis] * spacing[axis] * sign[axis] + origin[axis] for axis in range(3)]
 
     @property
     def extent(
---FILE---
@@ -503,21 +503,21 @@ def test_cell_types():
 def test_n_cells_deprecated():
     with pytest.warns(pv.PyVistaDeprecationWarning):
         _ = pv.core.cell.CellArray([3, 0, 1, 2], n_cells=1)
-        if pv._version.version_info[:2] > (0, 47):
-            msg = 'Convert `n_cells` deprecation warning to error'
-            raise RuntimeError(msg)
-        if pv._version.version_info[:2] > (0, 48):
-            msg = 'Remove `n_cells` constructor kwarg'
-            raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 47):
+        msg = 'Convert `n_cells` deprecation warning to error'
+        raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 48):
+        msg = 'Remove `n_cells` constructor kwarg'
+        raise RuntimeError(msg)
 
 
 @pytest.mark.parametrize('deep', [True, False])
 def test_deep_deprecated(deep: bool):
     with pytest.warns(pv.PyVistaDeprecationWarning):
         _ = pv.core.cell.CellArray([3, 0, 1, 2], deep=deep)
-        if pv._version.version_info[:2] > (0, 47):
-            msg = 'Convert `deep` deprecation warning to error'
-            raise RuntimeError(msg)
-        if pv._version.version_info[:2] > (0, 48):
-            msg = 'Remove `deep` constructor kwarg'
-            raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 47):
+        msg = 'Convert `deep` deprecation warning to error'
+        raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 48):
+        msg = 'Remove `deep` constructor kwarg'
+        raise RuntimeError(msg)
---FILE---
@@ -511,8 +511,9 @@ def test_compute_cell_quality():
     mesh = pv.ParametricEllipsoid().triangulate().decimate(0.8)
     with pytest.warns(PyVistaDeprecationWarning):
         qual = mesh.compute_cell_quality(progress_bar=True)
-        assert 'CellQuality' in qual.array_names
-        with pytest.raises(KeyError):
+    assert 'CellQuality' in qual.array_names
+    with pytest.raises(KeyError):
+        with pytest.warns(PyVistaDeprecationWarning):
             qual = mesh.compute_cell_quality(quality_measure='foo', progress_bar=True)
 
 
---FILE---
@@ -1539,10 +1539,23 @@ def mesh():
     return examples.load_globe()
 
 
+def test_active_t_coords_deprecated(mesh):
+    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
+        t_coords = mesh.active_t_coords
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated property'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
+        mesh.active_t_coords = t_coords
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated property'
+        raise RuntimeError(msg)
+
+
 def test_active_array_info_deprecated():
     match = 'ActiveArrayInfo is deprecated. Use ActiveArrayInfoTuple instead.'
     with pytest.warns(PyVistaDeprecationWarning, match=match):
         pv.core.dataset.ActiveArrayInfo(association=pv.FieldAssociation.POINT, name='name')
-        if pv._version.version_info[:2] > (0, 48):
-            msg = 'Remove this deprecated class'
-            raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 48):
+        msg = 'Remove this deprecated class'
+        raise RuntimeError(msg)
---FILE---
@@ -1438,7 +1438,7 @@ def check_deprecation():
             max_time=1,
             max_step_length=0.1,
         )
-        check_deprecation()
+    check_deprecation()
     assert np.isclose(stream.length, 1)
 
     with pytest.warns(
@@ -1452,7 +1452,7 @@ def check_deprecation():
             max_time=5,
             max_length=1,
         )
-        check_deprecation()
+    check_deprecation()
     assert np.isclose(stream.length, 1)
 
 
---FILE---
@@ -17,6 +17,7 @@
 import pytest
 
 import pyvista as pv
+from pyvista.core.errors import PyVistaDeprecationWarning
 from pyvista.core.utilities.arrays import FieldAssociation
 from pyvista.core.utilities.arrays import convert_array
 
@@ -692,6 +693,34 @@ def test_complex(plane, dtype_str):
     assert np.issubdtype(plane.point_data[name].dtype, real_type)
 
 
+def test_active_t_coords_deprecated():
+    mesh = pv.Cube()
+    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
+        t_coords = mesh.point_data.active_t_coords
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated property'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
+        mesh.point_data.active_t_coords = t_coords
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated property'
+        raise RuntimeError(msg)
+
+
+def test_active_t_coords_name_deprecated():
+    mesh = pv.Cube()
+    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
+        name = mesh.point_data.active_t_coords_name
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated property'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
+        mesh.point_data.active_t_coords_name = name
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated property'
+        raise RuntimeError(msg)
+
+
 @pytest.mark.parametrize('copy', [True, False])
 def test_update(uniform, copy):
     new_mesh = pv.ImageData(dimensions=uniform.dimensions)
---FILE---
@@ -1042,11 +1042,27 @@ def test_cast_uniform_to_structured():
 
 def test_cast_uniform_to_rectilinear():
     grid = examples.load_uniform()
+    grid.offset = (1, 2, 3)
+    grid.direction_matrix = np.diag((-1.0, 1.0, 1.0))
+    grid.spacing = (1.1, 2.2, 3.3)
     rectilinear = grid.cast_to_rectilinear_grid()
     assert rectilinear.n_points == grid.n_points
     assert rectilinear.n_arrays == grid.n_arrays
     assert rectilinear.bounds == grid.bounds
 
+    grid.direction_matrix = pv.Transform().rotate_x(30).matrix[:3, :3]
+    match = (
+        'The direction matrix is not a diagonal matrix and cannot be used when casting to '
+        'RectilinearGrid.\nThe direction is ignored. Consider casting to StructuredGrid instead.'
+    )
+    with pytest.warns(RuntimeWarning, match=match):
+        rectilinear = grid.cast_to_rectilinear_grid()
+    # Input has orientation, output does not
+    assert rectilinear.bounds != grid.bounds
+    # Test output has orientation component removed
+    grid.direction_matrix = np.eye(3)
+    assert rectilinear.bounds == grid.bounds
+
 
 def test_cast_image_data_with_float_spacing_to_rectilinear():
     # https://github.com/pyvista/pyvista/pull/6656
---FILE---
@@ -920,24 +920,24 @@ def test_pad_image_deprecation(zero_dimensionality_image):
     match = 'Use of `pad_singleton_dims=True` is deprecated. Use `dimensionality="3D"` instead'
     with pytest.warns(PyVistaDeprecationWarning, match=match):
         zero_dimensionality_image.pad_image(pad_value=1, pad_singleton_dims=True)
-        if pv._version.version_info[:2] > (0, 47):
-            msg = 'Passing `pad_singleton_dims` should raise an error.'
-            raise RuntimeError(msg)
-        if pv._version.version_info[:2] > (0, 48):
-            msg = 'Remove `pad_singleton_dims`.'
-            raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 47):
+        msg = 'Passing `pad_singleton_dims` should raise an error.'
+        raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 48):
+        msg = 'Remove `pad_singleton_dims`.'
+        raise RuntimeError(msg)
 
     match = (
         'Use of `pad_singleton_dims=False` is deprecated. Use `dimensionality="preserve"` instead'
     )
     with pytest.warns(PyVistaDeprecationWarning, match=match):
         zero_dimensionality_image.pad_image(pad_value=1, pad_singleton_dims=False)
-        if pv._version.version_info[:2] > (0, 47):
-            msg = 'Passing `pad_singleton_dims` should raise an error.'
-            raise RuntimeError(msg)
-        if pv._version.version_info[:2] > (0, 48):
-            msg = 'Remove `pad_singleton_dims`.'
-            raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 47):
+        msg = 'Passing `pad_singleton_dims` should raise an error.'
+        raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 48):
+        msg = 'Remove `pad_singleton_dims`.'
+        raise RuntimeError(msg)
 
 
 @pytest.fixture
---FILE---
@@ -5,6 +5,7 @@
 import vtk
 
 import pyvista as pv
+from pyvista.core.errors import PyVistaDeprecationWarning
 
 
 def test_spline():
@@ -139,6 +140,46 @@ def test_parametric_pseudosphere():
 def test_parametric_random_hills():
     geom = pv.ParametricRandomHills()
     assert geom.n_points
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(numberofhills=30)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(hillxvariance=30)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(hillyvariance=2.5)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(hillamplitude=2.5)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(randomseed=1)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(xvariancescalefactor=13)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(yvariancescalefactor=13)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
+    with pytest.warns(PyVistaDeprecationWarning):
+        geom = pv.ParametricRandomHills(amplitudescalefactor=13)
+    if pv._version.version_info[:2] > (0, 46):
+        msg = 'Remove this deprecated parameter'
+        raise RuntimeError(msg)
     geom = pv.ParametricRandomHills(
         number_of_hills=30,
         hill_x_variance=30,
---FILE---
@@ -1410,12 +1410,12 @@ def test_n_faces_etc_deprecated(cells: str):
     kwargs = {cells: [3, 0, 1, 2], n_cells: 1}  # e.g. specify faces and n_faces
     with pytest.warns(pv.PyVistaDeprecationWarning):
         _ = pv.PolyData(np.zeros((3, 3)), **kwargs)
-        if pv._version.version_info[:2] > (0, 47):
-            msg = f'Convert `PolyData` `{n_cells}` deprecation warning to error'
-            raise RuntimeError(msg)
-        if pv._version.version_info[:2] > (0, 48):
-            msg = f'Remove `PolyData` `{n_cells} constructor kwarg'
-            raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 47):
+        msg = f'Convert `PolyData` `{n_cells}` deprecation warning to error'
+        raise RuntimeError(msg)
+    if pv._version.version_info[:2] > (0, 48):
+        msg = f'Remove `PolyData` `{n_cells} constructor kwarg'
+        raise RuntimeError(msg)
 
 
 @pytest.mark.parametrize('inplace', [True, False])
---FILE---
@@ -23,12 +23,12 @@
     ],
 )
 def test_core_errors_namespace(name):
+    import pyvista.errors as errors  # noqa: PLR0402
+
     with pytest.warns(
         PyVistaDeprecationWarning,
         match=rf'now imported as: `from pyvista\.core\.errors import {name}`\.',
     ):
-        import pyvista.errors as errors  # noqa: PLR0402
-
         assert hasattr(errors, name)
 
 
@@ -40,10 +40,10 @@ def test_core_errors_namespace(name):
     ],
 )
 def test_plotting_errors_namespace(name):
+    import pyvista.errors as errors  # noqa: PLR0402
+
     with pytest.warns(
         PyVistaDeprecationWarning,
         match=rf'now imported as: `from pyvista\.plotting\.errors import {name}`\.',
     ):
-        import pyvista.errors as errors  # noqa: PLR0402
-
         assert hasattr(errors, name)
---FILE---
@@ -16,9 +16,9 @@
 
 @pytest.mark.parametrize('name', namespace)
 def test_utilities_namespace(name):
-    with pytest.warns(PyVistaDeprecationWarning):
-        import pyvista.utilities as utilities  # noqa: PLR0402
+    import pyvista.utilities as utilities  # noqa: PLR0402
 
+    with pytest.warns(PyVistaDeprecationWarning):
         assert hasattr(utilities, name)
 
 
@@ -51,35 +51,43 @@ def test_utilities_modules(name):
     importlib.import_module(f'pyvista.utilities.{name}')
 
 
+def _import_all_utilities():
+    """Import all utilities to test deprecated namespace imports."""
+    import pyvista.utilities  # noqa: F401
+
+    # Import specific items to ensure they exist
+    from pyvista.utilities import NORMALS  # noqa: F401
+    from pyvista.utilities import abstract_class  # noqa: F401
+    from pyvista.utilities import assert_empty_kwargs  # noqa: F401
+    from pyvista.utilities import conditional_decorator  # noqa: F401
+    from pyvista.utilities import convert_string_array  # noqa: F401
+    from pyvista.utilities import generate_plane  # noqa: F401
+    from pyvista.utilities import get_array  # noqa: F401
+    from pyvista.utilities import get_array_association  # noqa: F401
+    from pyvista.utilities import get_vtk_type  # noqa: F401
+    from pyvista.utilities import threaded  # noqa: F401
+    from pyvista.utilities import try_callback  # noqa: F401
+    from pyvista.utilities import xvfb  # noqa: F401
+    from pyvista.utilities.algorithms import add_ids_algorithm  # noqa: F401
+    from pyvista.utilities.algorithms import algorithm_to_mesh_handler  # noqa: F401
+    from pyvista.utilities.algorithms import crinkle_algorithm  # noqa: F401
+    from pyvista.utilities.algorithms import outline_algorithm  # noqa: F401
+    from pyvista.utilities.algorithms import pointset_to_polydata_algorithm  # noqa: F401
+    from pyvista.utilities.algorithms import set_algorithm_input  # noqa: F401
+    from pyvista.utilities.errors import GPUInfo  # noqa: F401
+    from pyvista.utilities.geometric_objects import Arrow  # noqa: F401
+    from pyvista.utilities.geometric_objects import Cylinder  # noqa: F401
+    from pyvista.utilities.geometric_objects import PlatonicSolid  # noqa: F401
+    from pyvista.utilities.helpers import vtk_id_list_to_array  # noqa: F401
+    from pyvista.utilities.sphinx_gallery import _get_sg_image_scraper  # noqa: F401
+    from pyvista.utilities.xvfb import start_xvfb  # noqa: F401
+
+
 def test_common_utilities_import_paths():
     # These are `pyvista.utilities` imports found via search on GitHub
     # across multiple public repositories
     with pytest.warns(PyVistaDeprecationWarning):
-        from pyvista.utilities import NORMALS  # noqa: F401
-        from pyvista.utilities import abstract_class  # noqa: F401
-        from pyvista.utilities import assert_empty_kwargs  # noqa: F401
-        from pyvista.utilities import conditional_decorator  # noqa: F401
-        from pyvista.utilities import convert_string_array  # noqa: F401
-        from pyvista.utilities import generate_plane  # noqa: F401
-        from pyvista.utilities import get_array  # noqa: F401
-        from pyvista.utilities import get_array_association  # noqa: F401
-        from pyvista.utilities import get_vtk_type  # noqa: F401
-        from pyvista.utilities import threaded  # noqa: F401
-        from pyvista.utilities import try_callback  # noqa: F401
-        from pyvista.utilities import xvfb  # noqa: F401
-        from pyvista.utilities.algorithms import add_ids_algorithm  # noqa: F401
-        from pyvista.utilities.algorithms import algorithm_to_mesh_handler  # noqa: F401
-        from pyvista.utilities.algorithms import crinkle_algorithm  # noqa: F401
-        from pyvista.utilities.algorithms import outline_algorithm  # noqa: F401
-        from pyvista.utilities.algorithms import pointset_to_polydata_algorithm  # noqa: F401
-        from pyvista.utilities.algorithms import set_algorithm_input  # noqa: F401
-        from pyvista.utilities.errors import GPUInfo  # noqa: F401
-        from pyvista.utilities.geometric_objects import Arrow  # noqa: F401
-        from pyvista.utilities.geometric_objects import Cylinder  # noqa: F401
-        from pyvista.utilities.geometric_objects import PlatonicSolid  # noqa: F401
-        from pyvista.utilities.helpers import vtk_id_list_to_array  # noqa: F401
-        from pyvista.utilities.sphinx_gallery import _get_sg_image_scraper  # noqa: F401
-        from pyvista.utilities.xvfb import start_xvfb  # noqa: F401
+        _import_all_utilities()
 
 
 def test_failure_to_find():
---FILE---
@@ -818,9 +818,10 @@ def test_plotter_reset_key_events():
 
 
 def test_plotter_update_coordinates(sphere):
-    with pytest.warns(PyVistaDeprecationWarning):
-        pl = pv.Plotter()
-        pl.add_mesh(sphere)
+    pl = pv.Plotter()
+    pl.add_mesh(sphere)
+
+    def _test_update_coordinates():
         pl.update_coordinates(sphere.points * 2.0)
         if pv._version.version_info[:2] > (0, 46):
             msg = 'Convert error this method'
@@ -829,6 +830,9 @@ def test_plotter_update_coordinates(sphere):
             msg = 'Remove this method'
             raise RuntimeError(msg)
 
+    with pytest.warns(PyVistaDeprecationWarning):
+        _test_update_coordinates()
+
 
 @pytest.mark.usefixtures('global_variables_reset')
 def test_only_screenshots_flag(sphere, tmpdir):
---FILE---
@@ -753,15 +753,17 @@ def test_set_parallel_scale_invalid():
 def test_plot_no_active_scalars(sphere):
     plotter = pv.Plotter()
     plotter.add_mesh(sphere)
-    with pytest.raises(ValueError), pytest.warns(PyVistaDeprecationWarning):  # noqa: PT012, PT011
+
+    def _test_update_scalars_with_invalid_array():
         plotter.update_scalars(np.arange(5))
         if pv._version.version_info[:2] > (0, 46):
             msg = 'Convert error this method'
             raise RuntimeError(msg)
         if pv._version.version_info[:2] > (0, 47):
             msg = 'Remove this method'
             raise RuntimeError(msg)
-    with pytest.raises(ValueError), pytest.warns(PyVistaDeprecationWarning):  # noqa: PT012, PT011
+
+    def _test_update_scalars_with_valid_array():
         plotter.update_scalars(np.arange(sphere.n_faces_strict))
         if pv._version.version_info[:2] > (0, 46):
             msg = 'Convert error this method'
@@ -770,6 +772,11 @@ def test_plot_no_active_scalars(sphere):
             msg = 'Remove this method'
             raise RuntimeError(msg)
 
+    with pytest.raises(ValueError), pytest.warns(PyVistaDeprecationWarning):  # noqa: PT011
+        _test_update_scalars_with_invalid_array()
+    with pytest.raises(ValueError), pytest.warns(PyVistaDeprecationWarning):  # noqa: PT011
+        _test_update_scalars_with_valid_array()
+
 
 def test_plot_show_bounds(sphere):
     plotter = pv.Plotter()
@@ -1261,28 +1268,36 @@ def test_axes():
 
 def test_box_axes():
     plotter = pv.Plotter()
-    with pytest.warns(pv.PyVistaDeprecationWarning):
+
+    def _test_add_axes_box():
         plotter.add_axes(box=True)
-    if pv._version.version_info[:2] > (0, 47):
-        msg = 'Convert error this function'
-        raise RuntimeError(msg)
-    if pv._version.version_info[:2] > (0, 48):
-        msg = 'Remove this function'
-        raise RuntimeError(msg)
+        if pv._version.version_info[:2] > (0, 47):
+            msg = 'Convert error this function'
+            raise RuntimeError(msg)
+        if pv._version.version_info[:2] > (0, 48):
+            msg = 'Remove this function'
+            raise RuntimeError(msg)
+
+    with pytest.warns(pv.PyVistaDeprecationWarning):
+        _test_add_axes_box()
     plotter.add_mesh(pv.Sphere())
     plotter.show()
 
 
 def test_box_axes_color_box():
     plotter = pv.Plotter()
-    with pytest.warns(pv.PyVistaDeprecationWarning):
+
+    def _test_add_axes_color_box():
         plotter.add_axes(box=True, box_args={'color_box': True})
-    if pv._version.version_info[:2] > (0, 47):
-        msg = 'Convert error this function'
-        raise RuntimeError(msg)
-    if pv._version.version_info[:2] > (0, 48):
-        msg = 'Remove this function'
-        raise RuntimeError(msg)
+        if pv._version.version_info[:2] > (0, 47):
+            msg = 'Convert error this function'
+            raise RuntimeError(msg)
+        if pv._version.version_info[:2] > (0, 48):
+            msg = 'Remove this function'
+            raise RuntimeError(msg)
+
+    with pytest.warns(pv.PyVistaDeprecationWarning):
+        _test_add_axes_color_box()
     plotter.add_mesh(pv.Sphere())
     plotter.show()
 
---FILE---
@@ -319,8 +319,8 @@ def test_poked_subplot_context():
 
 @pytest.mark.skip_plotting
 def test_add_pick_observer():
+    pl = pv.Plotter()
     with pytest.warns(PyVistaDeprecationWarning, match='`add_pick_obeserver` is deprecated'):
-        pl = pv.Plotter()
         pl.iren.add_pick_obeserver(empty_callback)
     pl = pv.Plotter()
     pl.iren.add_pick_observer(empty_callback)
---FILE---
@@ -388,7 +388,7 @@ def test_legend_add_entry_warning():
 
     with pytest.warns(UserWarning, match='Some of the arguments given to legend are not used'):
         pl.add_legend(legend_entries, size=(0.5, 0.5))
-        pl.show()
+    pl.show()
 
 
 def test_legend_add_entry_exception():
---FILE---
@@ -19,11 +19,14 @@
 @pytest.mark.skip_windows
 @pytest.mark.skip_mac
 def test_start_xvfb():
-    with pytest.warns(PyVistaDeprecationWarning):
+    def _test_start_xvfb():
         pv.start_xvfb()
-    if pv._version.version_info[:2] > (0, 48):
-        msg = 'Remove this method'
-        raise RuntimeError(msg)
+        if pv._version.version_info[:2] > (0, 48):
+            msg = 'Remove this method'
+            raise RuntimeError(msg)
+
+    with pytest.warns(PyVistaDeprecationWarning):
+        _test_start_xvfb()
 
 
 def test_start_xvfb_raises(monkeypatch: pytest.MonkeyPatch, mocker: MockerFixture):
---FILE---
@@ -0,0 +1,40 @@
+name: Tests
+
+on:
+  push:
+    branches: [main]
+  pull_request:
+    branches: [main]
+
+env:
+  ALLOW_PLOTTING: true
+  PYTEST_ADDOPTS: "--color=yes"
+
+permissions:
+  contents: read
+
+jobs:
+  test:
+    runs-on: ubuntu-latest
+    strategy:
+      matrix:
+        python-version: [3.9, "3.10", "3.11", "3.12", "3.13"]
+
+    steps:
+      - uses: actions/checkout@v4
+        with:
+          persist-credentials: false
+
+      - name: Set up Python ${{ matrix.python-version }}
+        uses: actions/setup-python@v5
+        with:
+          python-version: ${{ matrix.python-version }}
+
+      - name: Install dependencies
+        run: |
+          python -m pip install --upgrade pip
+          pip install . --group test
+
+      - name: Run tests
+        run: |
+          pytest -v --ignore=tests/plotting
---FILE---
@@ -235,9 +235,9 @@ def plot(  # noqa: PLR0917
         show_axes = pl.theme.axes.show
     if show_axes:
         if pl.theme.axes.box:
-            pl.add_box_axes()  # type: ignore[call-arg]
+            pl.add_box_axes()
         else:
-            pl.add_axes()  # type: ignore[call-arg]
+            pl.add_axes()
 
     if anti_aliasing:
         if anti_aliasing is True:
@@ -287,25 +287,25 @@ def plot(  # noqa: PLR0917
         pl.add_text(text)
 
     if show_grid:
-        pl.show_grid()  # type: ignore[call-arg]
+        pl.show_grid()
     elif show_bounds:
-        pl.show_bounds()  # type: ignore[call-arg]
+        pl.show_bounds()
 
     if cpos is None:
-        cpos = pl.get_default_cam_pos()  # type: ignore[call-arg]
+        cpos = pl.get_default_cam_pos()
         pl.camera_position = cpos
         pl.camera_set = False
     else:
         pl.camera_position = cpos
 
     if eye_dome_lighting:
-        pl.enable_eye_dome_lighting()  # type: ignore[call-arg]
+        pl.enable_eye_dome_lighting()
 
     if parallel_projection:
-        pl.enable_parallel_projection()  # type: ignore[call-arg]
+        pl.enable_parallel_projection()
 
     if ssao:
-        pl.enable_ssao()  # type: ignore[call-arg]
+        pl.enable_ssao()
 
     if zoom is not None:
         pl.camera.zoom(zoom)
---FILE---
@@ -213,7 +213,7 @@ def points_to_double(self) -> _PointSet:
 
         """
         if self.points.dtype != np.double:
-            self.points = self.points.astype(np.double)  # type: ignore[assignment]
+            self.points = self.points.astype(np.double)
         return self
 
     # todo: `transform_all_input_vectors` is not handled when modifying inplace
@@ -258,7 +258,7 @@ def translate(
 
         """
         if inplace:
-            self.points = self.points + np.asarray(xyz)  # type: ignore[assignment]
+            self.points = self.points + np.asarray(xyz)
             return self
         return pyvista.DataObjectFilters.translate(
             self,
---FILE---
@@ -815,7 +815,7 @@ def read_keywords(filename: str | Path, other_keywords: Sequence[str]) -> dict[s
         grid.hide_cells(~active, inplace=True)  # type: ignore[arg-type]
 
     # Store unused keywords in user dict
-    grid.user_dict = {k: v for k, v in keywords.items() if k not in property_keywords}  # type: ignore[assignment]
+    grid.user_dict = {k: v for k, v in keywords.items() if k not in property_keywords}
 
     return grid
 
---FILE---
@@ -308,7 +308,7 @@ def CylinderStructured(  # noqa: PLR0917
     grid.dimensions = [nr, theta_resolution + 1, z_resolution]
 
     # Center at origin
-    grid.points = grid.points - np.array(grid.center)  # type: ignore[assignment]
+    grid.points = grid.points - np.array(grid.center)
 
     # rotate initially to face +X direction
     grid.rotate_y(90, inplace=True)
@@ -387,7 +387,7 @@ def Arrow(  # noqa: PLR0917
     if scale == 'auto':
         scale = float(np.linalg.norm(direction))
     if isinstance(scale, (float, int)):
-        surf.points = surf.points * scale  # type: ignore[assignment]
+        surf.points = surf.points * scale
     elif scale is not None:
         msg = "Scale must be either float, int or 'auto'."  # type: ignore[unreachable]
         raise TypeError(msg)
@@ -2297,7 +2297,7 @@ def PlatonicSolid(
     solid.cell_data['FaceIndex'] = cell_data
     # scale and translate
     solid.scale(radius, inplace=True)
-    solid.points = solid.points + (np.asanyarray(center) - solid.center)  # type: ignore[assignment]
+    solid.points = solid.points + (np.asanyarray(center) - solid.center)
     return solid
 
 
---FILE---
@@ -85,7 +85,7 @@ def translate(
 
     surf.transform(trans, inplace=True)
     if not np.allclose(center, [0.0, 0.0, 0.0]):
-        surf.points = surf.points + np.array(center, dtype=surf.points.dtype)  # type: ignore[misc]
+        surf.points = surf.points + np.array(center, dtype=surf.points.dtype)
 
 
 if _vtk.vtk_version_info < (9, 3):
@@ -142,8 +142,8 @@ def __init__(  # noqa: PLR0917
         ) -> None:
             """Initialize the capsule source class."""
             super().__init__()
-            self.center = center  # type: ignore[assignment]
-            self.direction = direction  # type: ignore[assignment]
+            self.center = center
+            self.direction = direction
             self.radius = radius
             self.cylinder_length = cylinder_length
             self.theta_resolution = theta_resolution
@@ -368,8 +368,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the cone source class."""
         super().__init__()
-        self.center = center  # type: ignore[assignment]
-        self.direction = direction  # type: ignore[assignment]
+        self.center = center
+        self.direction = direction
         self.height = height
         self.capping = capping
         if angle is not None and radius is not None:
@@ -647,8 +647,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the cylinder source class."""
         super().__init__()
-        self.center = center  # type: ignore[assignment]
-        self.direction = direction  # type: ignore[assignment]
+        self.center = center
+        self.direction = direction
         self.radius = radius
         self.height = height
         self.resolution = resolution
@@ -862,7 +862,7 @@ def __init__(self: MultipleLinesSource, points: MatrixLike[float] | None = None)
         if points is None:
             points = [[-0.5, 0.0, 0.0], [0.5, 0.0, 0.0]]
         super().__init__()
-        self.points = points  # type: ignore[assignment]
+        self.points = points
 
     @property
     def points(self: MultipleLinesSource) -> NumpyArray[float]:
@@ -979,8 +979,8 @@ def __init__(  # noqa: PLR0917
         # Set params
         self.string = '' if string is None else string
         self._process_empty_string = process_empty_string
-        self.center = center  # type: ignore[assignment]
-        self.normal = normal  # type: ignore[assignment]
+        self.center = center
+        self.normal = normal
         self._height = height
         self._width = width
         self._depth = depth
@@ -1132,7 +1132,7 @@ def update(self: Text3DSource) -> None:
             # become uninitialized (+/- VTK_DOUBLE_MAX) if set to empty a second time
             if is_empty_string and self.process_empty_string:
                 # Add a single point to 'fix' the bounds
-                self._output.points = (0.0, 0.0, 0.0)  # type: ignore[assignment]
+                self._output.points = (0.0, 0.0, 0.0)
 
             self._transform_output()
             self._modified = False
@@ -1201,7 +1201,7 @@ def _transform_output(self: Text3DSource) -> None:
         out.points[:, 2] *= scale_d
 
         # Center points at origin
-        out.points = out.points - out.center  # type: ignore[assignment]
+        out.points = out.points - out.center
 
         # Move to final position.
         # Only rotate if non-default normal.
@@ -1210,7 +1210,7 @@ def _transform_output(self: Text3DSource) -> None:
             out.rotate_z(90, inplace=True)
             translate(out, self.center, self.normal)
         else:
-            out.points = out.points + self.center  # type: ignore[assignment]
+            out.points = out.points + self.center
 
 
 @no_new_attr
@@ -1270,9 +1270,9 @@ def __init__(  # noqa: PLR0917
         """Initialize the cube source class."""
         super().__init__()
         if bounds is not None:
-            self.bounds = bounds  # type: ignore[assignment]
+            self.bounds = bounds
         else:
-            self.center = center  # type: ignore[assignment]
+            self.center = center
             self.x_length = x_length
             self.y_length = y_length
             self.z_length = z_length
@@ -1494,7 +1494,7 @@ def __init__(  # noqa: PLR0917
         """Initialize the disc source class."""
         super().__init__()
         if center is not None:
-            self.center = center  # type: ignore[assignment]
+            self.center = center
         self.inner = inner
         self.outer = outer
         self.r_res = r_res
@@ -1670,8 +1670,8 @@ def __init__(
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.pointa = pointa  # type: ignore[assignment]
-        self.pointb = pointb  # type: ignore[assignment]
+        self.pointa = pointa
+        self.pointb = pointb
         self.resolution = resolution
 
     @property
@@ -1838,7 +1838,7 @@ def __init__(  # noqa: PLR0917
         super().__init__()
         self.radius = radius
         if center is not None:  # pragma: no cover
-            self.center = center  # type: ignore[assignment]
+            self.center = center
         self.theta_resolution = theta_resolution
         self.phi_resolution = phi_resolution
         self.start_theta = start_theta
@@ -2106,9 +2106,9 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize the polygon source class."""
         super().__init__()
-        self.center = center  # type: ignore[assignment]
+        self.center = center
         self.radius = radius
-        self.normal = normal  # type: ignore[assignment]
+        self.normal = normal
         self.n_sides = n_sides
         self.fill = fill
 
@@ -2398,10 +2398,10 @@ def __init__(  # noqa: PLR0917
         super().__init__()
         self.i_resolution = i_resolution
         self.j_resolution = j_resolution
-        self.center = center  # type: ignore[misc]
-        self.origin = origin  # type: ignore[misc]
-        self.point_a = point_a  # type: ignore[misc]
-        self.point_b = point_b  # type: ignore[misc]
+        self.center = center
+        self.origin = origin
+        self.point_a = point_a
+        self.point_b = point_b
 
     @property
     def i_resolution(self: PlaneSource) -> int:
@@ -2801,7 +2801,7 @@ def __init__(
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.bounds = bounds  # type: ignore[misc]
+        self.bounds = bounds
         self.level = level
         self.quads = quads
 
@@ -2942,8 +2942,8 @@ def __init__(  # noqa: PLR0917
     ) -> None:
         """Initialize source."""
         super().__init__()
-        self.center = center  # type: ignore[misc]
-        self.scale = scale  # type: ignore[misc]
+        self.center = center
+        self.scale = scale
         self.size = size
         self.theta_roundness = theta_roundness
         self.phi_roundness = phi_roundness
@@ -3302,12 +3302,12 @@ def __init__(
         self._tip_datasets_normalized = [pyvista.PolyData() for _ in range(3)]
 
         # Set geometry-dependent params
-        self.shaft_type = shaft_type  # type: ignore[misc]
+        self.shaft_type = shaft_type
         self.shaft_radius = shaft_radius
-        self.shaft_length = shaft_length  # type: ignore[misc]
-        self.tip_type = tip_type  # type: ignore[misc]
+        self.shaft_length = shaft_length
+        self.tip_type = tip_type
         self.tip_radius = tip_radius
-        self.tip_length = tip_length  # type: ignore[misc]
+        self.tip_length = tip_length
 
         # Set flags
         self._symmetric = symmetric
@@ -3677,7 +3677,7 @@ def _reset_shaft_and_tip_geometry(self: AxesGeometrySource) -> None:
                 new_face = [3, point_id, point_id, point_id]
 
                 # Update mesh
-                part.points = np.append(part.points, flipped_point, axis=0)  # type: ignore[misc]
+                part.points = np.append(part.points, flipped_point, axis=0)
                 part.faces = np.append(part.faces, new_face)
 
     def update(self: AxesGeometrySource) -> None:
@@ -3760,7 +3760,7 @@ def _normalize_part(part: PolyData) -> PolyData:
         """Scale and translate part to have origin-centered bounding box with edge length one."""
         # Center points at origin
         # mypy ignore since pyvista_ndarray is not compatible with np.ndarray, see GH#5434
-        part.points = part.points - part.center  # type: ignore[assignment]
+        part.points = part.points - part.center
 
         # Scale so bounding box edges have length one
         bnds = part.bounds
@@ -3862,10 +3862,10 @@ def __init__(
         self.sources = tuple(pyvista.PlaneSource() for _ in range(3))
 
         # Init properties
-        self.bounds = bounds  # type: ignore[misc]
-        self.resolution = resolution  # type: ignore[misc]
-        self.normal_sign = normal_sign  # type: ignore[misc]
-        self.names = names  # type: ignore[misc]
+        self.bounds = bounds
+        self.resolution = resolution
+        self.normal_sign = normal_sign
+        self.names = names
 
     @property
     def normal_sign(
@@ -4219,7 +4219,7 @@ def __init__(
         self.frame_width = frame_width
         self.shrink_factor = shrink_factor
         self.explode_factor = explode_factor
-        self.names = names  # type: ignore[assignment]
+        self.names = names
 
     @property
     def frame_width(self: CubeFacesSource) -> float | None:  # numpydoc ignore=RT01
---FILE---
@@ -2613,7 +2613,7 @@ def __init__(self, path):
         super().__init__(path)
 
     @wraps(BaseReader.read)
-    def read(self):
+    def read(self) -> Any:
         """Wrap the base reader to handle the vtk 9.1 --> 9.2 change."""
         try:
             with pyvista.VtkErrorCatcher(raise_errors=True):
---FILE---
@@ -255,7 +255,7 @@ def __init__(
     ) -> None:
         super().__init__()
         self.multiply_mode = multiply_mode
-        self.point = point  # type: ignore[assignment]
+        self.point = point
         self.check_finite = True
         if trans is not None:
             if isinstance(trans, Sequence):
@@ -266,7 +266,7 @@ def __init__(
                     # Init from sequence of transformations
                     [self.compose(t) for t in trans]
             else:
-                self.matrix = trans  # type: ignore[assignment]
+                self.matrix = trans
 
     def __add__(self: Transform, other: VectorLike[float]) -> Transform:
         """:meth:`translate` this transform using post-multiply semantics."""
---FILE---
@@ -270,7 +270,7 @@ def plot_wave(fps=30, frequency=1, wavetime=3, notebook=None):  # noqa: PLR0917
     # Start a plotter object and set the scalars to the Z height
     plotter = pyvista.Plotter(notebook=notebook)
     plotter.add_mesh(mesh, scalars='Height', show_scalar_bar=False, smooth_shading=True)
-    plotter.camera_position = cpos  # type: ignore[assignment]
+    plotter.camera_position = cpos
     plotter.show(
         title='Wave Example',
         window_size=[800, 600],
@@ -432,7 +432,7 @@ def plot_beam(notebook=None):
         rng=[-d.max(), d.max()],
         cmap=cmap,  # type: ignore[arg-type]
     )
-    plotter.camera_position = cpos  # type: ignore[assignment]
+    plotter.camera_position = cpos
     plotter.add_text('Static Beam Example')
     plotter.show()
 
@@ -496,7 +496,7 @@ def plot_datasets(dataset_type=None):
     ang = np.linspace(0, np.pi / 2, 10)
     r = np.linspace(6, 10, 8)
     z = [0]
-    ang, r, z = np.meshgrid(ang, r, z)  # type: ignore[assignment]
+    ang, r, z = np.meshgrid(ang, r, z)
 
     x = r * np.sin(ang)
     y = r * np.cos(ang)
@@ -508,20 +508,20 @@ def plot_datasets(dataset_type=None):
     points = pyvista.PolyData([[1.0, 2.0, 2.0], [2.0, 2.0, 2.0]])
 
     line = pyvista.Line()
-    line.points += np.array((2, 0, 0))  # type: ignore[misc]
+    line.points += np.array((2, 0, 0))
     line.clear_data()
 
     tri = pyvista.Triangle()
-    tri.points += np.array([0, 1, 0])  # type: ignore[misc]
+    tri.points += np.array([0, 1, 0])
     circ = pyvista.Circle()
-    circ.points += np.array([1.5, 1.5, 0])  # type: ignore[misc]
+    circ.points += np.array([1.5, 1.5, 0])
 
     poly = tri + circ
 
     ###########################################################################
     # unstructuredgrid
     pyr = pyvista.Pyramid()
-    pyr.points *= 0.7  # type: ignore[misc]
+    pyr.points *= 0.7
     cube = pyvista.Cube(center=(2, 0, 0))
     ugrid = circ + pyr + cube + tri
 
@@ -552,7 +552,7 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'ImageData']:
         pl.add_mesh(image)
         pl.add_mesh(image.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
 
     # RectilinearGrid
     if dataset_type is None:
@@ -561,7 +561,7 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'RectilinearGrid']:
         pl.add_mesh(rec_grid)
         pl.add_mesh(rec_grid.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
 
     # StructuredGrid
     if dataset_type is None:
@@ -570,6 +570,6 @@ def plot_datasets(dataset_type=None):
     if dataset_type in [None, 'StructuredGrid']:
         pl.add_mesh(struct_grid)
         pl.add_mesh(struct_grid.extract_all_edges(), color='k', style='wireframe', line_width=2)
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
 
     pl.show()
---FILE---
@@ -120,7 +120,7 @@ def logo_letters(merge=False, depth=0.3):  # noqa: FBT002
         the keys are the letters and the values are the respective meshes.
 
     """
-    mesh_letters = pyvista.PolyData() if merge else {}  # type: ignore[var-annotated]
+    mesh_letters = pyvista.PolyData() if merge else {}
 
     # spacing between letters
     space_factor = 0.9
@@ -314,7 +314,7 @@ def plot_logo(  # noqa: PLR0917
 
     # finalize plot and show it
     plotter.set_background(kwargs.pop('background', 'white'))
-    plotter.camera_position = 'xy'  # type: ignore[assignment]
+    plotter.camera_position = 'xy'
     if 'zoom' in kwargs:
         plotter.camera.zoom(kwargs.pop('zoom'))
 
---FILE---
@@ -158,13 +158,13 @@ def _get_tuple(actor_or_actors):
         self.label_size = label_size
         self.label_position = label_position
 
-        self.position = position  # type: ignore[assignment]
-        self.orientation = orientation  # type: ignore[assignment]
-        self.scale = scale  # type: ignore[assignment]
-        self.origin = origin  # type: ignore[assignment]
-        self.user_matrix = user_matrix  # type: ignore[assignment]
+        self.position = position
+        self.orientation = orientation
+        self.scale = scale
+        self.origin = origin
+        self.user_matrix = user_matrix
 
-        self._name = name  # type: ignore[assignment]
+        self._name = name
 
     @property
     def parts(self):
@@ -1583,10 +1583,10 @@ def __init__(
             name=name,
         )
 
-        self.opacity = opacity  # type: ignore[assignment]
+        self.opacity = opacity
         self.label_mode = label_mode
         self.label_offset = label_offset
-        self.label_edge = label_edge  # type: ignore[assignment]
+        self.label_edge = label_edge
 
         # Set default properties
         for actor in self._plane_actors:
---FILE---
@@ -515,7 +515,7 @@ def import_gltf(self, filename: str | Path, set_camera: bool = True) -> None:  #
 
         # set camera position to a three.js viewing perspective
         if set_camera:
-            self.camera_position = 'xy'  # type: ignore[assignment]
+            self.camera_position = 'xy'
 
     def import_vrml(self, filename: str | Path) -> None:
         """Import a VRML file into the plotter.
@@ -1975,7 +1975,7 @@ def window_size_context(
             return
         size_before = self.window_size
         if window_size is not None:
-            self.window_size = window_size  # type: ignore[assignment]
+            self.window_size = window_size
         try:
             yield self
         finally:
@@ -3605,7 +3605,7 @@ def add_mesh(  # noqa: PLR0917
         if style == 'points_gaussian':
             self.mapper = PointGaussianMapper(theme=self.theme, emissive=emissive)
         else:
-            self.mapper = DataSetMapper(theme=self.theme)  # type: ignore[assignment]
+            self.mapper = DataSetMapper(theme=self.theme)
 
         if render_lines_as_tubes and show_edges:
             warnings.warn(
@@ -3749,7 +3749,7 @@ def add_mesh(  # noqa: PLR0917
                 silhouette_actor = self.add_silhouette(algo or mesh, **silhouette)
             else:
                 silhouette_actor = self.add_silhouette(algo or mesh)
-            silhouette_actor.user_matrix = user_matrix  # type: ignore[assignment]
+            silhouette_actor.user_matrix = user_matrix
 
         scalar_bar_args = cast('ScalarBarArgs', scalar_bar_args)
         # Try to plot something if no preference given
@@ -3837,7 +3837,7 @@ def add_mesh(  # noqa: PLR0917
         set_algorithm_input(self.mapper, algo or mesh)
 
         actor = Actor(mapper=self.mapper)
-        actor.user_matrix = user_matrix  # type: ignore[assignment]
+        actor.user_matrix = user_matrix
 
         if texture is not None:
             if isinstance(texture, np.ndarray):
@@ -4543,7 +4543,7 @@ def add_volume(  # noqa: PLR0917
                 f'{", ".join(mappers_lookup.keys())}'
             )
             raise TypeError(msg)
-        self.mapper = mappers_lookup[mapper](theme=self._theme)  # type: ignore[assignment]
+        self.mapper = mappers_lookup[mapper](theme=self._theme)
 
         # Set scalars range
         min_, max_ = None, None
@@ -4599,7 +4599,7 @@ def add_volume(  # noqa: PLR0917
 
         self.volume = Volume()
         self.volume.mapper = self.mapper
-        self.volume.user_matrix = user_matrix  # type: ignore[assignment]
+        self.volume.user_matrix = user_matrix
 
         self.volume.prop = VolumeProperty(
             lookup_table=self.mapper.lookup_table,
@@ -4759,7 +4759,7 @@ def update_scalar_bar_range(
             if not hasattr(self, 'mapper'):
                 msg = 'This plotter does not have an active mapper.'
                 raise AttributeError(msg)
-            self.mapper.scalar_range = clim  # type: ignore[assignment]
+            self.mapper.scalar_range = clim
             return
 
         try:
@@ -4790,7 +4790,7 @@ def clear(self) -> None:
         self.renderers.clear()
         self.scalar_bars.clear()
         self.mesh = None
-        self.mapper = None  # type: ignore[assignment]
+        self.mapper = None
 
     def link_views(self, views: int | Iterable[int] | None = 0) -> None:
         """Link the views' cameras.
@@ -5095,7 +5095,7 @@ def close(self) -> None:
         # reset scalar bars
         self.scalar_bars.clear()
         self.mesh = None
-        self.mapper = None  # type: ignore[assignment]
+        self.mapper = None
 
         # grab the display id before clearing the window
         # this is an experimental feature
@@ -5133,8 +5133,8 @@ def deep_clean(self) -> None:
         if hasattr(self, 'renderers'):
             self.renderers.deep_clean()
         self.mesh = None
-        self.mapper = None  # type: ignore[assignment]
-        self.volume = None  # type: ignore[assignment]
+        self.mapper = None
+        self.volume = None
         self.text: pyvista.CornerAnnotation | Text | None = None
 
     @_deprecate_positional_args(allowed=['text'])
@@ -5528,7 +5528,7 @@ def get_image_depth(
             self._image_depth_null = np.logical_or(zval < -far, np.isclose(zval, -far))
 
         if fill_value is not None:
-            zval[self._image_depth_null] = fill_value  # type: ignore[index]
+            zval[self._image_depth_null] = fill_value
 
         return zval
 
@@ -6977,7 +6977,7 @@ def __init__(  # noqa: PLR0917
             interactor = None
 
         # Add ren win and interactor
-        self.iren = RenderWindowInteractor(self, light_follow_camera=False, interactor=interactor)  # type: ignore[assignment]
+        self.iren = RenderWindowInteractor(self, light_follow_camera=False, interactor=interactor)
         self.iren.set_render_window(self.render_window)  # type: ignore[attr-defined]
         self.reset_key_events()
         self.enable_trackball_style()  # type: ignore[call-arg] # internally calls update_style()
@@ -7229,7 +7229,7 @@ def fun(plotter):
             self.render_window.SetSize(window_size[0], window_size[1])
 
         # reset unless camera for the first render unless camera is set
-        self.camera_position = cpos  # type: ignore[assignment]
+        self.camera_position = cpos
         self._on_first_render_request()
 
         # handle plotter notebook
---FILE---
@@ -22,19 +22,20 @@ updates:
     labels:
       - "maintenance"
       - "dependencies"
+
   - package-ecosystem: "github-actions"
     directory: "/"
     schedule:
       interval: "weekly"
     open-pull-requests-limit: 2
     groups:
-      artifacts:
+      gha:
         patterns:
-          - "actions/upload-artifact"
-          - "actions/download-artifact"
+          - "*"
     labels:
       - "maintenance"
       - "dependencies"
+
   - package-ecosystem: "devcontainers"
     directory: "/"
     schedule:
---FILE---
@@ -1,40 +0,0 @@
-name: Tests
-
-on:
-  push:
-    branches: [main]
-  pull_request:
-    branches: [main]
-
-env:
-  ALLOW_PLOTTING: true
-  PYTEST_ADDOPTS: "--color=yes"
-
-permissions:
-  contents: read
-
-jobs:
-  test:
-    runs-on: ubuntu-latest
-    strategy:
-      matrix:
-        python-version: [3.9, "3.10", "3.11", "3.12", "3.13"]
-
-    steps:
-      - uses: actions/checkout@v4
-        with:
-          persist-credentials: false
-
-      - name: Set up Python ${{ matrix.python-version }}
-        uses: actions/setup-python@v5
-        with:
-          python-version: ${{ matrix.python-version }}
-
-      - name: Install dependencies
-        run: |
-          python -m pip install --upgrade pip
-          pip install . --group test
-
-      - name: Run tests
-        run: |
-          pytest -v --ignore=tests/plotting
---FILE---
@@ -677,7 +677,7 @@ Vectors, Texture Coords, and Normals Attributes
 Both cell and point data can also store the following "special" attributes in addition to :attr:`active_scalars <pyvista.DataSet.active_scalars>`:
 
 * :attr:`active_normals <pyvista.DataSet.active_normals>`
-* :attr:`active_t_coords <pyvista.DataSet.active_t_coords>`
+* :attr:`active_texture_coordinates <pyvista.DataSet.active_texture_coordinates>`
 * :attr:`active_vectors <pyvista.DataSet.active_vectors>`
 
 
@@ -694,8 +694,8 @@ it will be computed.
 
 Active Texture Coordinates
 ~~~~~~~~~~~~~~~~~~~~~~~~~~
-The :attr:`active_t_coords
-<pyvista.DataSet.active_t_coords>` array is used for
+The :attr:`active_texture_coordinates
+<pyvista.DataSet.active_texture_coordinates>` array is used for
 rendering textures. See :ref:`texture_example` for examples using
 this array.
 
---FILE---
@@ -2261,61 +2261,6 @@ def _frog_files_func():
 
 
 @_deprecate_positional_args
-def download_frog_tissue(load=True):  # noqa: FBT002
-    """Download frog tissue dataset.
-
-    This dataset contains tissue segmentation labels for the frog dataset.
-
-    .. deprecated:: 0.44.0
-
-        This example does not load correctly on some systems and has been deprecated.
-        Use :func:`~pyvista.examples.examples.load_frog_tissues` instead.
-
-    Parameters
-    ----------
-    load : bool, default: True
-        Load the dataset after downloading it when ``True``.  Set this
-        to ``False`` and only the filename will be returned.
-
-    Returns
-    -------
-    pyvista.ImageData | str
-        DataSet or filename depending on ``load``.
-
-    .. seealso::
-
-        :ref:`Frog Tissue Dataset <frog_tissue_dataset>`
-            See this dataset in the Dataset Gallery for more info.
-
-        :ref:`Frog Dataset <frog_dataset>`
-
-        :ref:`medical_dataset_gallery`
-            Browse other medical datasets.
-
-    """
-    # Deprecated on v0.44.0, estimated removal on v0.47.0
-    warnings.warn(
-        'This example is deprecated and will be removed in v0.47.0. '
-        'Use `load_frog_tissues` instead.',
-        PyVistaDeprecationWarning,
-    )
-    if pyvista._version.version_info >= (0, 47):
-        msg = 'Remove this deprecated function'
-        raise RuntimeError(msg)
-
-    return _download_dataset(_dataset_frog_tissue, load=load)
-
-
-def _frog_tissue_files_func():
-    # Multiple files needed for read, but only one gets loaded
-    frog_tissue_zraw = _DownloadableFile('froggy/frogtissue.zraw')
-    frog_tissue_mhd = _SingleFileDownloadableDatasetLoader('froggy/frogtissue.mhd')
-    return frog_tissue_mhd, frog_tissue_zraw
-
-
-_dataset_frog_tissue = _MultiFileDownloadableDatasetLoader(_frog_tissue_files_func)
-
-
 @_deprecate_positional_args
 def download_chest(load=True):  # noqa: FBT002
     """Download chest dataset.
---FILE---
@@ -5017,57 +5017,6 @@ def update_scalars(self, scalars, mesh=None, render: bool = True) -> None:  # no
             self.render()
 
     @_deprecate_positional_args(allowed=['points'])
-    def update_coordinates(
-        self,
-        points: MatrixLike[float] | VectorLike[float],
-        mesh: _vtk.vtkPolyData | _vtk.vtkUnstructuredGrid | None = None,
-        render: bool | None = True,  # noqa: FBT001, FBT002
-    ) -> None:
-        """Update the points of an object in the plotter.
-
-        .. deprecated:: 0.43.0
-            This method is deprecated and will be removed in a future version of
-            PyVista. It is functionally equivalent to directly modifying the
-            points of a mesh in-place.
-
-            .. code-block:: python
-
-                # Modify the points in place
-                mesh.points = points
-                # Explicitly call render if needed
-                plotter.render()
-
-        Parameters
-        ----------
-        points : np.ndarray
-            Points to replace existing points.
-
-        mesh : vtk.PolyData | vtk.UnstructuredGrid, optional
-            Object that has already been added to the Plotter.  If ``None``, uses
-            last added mesh.
-
-        render : bool, default: True
-            Force a render when True.
-
-        """
-        # Deprecated on 0.43.0, estimated removal on v0.46.0
-        warnings.warn(
-            'This method is deprecated and will be removed in a future version of '
-            'PyVista. Directly modify the points of a mesh in-place instead.',
-            PyVistaDeprecationWarning,
-        )
-        if mesh is None:
-            mesh = self.mesh  # type: ignore[assignment]
-
-        mesh.points = points  # type: ignore[union-attr]
-
-        # only render when the plotter has already been shown
-        if render is None:
-            render = not self._first_time
-
-        if render:
-            self.render()
-
     def _clear_ren_win(self) -> None:
         """Clear the render window."""
         # Not using `render_window` property here to enforce clean up
---FILE---
@@ -1539,19 +1539,6 @@ def mesh():
     return examples.load_globe()
 
 
-def test_active_t_coords_deprecated(mesh):
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        t_coords = mesh.active_t_coords
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated property'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        mesh.active_t_coords = t_coords
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated property'
-        raise RuntimeError(msg)
-
-
 def test_active_array_info_deprecated():
     match = 'ActiveArrayInfo is deprecated. Use ActiveArrayInfoTuple instead.'
     with pytest.warns(PyVistaDeprecationWarning, match=match):
---FILE---
@@ -17,7 +17,6 @@
 import pytest
 
 import pyvista as pv
-from pyvista.core.errors import PyVistaDeprecationWarning
 from pyvista.core.utilities.arrays import FieldAssociation
 from pyvista.core.utilities.arrays import convert_array
 
@@ -693,34 +692,6 @@ def test_complex(plane, dtype_str):
     assert np.issubdtype(plane.point_data[name].dtype, real_type)
 
 
-def test_active_t_coords_deprecated():
-    mesh = pv.Cube()
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        t_coords = mesh.point_data.active_t_coords
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated property'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        mesh.point_data.active_t_coords = t_coords
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated property'
-        raise RuntimeError(msg)
-
-
-def test_active_t_coords_name_deprecated():
-    mesh = pv.Cube()
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        name = mesh.point_data.active_t_coords_name
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated property'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning, match='texture_coordinates'):
-        mesh.point_data.active_t_coords_name = name
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated property'
-        raise RuntimeError(msg)
-
-
 @pytest.mark.parametrize('copy', [True, False])
 def test_update(uniform, copy):
     new_mesh = pv.ImageData(dimensions=uniform.dimensions)
---FILE---
@@ -5,7 +5,6 @@
 import vtk
 
 import pyvista as pv
-from pyvista.core.errors import PyVistaDeprecationWarning
 
 
 def test_spline():
@@ -140,46 +139,6 @@ def test_parametric_pseudosphere():
 def test_parametric_random_hills():
     geom = pv.ParametricRandomHills()
     assert geom.n_points
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(numberofhills=30)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(hillxvariance=30)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(hillyvariance=2.5)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(hillamplitude=2.5)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(randomseed=1)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(xvariancescalefactor=13)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(yvariancescalefactor=13)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
-    with pytest.warns(PyVistaDeprecationWarning):
-        geom = pv.ParametricRandomHills(amplitudescalefactor=13)
-    if pv._version.version_info[:2] > (0, 46):
-        msg = 'Remove this deprecated parameter'
-        raise RuntimeError(msg)
     geom = pv.ParametricRandomHills(
         number_of_hills=30,
         hill_x_variance=30,
---FILE---
@@ -10,7 +10,6 @@
 
 import os
 from pathlib import Path
-import re
 import warnings
 
 import numpy as np
@@ -1108,22 +1107,6 @@ def test_download_head2():
     assert isinstance(biplane, pv.ImageData)
 
 
-def test_download_frog_tissue():
-    match = re.escape(
-        'This example is deprecated and will be removed in v0.47.0. '
-        'Use `load_frog_tissues` instead.'
-    )
-    with pytest.warns(pv.PyVistaDeprecationWarning, match=match):
-        filename = examples.download_frog_tissue(load=False)
-    assert (p := Path(filename)).is_file()
-    assert p.suffix == '.mhd'
-
-    with pytest.warns(pv.PyVistaDeprecationWarning, match=match):
-        frog = examples.download_frog_tissue()
-
-    assert isinstance(frog, pv.ImageData)
-
-
 def test_download_great_white_shark():
     filename = examples.download_great_white_shark(load=False)
     assert (p := Path(filename)).is_file()
---FILE---
@@ -18,7 +18,6 @@
 
 import pyvista as pv
 from pyvista.core.errors import MissingDataError
-from pyvista.core.errors import PyVistaDeprecationWarning
 from pyvista.plotting import _plotting
 from pyvista.plotting.errors import RenderWindowUnavailable
 
@@ -817,23 +816,6 @@ def test_plotter_reset_key_events():
     pl.reset_key_events()
 
 
-def test_plotter_update_coordinates(sphere):
-    pl = pv.Plotter()
-    pl.add_mesh(sphere)
-
-    def _test_update_coordinates():
-        pl.update_coordinates(sphere.points * 2.0)
-        if pv._version.version_info[:2] > (0, 46):
-            msg = 'Convert error this method'
-            raise RuntimeError(msg)
-        if pv._version.version_info[:2] > (0, 47):
-            msg = 'Remove this method'
-            raise RuntimeError(msg)
-
-    with pytest.warns(PyVistaDeprecationWarning):
-        _test_update_coordinates()
-
-
 @pytest.mark.usefixtures('global_variables_reset')
 def test_only_screenshots_flag(sphere, tmpdir):
     pv.FIGURE_PATH = str(tmpdir)
---FILE---
@@ -22,19 +22,20 @@ updates:
     labels:
       - "maintenance"
       - "dependencies"
+
   - package-ecosystem: "github-actions"
     directory: "/"
     schedule:
       interval: "weekly"
     open-pull-requests-limit: 2
     groups:
-      artifacts:
+      gha:
         patterns:
-          - "actions/upload-artifact"
-          - "actions/download-artifact"
+          - "*"
     labels:
       - "maintenance"
       - "dependencies"
+
   - package-ecosystem: "devcontainers"
     directory: "/"
     schedule:
---FILE---
@@ -1,40 +0,0 @@
-name: Tests
-
-on:
-  push:
-    branches: [main]
-  pull_request:
-    branches: [main]
-
-env:
-  ALLOW_PLOTTING: true
-  PYTEST_ADDOPTS: "--color=yes"
-
-permissions:
-  contents: read
-
-jobs:
-  test:
-    runs-on: ubuntu-latest
-    strategy:
-      matrix:
-        python-version: [3.9, "3.10", "3.11", "3.12", "3.13"]
-
-    steps:
-      - uses: actions/checkout@v4
-        with:
-          persist-credentials: false
-
-      - name: Set up Python ${{ matrix.python-version }}
-        uses: actions/setup-python@v5
-        with:
-          python-version: ${{ matrix.python-version }}
-
-      - name: Install dependencies
-        run: |
-          python -m pip install --upgrade pip
-          pip install . --group test
-
-      - name: Run tests
-        run: |
-          pytest -v --ignore=tests/plotting
---FILE---
@@ -118,7 +118,7 @@ def __init__(
         super().__init__()
         if vtk_cell is not None:
             if not isinstance(vtk_cell, _vtk.vtkCell):
-                msg = f'`vtk_cell` must be a vtkCell, not {type(vtk_cell)}'  # type: ignore[unreachable]
+                msg = f'`vtk_cell` must be a vtkCell, not {type(vtk_cell)}'
                 raise TypeError(msg)
             # cell type must be set first before deep or shallow copy
             if cell_type is None:
@@ -420,7 +420,7 @@ def get_edge(self: Self, index: int) -> Cell:
 
         # must deep copy here as multiple sequental calls to GetEdge overwrite
         # the underlying pointer
-        return Cell(self.GetEdge(index), deep=True)  # type: ignore[abstract]
+        return Cell(self.GetEdge(index), deep=True)
 
     @property
     def edges(self: Self) -> list[Cell]:
@@ -497,7 +497,7 @@ def get_face(self: Self, index: int) -> Cell:
         # must deep copy here as multiple sequental calls to GetFace overwrite
         # the underlying pointer
         cell = self.GetFace(index)
-        return Cell(cell, deep=True, cell_type=cast('CellType', cell.GetCellType()))  # type: ignore[abstract]
+        return Cell(cell, deep=True, cell_type=cast('CellType', cell.GetCellType()))
 
     @property
     def bounds(self: Self) -> BoundsTuple:
@@ -545,7 +545,7 @@ def center(self: Self) -> tuple[float, float, float]:
         para_center = [0.0, 0.0, 0.0]
         sub_id = self.GetParametricCenter(para_center)
         # EvaluateLocation requires mutable sub_id
-        sub_id = _vtk.mutable(sub_id)  # type: ignore[assignment]
+        sub_id = _vtk.mutable(sub_id)
         # center and weights are returned from EvaluateLocation
         center = [0.0, 0.0, 0.0]
         weights = [0.0] * self.n_points
@@ -556,16 +556,16 @@ def _get_attrs(self: Self) -> list[tuple[str, Any, str]]:
         """Return the representation methods (internal helper)."""
         attrs = []
         attrs.append(('Type', repr(self.type), '{}' * len(repr(self.type))))
-        attrs.append(('Linear', self.is_linear, '{}'))  # type: ignore[arg-type]
-        attrs.append(('Dimension', self.dimension, '{}'))  # type: ignore[arg-type]
-        attrs.append(('N Points', self.n_points, '{}'))  # type: ignore[arg-type]
-        attrs.append(('N Faces', self.n_faces, '{}'))  # type: ignore[arg-type]
-        attrs.append(('N Edges', self.n_edges, '{}'))  # type: ignore[arg-type]
+        attrs.append(('Linear', self.is_linear, '{}'))
+        attrs.append(('Dimension', self.dimension, '{}'))
+        attrs.append(('N Points', self.n_points, '{}'))
+        attrs.append(('N Faces', self.n_faces, '{}'))
+        attrs.append(('N Edges', self.n_edges, '{}'))
         bds = self.bounds
         fmt = f'{pyvista.FLOAT_FORMAT}, {pyvista.FLOAT_FORMAT}'
-        attrs.append(('X Bounds', (bds[0], bds[1]), fmt))  # type: ignore[arg-type]
-        attrs.append(('Y Bounds', (bds[2], bds[3]), fmt))  # type: ignore[arg-type]
-        attrs.append(('Z Bounds', (bds[4], bds[5]), fmt))  # type: ignore[arg-type]
+        attrs.append(('X Bounds', (bds[0], bds[1]), fmt))
+        attrs.append(('Y Bounds', (bds[2], bds[3]), fmt))
+        attrs.append(('Z Bounds', (bds[4], bds[5]), fmt))
 
         return attrs
 
@@ -667,7 +667,7 @@ def __init__(
         self.__offsets: _vtk.vtkIdTypeArray | None = None
         self.__connectivity: _vtk.vtkIdTypeArray | None = None
         if cells is not None:
-            self.cells = cells  # type: ignore[assignment]
+            self.cells = cells
 
         # deprecated 0.44.0, convert to error in 0.47.0, remove 0.48.0
         for k, v in (('n_cells', n_cells), ('deep', deep)):
@@ -857,7 +857,7 @@ def from_irregular_cells(cls: type[CellArray], cells: MatrixLike[int]) -> pyvist
         offsets = np.cumsum([len(c) for c in cells])
         offsets = np.concatenate([[0], offsets], dtype=pyvista.ID_TYPE)
         connectivity = np.concatenate(cells, dtype=pyvista.ID_TYPE)
-        return cls.from_arrays(offsets, connectivity)  # type: ignore[arg-type]
+        return cls.from_arrays(offsets, connectivity)
 
 
 # The following methods would be much nicer bound to CellArray,
---FILE---
@@ -170,7 +170,7 @@ def __eq__(self: ActiveArrayInfo, other: object) -> bool:
             return self.name == other.name and same_association
         return False
 
-    __hash__ = None  # type: ignore[assignment]  # https://github.com/pyvista/pyvista/pull/7671
+    __hash__ = None  # https://github.com/pyvista/pyvista/pull/7671
 
 
 @promote_type(_vtk.vtkDataSet)
@@ -449,7 +449,7 @@ def active_vectors_name(self: Self, name: str | None) -> None:
         """
         self.set_active_vectors(name)
 
-    @property  # type: ignore[override]
+    @property
     def active_scalars_name(self: Self) -> str | None:
         """Return the name of the active scalars.
 
@@ -850,7 +850,7 @@ def rename_array(
         # Update the array's name before reassigning. This prevents taking a copy of the array in
         # `DataSetAttributes._prepare_array` which can lead to the array being garbage collected.
         # See issue #5244.
-        arr.VTKObject.SetName(new_name)  # type: ignore[union-attr]
+        arr.VTKObject.SetName(new_name)
         data[new_name] = arr
 
         if was_active and field != FieldAssociation.NONE:
@@ -911,7 +911,7 @@ def active_normals(self: Self) -> pyvista_ndarray | None:
             return self.point_data.active_normals
         return self.cell_data.active_normals
 
-    def get_data_range(  # type: ignore[override]
+    def get_data_range(
         self: Self,
         arr_var: str | NumpyArray[float] | None = None,
         preference: PointLiteral | CellLiteral | FieldLiteral = 'cell',
@@ -944,7 +944,7 @@ def get_data_range(  # type: ignore[override]
             name = arr_var
             arr = get_array(self, name, preference=preference, err=True)
         else:
-            arr = arr_var  # type: ignore[assignment]
+            arr = arr_var
 
         # If array has no tuples return a NaN range
         if arr is None:
@@ -1466,7 +1466,7 @@ def __getitem__(
             name = index
             preference = 'cell'
         else:
-            msg = (  # type: ignore[unreachable]
+            msg = (
                 f'Index ({index}) not understood.'
                 ' Index must be a string name or a tuple of string name and string preference.'
             )
@@ -1491,7 +1491,7 @@ def __setitem__(
         #   there would be the same number of cells as points but we'd want
         #   the data to be on the nodes.
         if scalars is None:
-            msg = 'Empty array unable to be added.'  # type: ignore[unreachable]
+            msg = 'Empty array unable to be added.'
             raise TypeError(msg)
         else:
             scalars = np.asanyarray(scalars)
@@ -1609,10 +1609,10 @@ def format_array(
                 if isinstance(arr, str):
                     # Convert string scalar into a numpy array. Otherwise, get_data_range
                     # will treat the string as an array name, not an array value.
-                    arr = pyvista.pyvista_ndarray(arr)  # type: ignore[arg-type]
+                    arr = pyvista.pyvista_ndarray(arr)
                 dl, dh = self.get_data_range(arr)
-                dl = pyvista.FLOAT_FORMAT.format(dl)  # type: ignore[assignment]
-                dh = pyvista.FLOAT_FORMAT.format(dh)  # type: ignore[assignment]
+                dl = pyvista.FLOAT_FORMAT.format(dl)
+                dh = pyvista.FLOAT_FORMAT.format(dh)
                 if name == self.active_scalars_info.name:
                     name = f'<b>{name}</b>'
                 ncomp = arr.shape[1] if arr.ndim > 1 else 1
@@ -1670,7 +1670,7 @@ def copy_from(self: Self, mesh: _vtk.vtkDataSet, deep: bool = True) -> None:  #
                 f'compatible with the one being overwritten {type(self)}'
             )
             raise TypeError(msg)
-        if deep:  # type: ignore[unreachable]
+        if deep:
             self.deep_copy(mesh)
         else:
             self.shallow_copy(mesh)
@@ -1862,7 +1862,7 @@ def find_closest_point(
             msg = 'Given point must be a length three sequence.'
             raise TypeError(msg)
         if not isinstance(n, int):
-            msg = '`n` must be a positive integer.'  # type: ignore[unreachable]
+            msg = '`n` must be a positive integer.'
             raise TypeError(msg)
         if n < 1:
             msg = '`n` must be a positive integer.'
@@ -1873,9 +1873,9 @@ def find_closest_point(
         locator.BuildLocator()
         if n > 1:
             id_list = _vtk.vtkIdList()
-            locator.FindClosestNPoints(n, point, id_list)  # type: ignore[arg-type]
+            locator.FindClosestNPoints(n, point, id_list)
             return vtk_id_list_to_array(id_list)
-        return locator.FindClosestPoint(point)  # type: ignore[arg-type]
+        return locator.FindClosestPoint(point)
 
     @_deprecate_positional_args(allowed=['point'])
     def find_closest_cell(
@@ -1999,7 +1999,7 @@ def find_closest_cell(
             sub_id = _vtk.mutable(0)
             dist2 = _vtk.mutable(0.0)
 
-            locator.FindClosestPoint(node, closest_point, cell, cell_id, sub_id, dist2)  # type: ignore[call-overload]
+            locator.FindClosestPoint(node, closest_point, cell, cell_id, sub_id, dist2)
             closest_cells.append(int(cell_id))
             closest_points.append(closest_point)
 
@@ -2456,7 +2456,7 @@ def cell_neighbors(self: Self, ind: int, connections: str = 'points') -> list[in
 
         """
         if isinstance(self, _vtk.vtkExplicitStructuredGrid):
-            msg = 'For an ExplicitStructuredGrid, use the `neighbors` method'  # type: ignore[unreachable]
+            msg = 'For an ExplicitStructuredGrid, use the `neighbors` method'
             raise TypeError(msg)
 
         # Build links as recommended:
@@ -2868,7 +2868,7 @@ def point_is_inside_cell(
 
         """
         if not isinstance(ind, (int, np.integer)):
-            msg = f'ind must be an int, got {type(ind)}'  # type: ignore[unreachable]
+            msg = f'ind must be an int, got {type(ind)}'
             raise TypeError(msg)
 
         if not 0 <= ind < self.n_cells:
@@ -2938,7 +2938,7 @@ def active_texture_coordinates(
             Active texture coordinates on the points.
 
         """
-        self.point_data.active_texture_coordinates = texture_coordinates  # type: ignore[assignment]
+        self.point_data.active_texture_coordinates = texture_coordinates
 
     @property
     def is_empty(self) -> bool:  # numpydoc ignore=RT01
---FILE---
@@ -50,23 +50,23 @@ class DataObjectFilters:
     points: pyvista_ndarray
 
     @overload
-    def transform(  # type: ignore[misc]
+    def transform(
         self: RectilinearGrid,
         trans: TransformLike,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool | None = ...,  # noqa: FBT001
         progress_bar: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def transform(  # type: ignore[misc]
+    def transform(
         self: _DataSetOrMultiBlockType,
         trans: TransformLike,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool | None = ...,  # noqa: FBT001
         progress_bar: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['trans'])
-    def transform(  # type: ignore[misc]  # noqa: PLR0917
+    def transform(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         trans: TransformLike,
         transform_all_input_vectors: bool = False,  # noqa: FBT001, FBT002
@@ -208,7 +208,7 @@ def transform(  # type: ignore[misc]  # noqa: PLR0917
         # (creating a new copy would be harmful much more often)
         converted_ints = False
         if not np.issubdtype(self.points.dtype, np.floating):
-            self.points = self.points.astype(np.float32)  # type: ignore[misc]
+            self.points = self.points.astype(np.float32)
             converted_ints = True
         if transform_all_input_vectors:
             # all vector-shaped data will be transformed
@@ -284,7 +284,7 @@ def _restore_active_scalars(input_: _DataSetType, output_: _DataSetType):
             # but VTK 9+ supports oriented images.
             # To keep an ImageData -> ImageData mapping, we copy the transformed data
             # from the filter output but manually transform the structure
-            output.copy_structure(self)  # type: ignore[arg-type]
+            output.copy_structure(self)
             current_matrix = output.index_to_physical_matrix
             new_matrix = pyvista.Transform(current_matrix).compose(t).matrix
             output.index_to_physical_matrix = new_matrix
@@ -307,7 +307,7 @@ def _restore_active_scalars(input_: _DataSetType, output_: _DataSetType):
         return output
 
     @overload
-    def reflect(  # type: ignore[misc]
+    def reflect(
         self: RectilinearGrid,
         normal: VectorLike[float],
         point: VectorLike[float] | None = ...,
@@ -316,7 +316,7 @@ def reflect(  # type: ignore[misc]
         progress_bar: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def reflect(  # type: ignore[misc]
+    def reflect(
         self: _DataSetOrMultiBlockType,
         normal: VectorLike[float],
         point: VectorLike[float] | None = ...,
@@ -325,7 +325,7 @@ def reflect(  # type: ignore[misc]
         progress_bar: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['normal'])
-    def reflect(  # type: ignore[misc]  # noqa: PLR0917
+    def reflect(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         normal: VectorLike[float],
         point: VectorLike[float] | None = None,
@@ -385,23 +385,23 @@ def reflect(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @overload
-    def rotate_x(  # type: ignore[misc]
+    def rotate_x(
         self: RectilinearGrid,
         angle: float,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def rotate_x(  # type: ignore[misc]
+    def rotate_x(
         self: _DataSetOrMultiBlockType,
         angle: float,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['angle'])
-    def rotate_x(  # type: ignore[misc]  # noqa: PLR0917
+    def rotate_x(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         angle: float,
         point: VectorLike[float] | None = None,
@@ -467,23 +467,23 @@ def rotate_x(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @overload
-    def rotate_y(  # type: ignore[misc]
+    def rotate_y(
         self: RectilinearGrid,
         angle: float,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def rotate_y(  # type: ignore[misc]
+    def rotate_y(
         self: _DataSetOrMultiBlockType,
         angle: float,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['angle'])
-    def rotate_y(  # type: ignore[misc]  # noqa: PLR0917
+    def rotate_y(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         angle: float,
         point: VectorLike[float] | None = None,
@@ -548,23 +548,23 @@ def rotate_y(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @overload
-    def rotate_z(  # type: ignore[misc]
+    def rotate_z(
         self: RectilinearGrid,
         angle: float,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def rotate_z(  # type: ignore[misc]
+    def rotate_z(
         self: _DataSetOrMultiBlockType,
         angle: float,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['angle'])
-    def rotate_z(  # type: ignore[misc]  # noqa: PLR0917
+    def rotate_z(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         angle: float,
         point: VectorLike[float] | None = None,
@@ -630,7 +630,7 @@ def rotate_z(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @overload
-    def rotate_vector(  # type: ignore[misc]
+    def rotate_vector(
         self: RectilinearGrid,
         vector: VectorLike[float],
         angle: float,
@@ -639,7 +639,7 @@ def rotate_vector(  # type: ignore[misc]
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def rotate_vector(  # type: ignore[misc]
+    def rotate_vector(
         self: _DataSetOrMultiBlockType,
         vector: VectorLike[float],
         angle: float,
@@ -648,7 +648,7 @@ def rotate_vector(  # type: ignore[misc]
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['vector', 'angle'])
-    def rotate_vector(  # type: ignore[misc]  # noqa: PLR0917
+    def rotate_vector(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         vector: VectorLike[float],
         angle: float,
@@ -718,23 +718,23 @@ def rotate_vector(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @overload
-    def rotate(  # type: ignore[misc]
+    def rotate(
         self: RectilinearGrid,
         rotation: RotationLike,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def rotate(  # type: ignore[misc]
+    def rotate(
         self: _DataSetOrMultiBlockType,
         rotation: RotationLike,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['rotation'])
-    def rotate(  # type: ignore[misc]  # noqa: PLR0917
+    def rotate(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         rotation: RotationLike,
         point: VectorLike[float] | None = None,
@@ -810,20 +810,20 @@ def rotate(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @overload
-    def translate(  # type: ignore[misc]
+    def translate(
         self: RectilinearGrid,
         xyz: VectorLike[float],
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def translate(  # type: ignore[misc]
+    def translate(
         self: _DataSetOrMultiBlockType,
         xyz: VectorLike[float],
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
-    def translate(  # type: ignore[misc]
+    def translate(
         self: DataSet | MultiBlock,
         xyz: VectorLike[float],
         transform_all_input_vectors: bool = False,  # noqa: FBT001, FBT002
@@ -881,23 +881,23 @@ def translate(  # type: ignore[misc]
         )
 
     @overload
-    def scale(  # type: ignore[misc]
+    def scale(
         self: RectilinearGrid,
         xyz: float | VectorLike[float],
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
         point: VectorLike[float] | None = ...,
     ) -> StructuredGrid: ...
     @overload
-    def scale(  # type: ignore[misc]
+    def scale(
         self: _DataSetOrMultiBlockType,
         xyz: float | VectorLike[float],
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
         point: VectorLike[float] | None = ...,
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['xyz'])
-    def scale(  # type: ignore[misc]  # noqa: PLR0917
+    def scale(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         xyz: float | VectorLike[float],
         transform_all_input_vectors: bool = False,  # noqa: FBT001, FBT002
@@ -969,21 +969,21 @@ def scale(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @overload
-    def flip_x(  # type: ignore[misc]
+    def flip_x(
         self: RectilinearGrid,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def flip_x(  # type: ignore[misc]
+    def flip_x(
         self: _DataSetOrMultiBlockType,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args
-    def flip_x(  # type: ignore[misc]
+    def flip_x(
         self: DataSet | MultiBlock,
         point: VectorLike[float] | None = None,
         transform_all_input_vectors: bool = False,  # noqa: FBT001, FBT002
@@ -1047,21 +1047,21 @@ def flip_x(  # type: ignore[misc]
         )
 
     @overload
-    def flip_y(  # type: ignore[misc]
+    def flip_y(
         self: RectilinearGrid,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def flip_y(  # type: ignore[misc]
+    def flip_y(
         self: _DataSetOrMultiBlockType,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args
-    def flip_y(  # type: ignore[misc]
+    def flip_y(
         self: DataSet | MultiBlock,
         point: VectorLike[float] | None = None,
         transform_all_input_vectors: bool = False,  # noqa: FBT001, FBT002
@@ -1125,21 +1125,21 @@ def flip_y(  # type: ignore[misc]
         )
 
     @overload
-    def flip_z(  # type: ignore[misc]
+    def flip_z(
         self: RectilinearGrid,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def flip_z(  # type: ignore[misc]
+    def flip_z(
         self: _DataSetOrMultiBlockType,
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args
-    def flip_z(  # type: ignore[misc]
+    def flip_z(
         self: DataSet | MultiBlock,
         point: VectorLike[float] | None = None,
         transform_all_input_vectors: bool = False,  # noqa: FBT001, FBT002
@@ -1203,23 +1203,23 @@ def flip_z(  # type: ignore[misc]
         )
 
     @overload
-    def flip_normal(  # type: ignore[misc]
+    def flip_normal(
         self: RectilinearGrid,
         normal: VectorLike[float],
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> StructuredGrid: ...
     @overload
-    def flip_normal(  # type: ignore[misc]
+    def flip_normal(
         self: _DataSetOrMultiBlockType,
         normal: VectorLike[float],
         point: VectorLike[float] | None = ...,
         transform_all_input_vectors: bool = ...,  # noqa: FBT001
         inplace: bool = ...,  # noqa: FBT001
     ) -> _DataSetOrMultiBlockType: ...
     @_deprecate_positional_args(allowed=['normal'])
-    def flip_normal(  # type: ignore[misc]  # noqa: PLR0917
+    def flip_normal(  # noqa: PLR0917
         self: DataSet | MultiBlock,
         normal: VectorLike[float],
         point: VectorLike[float] | None = None,
@@ -1286,7 +1286,7 @@ def flip_normal(  # type: ignore[misc]  # noqa: PLR0917
             inplace=inplace,
         )
 
-    def _clip_with_function(  # type: ignore[misc]
+    def _clip_with_function(
         self: _DataSetOrMultiBlockType,
         function: _vtk.vtkImplicitFunction,
         *,
@@ -1377,7 +1377,7 @@ def extract_cells_from_multiblock(  # noqa: PLR0917
             # Add Cell IDs to all blocks and keep track of scalars to restore later
             active_scalars_info = []
             if isinstance(self, pyvista.MultiBlock):
-                blocks = self.recursive_iterator('blocks', **ITER_KWARGS)  # type: ignore[call-overload]
+                blocks = self.recursive_iterator('blocks', **ITER_KWARGS)
             else:
                 blocks = [self]
             for block in blocks:
@@ -1422,7 +1422,7 @@ def _maybe_cast_to_point_set(in_):
         return _maybe_cast_to_point_set(clipped)
 
     @_deprecate_positional_args(allowed=['normal'])
-    def clip(  # type: ignore[misc]  # noqa: PLR0917
+    def clip(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         normal: VectorLike[float] | NormalsLiteral = 'x',
         origin: VectorLike[float] | None = None,
@@ -1522,7 +1522,7 @@ def clip(  # type: ignore[misc]  # noqa: PLR0917
         return result
 
     @_deprecate_positional_args(allowed=['bounds'])
-    def clip_box(  # type: ignore[misc]  # noqa: PLR0917
+    def clip_box(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         bounds: float | VectorLike[float] | pyvista.PolyData | None = None,
         invert: bool = True,  # noqa: FBT001, FBT002
@@ -1646,7 +1646,7 @@ def _get_quarter(dmin, dmax):
         return clipped
 
     @_deprecate_positional_args(allowed=['implicit_function'])
-    def slice_implicit(  # type: ignore[misc]  # noqa: PLR0917
+    def slice_implicit(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         implicit_function: _vtk.vtkImplicitFunction,
         generate_triangles: bool = False,  # noqa: FBT001, FBT002
@@ -1708,7 +1708,7 @@ def slice_implicit(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args(allowed=['normal'])
-    def slice(  # type: ignore[misc]  # noqa: PLR0917
+    def slice(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         normal: VectorLike[float] | NormalsLiteral = 'x',
         origin: VectorLike[float] | None = None,
@@ -1776,7 +1776,7 @@ def slice(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @_deprecate_positional_args
-    def slice_orthogonal(  # type: ignore[misc]  # noqa: PLR0917
+    def slice_orthogonal(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         x: float | None = None,
         y: float | None = None,
@@ -1880,7 +1880,7 @@ def slice_orthogonal(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args(allowed=['n', 'axis'])
-    def slice_along_axis(  # type: ignore[misc]  # noqa: PLR0917
+    def slice_along_axis(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         n: int = 5,
         axis: Literal['x', 'y', 'z', 0, 1, 2] = 'x',
@@ -2016,7 +2016,7 @@ def slice_along_axis(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args(allowed=['line'])
-    def slice_along_line(  # type: ignore[misc]  # noqa: PLR0917
+    def slice_along_line(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         line: pyvista.PolyData,
         generate_triangles: bool = False,  # noqa: FBT001, FBT002
@@ -2103,7 +2103,7 @@ def slice_along_line(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args
-    def extract_all_edges(  # type: ignore[misc]
+    def extract_all_edges(
         self: _DataSetOrMultiBlockType,
         use_all_points: bool = False,  # noqa: FBT001, FBT002
         clear_data: bool = False,  # noqa: FBT001, FBT002
@@ -2172,7 +2172,7 @@ def extract_all_edges(  # type: ignore[misc]
         return output
 
     @_deprecate_positional_args
-    def elevation(  # type: ignore[misc]  # noqa: PLR0917
+    def elevation(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         low_point: VectorLike[float] | None = None,
         high_point: VectorLike[float] | None = None,
@@ -2285,7 +2285,7 @@ def elevation(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args
-    def compute_cell_sizes(  # type: ignore[misc]  # noqa: PLR0917
+    def compute_cell_sizes(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         length: bool = True,  # noqa: FBT001, FBT002
         area: bool = True,  # noqa: FBT001, FBT002
@@ -2345,7 +2345,7 @@ def compute_cell_sizes(  # type: ignore[misc]  # noqa: PLR0917
         return _get_output(alg)
 
     @_deprecate_positional_args
-    def cell_centers(  # type: ignore[misc]
+    def cell_centers(
         self: _DataSetOrMultiBlockType,
         vertex: bool = True,  # noqa: FBT001, FBT002
         pass_cell_data: bool = True,  # noqa: FBT001, FBT002
@@ -2402,7 +2402,7 @@ def cell_centers(  # type: ignore[misc]
         return _get_output(alg)
 
     @_deprecate_positional_args
-    def cell_data_to_point_data(  # type: ignore[misc]
+    def cell_data_to_point_data(
         self: _DataSetOrMultiBlockType,
         pass_cell_data: bool = False,  # noqa: FBT001, FBT002
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -2470,7 +2470,7 @@ def cell_data_to_point_data(  # type: ignore[misc]
         return _get_output(alg, active_scalars=active_scalars)
 
     @_deprecate_positional_args
-    def ctp(  # type: ignore[misc]
+    def ctp(
         self: _DataSetOrMultiBlockType,
         pass_cell_data: bool = False,  # noqa: FBT001, FBT002
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -2509,7 +2509,7 @@ def ctp(  # type: ignore[misc]
         )
 
     @_deprecate_positional_args
-    def point_data_to_cell_data(  # type: ignore[misc]
+    def point_data_to_cell_data(
         self: _DataSetOrMultiBlockType,
         pass_point_data: bool = False,  # noqa: FBT001, FBT002
         categorical: bool = False,  # noqa: FBT001, FBT002
@@ -2591,7 +2591,7 @@ def point_data_to_cell_data(  # type: ignore[misc]
         return _get_output(alg, active_scalars=active_scalars)
 
     @_deprecate_positional_args
-    def ptc(  # type: ignore[misc]
+    def ptc(
         self: _DataSetOrMultiBlockType,
         pass_point_data: bool = False,  # noqa: FBT001, FBT002
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -2630,7 +2630,7 @@ def ptc(  # type: ignore[misc]
         )
 
     @_deprecate_positional_args
-    def triangulate(  # type: ignore[misc]
+    def triangulate(
         self: _DataSetOrMultiBlockType,
         inplace: bool = False,  # noqa: FBT001, FBT002
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -2678,7 +2678,7 @@ def triangulate(  # type: ignore[misc]
         return mesh
 
     @_deprecate_positional_args(allowed=['target'])
-    def sample(  # type: ignore[misc]  # noqa: PLR0917
+    def sample(  # noqa: PLR0917
         self: _DataSetOrMultiBlockType,
         target: DataSet | _vtk.vtkDataSet,
         tolerance: float | None = None,
@@ -2838,7 +2838,7 @@ def sample(  # type: ignore[misc]  # noqa: PLR0917
         )
         return _get_output(alg)
 
-    def cell_quality(  # type: ignore[misc]
+    def cell_quality(
         self: _DataSetOrMultiBlockType,
         quality_measure: Literal['all', 'all_valid']
         | _CellQualityLiteral
@@ -2967,12 +2967,12 @@ def cell_quality(  # type: ignore[misc]
             progress_bar=progress_bar,
         )
         return (
-            self.generic_filter(cell_quality)  # type: ignore[return-value]
+            self.generic_filter(cell_quality)
             if isinstance(self, pyvista.MultiBlock)
             else cell_quality(self)
         )
 
-    def _dataset_cell_quality(  # type: ignore[misc]
+    def _dataset_cell_quality(
         self: _DataSetType,
         *,
         measures_requested,
---FILE---
@@ -58,7 +58,7 @@ class DataSetFilters(DataObjectFilters):
     """A set of common filters that can be applied to any :vtk:`vtkDataSet`."""
 
     @_deprecate_positional_args(allowed=['target'])
-    def align(  # type: ignore[misc]  # noqa: PLR0917
+    def align(  # noqa: PLR0917
         self: _DataSetType,
         target: DataSet | _vtk.vtkDataSet,
         max_landmarks: int = 100,
@@ -165,7 +165,7 @@ def align(  # type: ignore[misc]  # noqa: PLR0917
             return self.transform(matrix, inplace=False), matrix
         return self.transform(matrix, inplace=False)
 
-    def align_xyz(  # type: ignore[misc]
+    def align_xyz(
         self: _DataSetType,
         *,
         centered: bool = True,
@@ -402,7 +402,7 @@ def _validate_vector(
         return aligned
 
     @_deprecate_positional_args(allowed=['surface'])
-    def compute_implicit_distance(  # type: ignore[misc]
+    def compute_implicit_distance(
         self: _DataSetType,
         surface: DataSet | _vtk.vtkDataSet,
         inplace: bool = False,  # noqa: FBT001, FBT002
@@ -493,7 +493,7 @@ def compute_implicit_distance(  # type: ignore[misc]
         return result
 
     @_deprecate_positional_args
-    def clip_scalar(  # type: ignore[misc]  # noqa: PLR0917
+    def clip_scalar(  # noqa: PLR0917
         self: _DataSetType,
         scalars: str | None = None,
         invert: bool = True,  # noqa: FBT001, FBT002
@@ -563,7 +563,7 @@ def clip_scalar(  # type: ignore[misc]  # noqa: PLR0917
 
         """
         if isinstance(self, _vtk.vtkPolyData):
-            alg: _vtk.vtkClipPolyData | _vtk.vtkTableBasedClipDataSet = _vtk.vtkClipPolyData()  # type: ignore[unreachable]
+            alg: _vtk.vtkClipPolyData | _vtk.vtkTableBasedClipDataSet = _vtk.vtkClipPolyData()
         else:
             alg = _vtk.vtkTableBasedClipDataSet()
 
@@ -589,12 +589,12 @@ def clip_scalar(  # type: ignore[misc]  # noqa: PLR0917
             if isinstance(self, _vtk.vtkPolyData):
                 # For some reason vtkClipPolyData with SetGenerateClippedOutput on
                 # leaves unreferenced vertices
-                result0, result1 = (r.clean() for r in (result0, result1))  # type: ignore[unreachable]
+                result0, result1 = (r.clean() for r in (result0, result1))
             return result0, result1
         return result0
 
     @_deprecate_positional_args(allowed=['surface'])
-    def clip_surface(  # type: ignore[misc]  # noqa: PLR0917
+    def clip_surface(  # noqa: PLR0917
         self: _DataSetType,
         surface: DataSet | _vtk.vtkDataSet,
         invert: bool = True,  # noqa: FBT001, FBT002
@@ -677,7 +677,7 @@ def clip_surface(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @_deprecate_positional_args(allowed=['value'])
-    def threshold(  # type: ignore[misc]  # noqa: PLR0917
+    def threshold(  # noqa: PLR0917
         self: _DataSetType,
         value: float | VectorLike[float] | None = None,
         scalars: str | None = None,
@@ -869,7 +869,7 @@ def threshold(  # type: ignore[misc]  # noqa: PLR0917
             alg.SetComponentModeToUseSelected()
             dim = arr.shape[1]
             if not isinstance(component, (int, np.integer)):
-                msg = 'component must be int'  # type: ignore[unreachable]
+                msg = 'component must be int'
                 raise TypeError(msg)
             if component > (dim - 1) or component < 0:
                 msg = f'scalars has {dim} components: supplied component {component} not in range'
@@ -880,15 +880,15 @@ def threshold(  # type: ignore[misc]  # noqa: PLR0917
         elif component_mode == 'any':
             alg.SetComponentModeToUseAny()
         else:
-            msg = f"component_mode must be 'component', 'all', or 'any' got: {component_mode}"  # type: ignore[unreachable]
+            msg = f"component_mode must be 'component', 'all', or 'any' got: {component_mode}"
             raise ValueError(msg)
 
         # Run the threshold
         _update_alg(alg, progress_bar=progress_bar, message='Thresholding')
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['percent'])
-    def threshold_percent(  # type: ignore[misc]  # noqa: PLR0917
+    def threshold_percent(  # noqa: PLR0917
         self: _DataSetType,
         percent: float = 0.50,
         scalars: str | None = None,
@@ -1027,7 +1027,7 @@ def _get_val(percent, dmin, dmax):
         )
 
     @_deprecate_positional_args
-    def outline(  # type: ignore[misc]
+    def outline(
         self: _DataObjectType,
         generate_faces: bool = False,  # noqa: FBT001, FBT002
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -1072,7 +1072,7 @@ def outline(  # type: ignore[misc]
         return wrap(alg.GetOutputDataObject(0))
 
     @_deprecate_positional_args
-    def outline_corners(  # type: ignore[misc]
+    def outline_corners(
         self: _DataObjectType,
         factor: float = 0.2,
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -1110,7 +1110,7 @@ def outline_corners(  # type: ignore[misc]
         _update_alg(alg, progress_bar=progress_bar, message='Producing an Outline of the Corners')
         return wrap(alg.GetOutputDataObject(0))
 
-    def gaussian_splatting(  # type: ignore[misc]
+    def gaussian_splatting(
         self: _DataSetType,
         *,
         radius: float = 0.1,
@@ -1188,7 +1188,7 @@ def gaussian_splatting(  # type: ignore[misc]
         return _get_output(alg)
 
     @_deprecate_positional_args
-    def extract_geometry(  # type: ignore[misc]
+    def extract_geometry(
         self: _DataSetType,
         extent: VectorLike[float] | None = None,
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -1245,7 +1245,7 @@ def extract_geometry(  # type: ignore[misc]
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['isosurfaces', 'scalars'])
-    def contour(  # type: ignore[misc]  # noqa: PLR0917
+    def contour(  # noqa: PLR0917
         self: _DataSetType,
         isosurfaces: int | Sequence[float] = 10,
         scalars: str | NumpyArray[float] | None = None,
@@ -1363,11 +1363,11 @@ def contour(  # type: ignore[misc]  # noqa: PLR0917
         if method == 'contour':
             alg = _vtk.vtkContourFilter()
         elif method == 'marching_cubes':
-            alg = _vtk.vtkMarchingCubes()  # type: ignore[assignment]
+            alg = _vtk.vtkMarchingCubes()
         elif method == 'flying_edges':
-            alg = _vtk.vtkFlyingEdges3D()  # type: ignore[assignment]
+            alg = _vtk.vtkFlyingEdges3D()
         else:
-            msg = f"Method '{method}' is not supported"  # type: ignore[unreachable]
+            msg = f"Method '{method}' is not supported"
             raise ValueError(msg)
 
         if isinstance(scalars, str):
@@ -1432,7 +1432,7 @@ def contour(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args
-    def texture_map_to_plane(  # type: ignore[misc]  # noqa: PLR0917
+    def texture_map_to_plane(  # noqa: PLR0917
         self: _DataSetType,
         origin: VectorLike[float] | None = None,
         point_u: VectorLike[float] | None = None,
@@ -1519,7 +1519,7 @@ def texture_map_to_plane(  # type: ignore[misc]  # noqa: PLR0917
         return self
 
     @_deprecate_positional_args
-    def texture_map_to_sphere(  # type: ignore[misc]  # noqa: PLR0917
+    def texture_map_to_sphere(  # noqa: PLR0917
         self: _DataSetType,
         center: VectorLike[float] | None = None,
         prevent_seam: bool = True,  # noqa: FBT001, FBT002
@@ -1594,7 +1594,7 @@ def texture_map_to_sphere(  # type: ignore[misc]  # noqa: PLR0917
         return self
 
     @_deprecate_positional_args
-    def glyph(  # type: ignore[misc]  # noqa: PLR0917
+    def glyph(  # noqa: PLR0917
         self: _DataSetType,
         orient: bool | str = True,  # noqa: FBT001, FBT002
         scale: bool | str = True,  # noqa: FBT001, FBT002
@@ -1725,7 +1725,7 @@ def glyph(  # type: ignore[misc]  # noqa: PLR0917
             # use default "categorical" indices
             indices = np.arange(len(geoms))
         elif not isinstance(indices, (np.ndarray, Sequence)):
-            msg = (  # type: ignore[unreachable]
+            msg = (
                 'If "geom" is a sequence then "indices" must also be a '
                 'sequence of the same length.'
             )
@@ -1788,7 +1788,7 @@ def glyph(  # type: ignore[misc]  # noqa: PLR0917
                 prefer = 'cell'
             else:
                 prefer = 'point'
-            dataset.set_active_vectors(orient, preference=prefer)  # type: ignore[arg-type]
+            dataset.set_active_vectors(orient, preference=prefer)
             orient = True
 
         if orient:
@@ -1853,7 +1853,7 @@ def glyph(  # type: ignore[misc]  # noqa: PLR0917
         elif color_mode == 'vector':
             alg.SetColorModeToColorByVector()
         else:
-            msg = f"Invalid color mode '{color_mode}'"  # type: ignore[unreachable]
+            msg = f"Invalid color mode '{color_mode}'"
             raise ValueError(msg)
 
         if rng is not None:
@@ -1874,7 +1874,7 @@ def glyph(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args(allowed=['extraction_mode', 'variable_input'])
-    def connectivity(  # type: ignore[misc]  # noqa: PLR0917
+    def connectivity(  # noqa: PLR0917
         self: _DataSetType,
         extraction_mode: Literal[
             'all',
@@ -2124,7 +2124,7 @@ def _post_process_extract_values(before_extraction, extracted):
             elif isinstance(scalar_range, Sequence):
                 num_elements = len(scalar_range)
             else:
-                msg = 'Scalar range must be a numpy array or a sequence.'  # type: ignore[unreachable]
+                msg = 'Scalar range must be a numpy array or a sequence.'
                 raise TypeError(msg)
             if num_elements != 2:
                 msg = 'Scalar range must have two elements defining the min and max.'
@@ -2236,7 +2236,7 @@ def _post_process_extract_values(before_extraction, extracted):
             alg.SetClosestPoint(*closest_point)
 
         else:
-            msg = (  # type: ignore[unreachable]
+            msg = (
                 f"Invalid value for `extraction_mode` '{extraction_mode}'. "
                 f"Expected one of the following: 'all', 'largest', 'specified', "
                 f"'cell_seed', 'point_seed', or 'closest'"
@@ -2308,7 +2308,7 @@ def _post_process_extract_values(before_extraction, extracted):
         return output
 
     @_deprecate_positional_args
-    def extract_largest(  # type: ignore[misc]
+    def extract_largest(
         self: _DataSetType,
         inplace: bool = False,  # noqa: FBT001, FBT002
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -2357,7 +2357,7 @@ def extract_largest(  # type: ignore[misc]
         )
 
     @_deprecate_positional_args
-    def split_bodies(  # type: ignore[misc]
+    def split_bodies(
         self: _DataSetType,
         label: bool = False,  # noqa: FBT001, FBT002
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -2422,7 +2422,7 @@ def split_bodies(  # type: ignore[misc]
         return bodies
 
     @_deprecate_positional_args(allowed=['scalars'])
-    def warp_by_scalar(  # type: ignore[misc]  # noqa: PLR0917
+    def warp_by_scalar(  # noqa: PLR0917
         self: _DataSetType,
         scalars: str | None = None,
         factor: float = 1.0,
@@ -2507,14 +2507,14 @@ def warp_by_scalar(  # type: ignore[misc]  # noqa: PLR0917
         output = _get_output(alg)
         if inplace:
             if isinstance(self, (_vtk.vtkImageData, _vtk.vtkRectilinearGrid)):
-                msg = 'This filter cannot be applied inplace for this mesh type.'  # type: ignore[unreachable]
+                msg = 'This filter cannot be applied inplace for this mesh type.'
                 raise TypeError(msg)
             self.copy_from(output, deep=False)
             return self
         return output
 
     @_deprecate_positional_args(allowed=['vectors'])
-    def warp_by_vector(  # type: ignore[misc]  # noqa: PLR0917
+    def warp_by_vector(  # noqa: PLR0917
         self: _DataSetType,
         vectors: str | None = None,
         factor: float = 1.0,
@@ -2597,7 +2597,7 @@ def warp_by_vector(  # type: ignore[misc]  # noqa: PLR0917
             return warped_mesh
 
     @_deprecate_positional_args
-    def delaunay_3d(  # type: ignore[misc]  # noqa: PLR0917
+    def delaunay_3d(  # noqa: PLR0917
         self: _DataSetType,
         alpha: float = 0.0,
         tol: float = 0.001,
@@ -2658,7 +2658,7 @@ def delaunay_3d(  # type: ignore[misc]  # noqa: PLR0917
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['surface'])
-    def select_enclosed_points(  # type: ignore[misc]  # noqa: PLR0917
+    def select_enclosed_points(  # noqa: PLR0917
         self: _DataSetType,
         surface: PolyData,
         tolerance: float = 0.001,
@@ -2738,7 +2738,7 @@ def select_enclosed_points(  # type: ignore[misc]  # noqa: PLR0917
 
         """
         if not isinstance(surface, pyvista.PolyData):
-            msg = '`surface` must be `pyvista.PolyData`'  # type: ignore[unreachable]
+            msg = '`surface` must be `pyvista.PolyData`'
             raise TypeError(msg)
         if check_surface and surface.n_open_edges > 0:
             msg = (
@@ -2762,7 +2762,7 @@ def select_enclosed_points(  # type: ignore[misc]  # noqa: PLR0917
         return out
 
     @_deprecate_positional_args(allowed=['target'])
-    def interpolate(  # type: ignore[misc]  # noqa: PLR0917
+    def interpolate(  # noqa: PLR0917
         self: _DataSetType,
         target: DataSet | _vtk.vtkDataSet,
         sharpness: float = 2.0,
@@ -2906,15 +2906,15 @@ def interpolate(  # type: ignore[misc]  # noqa: PLR0917
         elif strategy == 'closest_point':
             interpolator.SetNullPointsStrategyToClosestPoint()
         else:
-            msg = f'strategy `{strategy}` not supported.'  # type: ignore[unreachable]
+            msg = f'strategy `{strategy}` not supported.'
             raise ValueError(msg)
         interpolator.SetPassPointArrays(pass_point_data)
         interpolator.SetPassCellArrays(pass_cell_data)
         _update_alg(interpolator, progress_bar=progress_bar, message='Interpolating')
         return _get_output(interpolator)
 
     @_deprecate_positional_args(allowed=['vectors'])
-    def streamlines(  # type: ignore[misc]  # noqa: PLR0917
+    def streamlines(  # noqa: PLR0917
         self: _DataSetType,
         vectors: str | None = None,
         source_center: VectorLike[float] | None = None,
@@ -3036,7 +3036,7 @@ def streamlines(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args(allowed=['source', 'vectors'])
-    def streamlines_from_source(  # type: ignore[misc]  # noqa: PLR0917
+    def streamlines_from_source(  # noqa: PLR0917
         self: _DataSetType,
         source: _vtk.vtkDataSet,
         vectors: str | None = None,
@@ -3254,7 +3254,7 @@ def streamlines_from_source(  # type: ignore[misc]  # noqa: PLR0917
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['vectors'])
-    def streamlines_evenly_spaced_2D(  # type: ignore[misc]  # noqa: N802, PLR0917
+    def streamlines_evenly_spaced_2D(  # noqa: N802, PLR0917
         self: _DataSetType,
         vectors: str | None = None,
         start_position: VectorLike[float] | None = None,
@@ -3438,7 +3438,7 @@ def streamlines_evenly_spaced_2D(  # type: ignore[misc]  # noqa: N802, PLR0917
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['target_reduction'])
-    def decimate_boundary(  # type: ignore[misc]
+    def decimate_boundary(
         self: _DataSetType,
         target_reduction: float = 0.5,
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -3475,7 +3475,7 @@ def decimate_boundary(  # type: ignore[misc]
         )
 
     @_deprecate_positional_args(allowed=['pointa', 'pointb'])
-    def sample_over_line(  # type: ignore[misc]  # noqa: PLR0917
+    def sample_over_line(  # noqa: PLR0917
         self: _DataSetType,
         pointa: VectorLike[float],
         pointb: VectorLike[float],
@@ -3539,7 +3539,7 @@ def sample_over_line(  # type: ignore[misc]  # noqa: PLR0917
         return line.sample(self, tolerance=tolerance, progress_bar=progress_bar)
 
     @_deprecate_positional_args(allowed=['pointa', 'pointb'])
-    def plot_over_line(  # type: ignore[misc]  # noqa: PLR0917
+    def plot_over_line(  # noqa: PLR0917
         self: _DataSetType,
         pointa: VectorLike[float],
         pointb: VectorLike[float],
@@ -3648,7 +3648,7 @@ def plot_over_line(  # type: ignore[misc]  # noqa: PLR0917
             plt.show()
 
     @_deprecate_positional_args(allowed=['points'])
-    def sample_over_multiple_lines(  # type: ignore[misc]
+    def sample_over_multiple_lines(
         self: _DataSetType,
         points: MatrixLike[float],
         tolerance: float | None = None,
@@ -3703,7 +3703,7 @@ def sample_over_multiple_lines(  # type: ignore[misc]
         return multiple_lines.sample(self, tolerance=tolerance, progress_bar=progress_bar)
 
     @_deprecate_positional_args
-    def sample_over_circular_arc(  # type: ignore[misc]  # noqa: PLR0917
+    def sample_over_circular_arc(  # noqa: PLR0917
         self: _DataSetType,
         pointa: VectorLike[float],
         pointb: VectorLike[float],
@@ -3785,7 +3785,7 @@ def sample_over_circular_arc(  # type: ignore[misc]  # noqa: PLR0917
         return circular_arc.sample(self, tolerance=tolerance, progress_bar=progress_bar)
 
     @_deprecate_positional_args
-    def sample_over_circular_arc_normal(  # type: ignore[misc]  # noqa: PLR0917
+    def sample_over_circular_arc_normal(  # noqa: PLR0917
         self: _DataSetType,
         center: VectorLike[float],
         resolution: int | None = None,
@@ -3873,7 +3873,7 @@ def sample_over_circular_arc_normal(  # type: ignore[misc]  # noqa: PLR0917
         return circular_arc.sample(self, tolerance=tolerance, progress_bar=progress_bar)
 
     @_deprecate_positional_args
-    def plot_over_circular_arc(  # type: ignore[misc]  # noqa: PLR0917
+    def plot_over_circular_arc(  # noqa: PLR0917
         self: _DataSetType,
         pointa: VectorLike[float],
         pointb: VectorLike[float],
@@ -4002,7 +4002,7 @@ def plot_over_circular_arc(  # type: ignore[misc]  # noqa: PLR0917
             plt.show()
 
     @_deprecate_positional_args
-    def plot_over_circular_arc_normal(  # type: ignore[misc]  # noqa: PLR0917
+    def plot_over_circular_arc_normal(  # noqa: PLR0917
         self: _DataSetType,
         center: VectorLike[float],
         resolution: int | None = None,
@@ -4144,7 +4144,7 @@ def plot_over_circular_arc_normal(  # type: ignore[misc]  # noqa: PLR0917
             plt.show()
 
     @_deprecate_positional_args(allowed=['ind'])
-    def extract_cells(  # type: ignore[misc]
+    def extract_cells(
         self: _DataSetType,
         ind: int | VectorLike[int],
         invert: bool = False,  # noqa: FBT001, FBT002
@@ -4188,7 +4188,7 @@ def extract_cells(  # type: ignore[misc]
         """
         if invert:
             ind_: VectorLike[int]
-            _, ind_ = numpy_to_idarr(ind, return_ind=True)  # type: ignore[misc]
+            _, ind_ = numpy_to_idarr(ind, return_ind=True)
             mask = np.ones(self.n_cells, bool)
             mask[ind_] = False
             ids = numpy_to_idarr(mask)
@@ -4219,7 +4219,7 @@ def extract_cells(  # type: ignore[misc]
         return subgrid
 
     @_deprecate_positional_args(allowed=['ind'])
-    def extract_points(  # type: ignore[misc]  # noqa: PLR0917
+    def extract_points(  # noqa: PLR0917
         self: _DataSetType,
         ind: int | VectorLike[int] | VectorLike[bool],
         adjacent_cells: bool = True,  # noqa: FBT001, FBT002
@@ -4295,7 +4295,7 @@ def extract_points(  # type: ignore[misc]  # noqa: PLR0917
         _update_alg(extract_sel, progress_bar=progress_bar, message='Extracting Points')
         return _get_output(extract_sel)
 
-    def split_values(  # type: ignore[misc]
+    def split_values(
         self: _DataSetType,
         values: None
         | (
@@ -4446,7 +4446,7 @@ def split_values(  # type: ignore[misc]
 
         """
         if values is None and ranges is None:
-            values = '_unique'  # type: ignore[assignment]
+            values = '_unique'
         return self.extract_values(
             values=values,
             ranges=ranges,
@@ -4457,7 +4457,7 @@ def split_values(  # type: ignore[misc]
             **kwargs,
         )
 
-    def extract_values(  # type: ignore[misc]
+    def extract_values(
         self: _DataSetType,
         values: (
             float | VectorLike[float] | MatrixLike[float] | dict[str, float] | dict[float, str]
@@ -4801,7 +4801,7 @@ def extract_values(  # type: ignore[misc]
 
         return self._extract_values(**kwargs)
 
-    def _validate_extract_values(  # type: ignore[misc]
+    def _validate_extract_values(
         self: _DataSetType,
         *,
         values,
@@ -5001,7 +5001,7 @@ def _split_values(  # type:ignore[misc]
                 multi.append(method(values=None, ranges=[rng], **kwargs), name)
         return multi
 
-    def _apply_component_logic_to_array(  # type: ignore[misc]
+    def _apply_component_logic_to_array(
         self: _DataSetType,
         *,
         values,
@@ -5044,7 +5044,7 @@ def _update_id_mask(logic_) -> None:
 
         return np.invert(id_mask) if invert else id_mask
 
-    def _extract_values(  # type: ignore[misc]
+    def _extract_values(
         self: _DataSetType,
         *,
         values,
@@ -5090,7 +5090,7 @@ def _extract_values(  # type: ignore[misc]
         return output
 
     @_deprecate_positional_args
-    def extract_surface(  # type: ignore[misc]  # noqa: PLR0917
+    def extract_surface(  # noqa: PLR0917
         self: _DataSetType,
         pass_pointid: bool = True,  # noqa: FBT001, FBT002
         pass_cellid: bool = True,  # noqa: FBT001, FBT002
@@ -5190,7 +5190,7 @@ def extract_surface(  # type: ignore[misc]  # noqa: PLR0917
         return _get_output(surf_filter)
 
     @_deprecate_positional_args
-    def surface_indices(  # type: ignore[misc]
+    def surface_indices(
         self: _DataSetType,
         progress_bar: bool = False,  # noqa: FBT001, FBT002
     ):
@@ -5221,7 +5221,7 @@ def surface_indices(  # type: ignore[misc]
         return surf.point_data['vtkOriginalPointIds']
 
     @_deprecate_positional_args(allowed=['feature_angle'])
-    def extract_feature_edges(  # type: ignore[misc]  # noqa: PLR0917
+    def extract_feature_edges(  # noqa: PLR0917
         self: _DataSetType,
         feature_angle: float = 30.0,
         boundary_edges: bool = True,  # noqa: FBT001, FBT002
@@ -5306,7 +5306,7 @@ def extract_feature_edges(  # type: ignore[misc]  # noqa: PLR0917
         return output
 
     @_deprecate_positional_args
-    def merge_points(  # type: ignore[misc]
+    def merge_points(
         self: _DataSetType,
         tolerance: float = 0.0,
         inplace: bool = False,  # noqa: FBT001, FBT002
@@ -5361,7 +5361,7 @@ def merge_points(  # type: ignore[misc]
         )
 
     @_deprecate_positional_args(allowed=['grid'])
-    def merge(  # type: ignore[misc]  # noqa: PLR0917
+    def merge(  # noqa: PLR0917
         self: _DataSetType,
         grid: DataSet
         | _vtk.vtkDataSet
@@ -5508,15 +5508,11 @@ def merge(  # type: ignore[misc]  # noqa: PLR0917
                 raise TypeError(msg)
         return merged
 
-    def __add__(  # type: ignore[misc]
-        self: _DataSetType, dataset
-    ):
+    def __add__(self: _DataSetType, dataset):
         """Combine this mesh with another into a :class:`pyvista.UnstructuredGrid`."""
         return DataSetFilters.merge(self, dataset)
 
-    def __iadd__(  # type: ignore[misc]
-        self: _DataSetType, dataset
-    ):
+    def __iadd__(self: _DataSetType, dataset):
         """Merge another mesh into this one if possible.
 
         "If possible" means that ``self`` is a :class:`pyvista.UnstructuredGrid`.
@@ -5536,7 +5532,7 @@ def __iadd__(  # type: ignore[misc]
         return merged
 
     @_deprecate_positional_args(allowed=['quality_measure'])
-    def compute_cell_quality(  # type: ignore[misc]
+    def compute_cell_quality(
         self: _DataSetType,
         quality_measure: str = 'scaled_jacobian',
         null_value: float = -1.0,
@@ -5693,9 +5689,7 @@ def compute_cell_quality(  # type: ignore[misc]
         _update_alg(alg, progress_bar=progress_bar, message='Computing Cell Quality')
         return _get_output(alg)
 
-    def compute_boundary_mesh_quality(  # type: ignore[misc]
-        self: _DataSetType, *, progress_bar: bool = False
-    ):
+    def compute_boundary_mesh_quality(self: _DataSetType, *, progress_bar: bool = False):
         """Compute metrics on the boundary faces of a mesh.
 
         The metrics that can be computed on the boundary faces of the mesh and are:
@@ -5744,7 +5738,7 @@ def compute_boundary_mesh_quality(  # type: ignore[misc]
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['scalars'])
-    def compute_derivative(  # type: ignore[misc]  # noqa: PLR0917
+    def compute_derivative(  # noqa: PLR0917
         self: _DataSetType,
         scalars: str | None = None,
         gradient: bool | str = True,  # noqa: FBT001, FBT002
@@ -5830,7 +5824,7 @@ def compute_derivative(  # type: ignore[misc]  # noqa: PLR0917
         # Check if scalars array given
         scalars_ = set_default_active_scalars(self).name if scalars is None else scalars
         if not isinstance(scalars_, str):
-            msg = 'scalars array must be given as a string name'  # type: ignore[unreachable]
+            msg = 'scalars array must be given as a string name'
             raise TypeError(msg)
         if not any((gradient, divergence, vorticity, qcriterion)):
             msg = 'must set at least one of gradient, divergence, vorticity, or qcriterion'
@@ -5858,7 +5852,7 @@ def compute_derivative(  # type: ignore[misc]  # noqa: PLR0917
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['shrink_factor'])
-    def shrink(  # type: ignore[misc]
+    def shrink(
         self: _DataSetType,
         shrink_factor: float = 1.0,
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -5908,11 +5902,11 @@ def shrink(  # type: ignore[misc]
         _update_alg(alg, progress_bar=progress_bar, message='Shrinking Mesh')
         output = _get_output(alg)
         if isinstance(self, _vtk.vtkPolyData):
-            return output.extract_surface()  # type: ignore[unreachable]
+            return output.extract_surface()
         return output
 
     @_deprecate_positional_args
-    def tessellate(  # type: ignore[misc]
+    def tessellate(
         self: _DataSetType,
         max_n_subdivide: int = 3,
         merge_points: bool = True,  # noqa: FBT001, FBT002
@@ -5973,7 +5967,7 @@ def tessellate(  # type: ignore[misc]
 
         """
         if isinstance(self, _vtk.vtkPolyData):
-            msg = 'Tessellate filter is not supported for PolyData objects.'  # type: ignore[unreachable]
+            msg = 'Tessellate filter is not supported for PolyData objects.'
             raise TypeError(msg)
         alg = _vtk.vtkTessellatorFilter()
         alg.SetInputData(self)
@@ -5983,7 +5977,7 @@ def tessellate(  # type: ignore[misc]
         return _get_output(alg)
 
     @_deprecate_positional_args
-    def integrate_data(  # type: ignore[misc]
+    def integrate_data(
         self: _DataSetType,
         progress_bar: bool = False,  # noqa: FBT001, FBT002
     ):
@@ -6036,7 +6030,7 @@ def integrate_data(  # type: ignore[misc]
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['n_partitions'])
-    def partition(  # type: ignore[misc]
+    def partition(
         self: _DataSetType,
         n_partitions: int,
         generate_global_id: bool = False,  # noqa: FBT001, FBT002
@@ -6130,7 +6124,7 @@ def partition(  # type: ignore[misc]
             return pyvista.merge(list(output), merge_points=False)
         return output
 
-    def oriented_bounding_box(  # type: ignore[misc]
+    def oriented_bounding_box(
         self: _DataSetType,
         box_style: Literal['frame', 'outline', 'face'] = 'face',
         *,
@@ -6309,7 +6303,7 @@ def oriented_bounding_box(  # type: ignore[misc]
             as_composite=as_composite,
         )
 
-    def bounding_box(  # type: ignore[misc]
+    def bounding_box(
         self: _DataSetType,
         box_style: Literal['frame', 'outline', 'face'] = 'face',
         *,
@@ -6466,7 +6460,7 @@ def bounding_box(  # type: ignore[misc]
                 as_composite=as_composite,
             )
 
-    def _bounding_box(  # type: ignore[misc]
+    def _bounding_box(
         self: _DataSetType,
         *,
         matrix: NumpyArray[float] | None,
@@ -6506,7 +6500,7 @@ def _multiblock_to_polydata(multiblock):
             else:
                 matrix = cast('NumpyArray[float]', matrix)
                 inverse_matrix = cast('NumpyArray[float]', inverse_matrix)
-                axes = matrix[:3, :3]  # type: ignore[assignment]
+                axes = matrix[:3, :3]
                 # We need to figure out which corner of the box to position the axes
                 # To do this we compare output axes to expected axes for all 8 corners
                 # of the box
@@ -6544,9 +6538,7 @@ def _multiblock_to_polydata(multiblock):
             return alg_output, point, axes
         return alg_output
 
-    def explode(  # type: ignore[misc]
-        self: _DataSetType, factor: float = 0.1
-    ):
+    def explode(self: _DataSetType, factor: float = 0.1):
         """Push each individual cell away from the center of the dataset.
 
         Parameters
@@ -6586,7 +6578,7 @@ def explode(  # type: ignore[misc]
         split.points += np.repeat(vec, np.diff(split.offset), axis=0)
         return split
 
-    def separate_cells(  # type: ignore[misc]
+    def separate_cells(
         self: _DataSetType,
     ):
         """Return a copy of the dataset with separated cells with no shared points.
@@ -6621,7 +6613,7 @@ def separate_cells(  # type: ignore[misc]
         return self.shrink(1.0)
 
     @_deprecate_positional_args(allowed=['cell_types'])
-    def extract_cells_by_type(  # type: ignore[misc]
+    def extract_cells_by_type(
         self: _DataSetType,
         cell_types: int | VectorLike[int],
         progress_bar: bool = False,  # noqa: FBT001, FBT002
@@ -6697,7 +6689,7 @@ def extract_cells_by_type(  # type: ignore[misc]
         return _get_output(alg)
 
     @_deprecate_positional_args(allowed=['scalars'])
-    def sort_labels(  # type: ignore[misc]  # noqa: PLR0917
+    def sort_labels(  # noqa: PLR0917
         self: _DataSetType,
         scalars: str | None = None,
         preference: Literal['point', 'cell'] = 'point',
@@ -6788,7 +6780,7 @@ def sort_labels(  # type: ignore[misc]  # noqa: PLR0917
         )
 
     @_deprecate_positional_args
-    def pack_labels(  # type: ignore[misc]  # noqa: PLR0917
+    def pack_labels(  # noqa: PLR0917
         self: _DataSetType,
         sort: bool = False,  # noqa: FBT001, FBT002
         scalars: str | None = None,
@@ -6892,7 +6884,7 @@ def pack_labels(  # type: ignore[misc]  # noqa: PLR0917
         if output_scalars is None:
             output_scalars = default_output_scalars
         if not isinstance(output_scalars, str):
-            msg = f'Output scalars must be a string, got {type(output_scalars)} instead.'  # type: ignore[unreachable]
+            msg = f'Output scalars must be a string, got {type(output_scalars)} instead.'
             raise TypeError(msg)
 
         # Do packing
@@ -6948,11 +6940,11 @@ def pack_labels(  # type: ignore[misc]  # noqa: PLR0917
                 result.cell_data[output_scalars] = packed_array
 
             # vtkPackLabels sets active scalars by default, so do the same here
-            result.set_active_scalars(output_scalars, preference=field)  # type: ignore[arg-type]
+            result.set_active_scalars(output_scalars, preference=field)
 
             return result
 
-    def color_labels(  # type: ignore[misc]
+    def color_labels(
         self: DataSet,
         colors: str
         | ColorLike
@@ -7392,7 +7384,7 @@ def _is_index_like(array_, max_value):
             return output_mesh, mapping
         return output_mesh
 
-    def voxelize_binary_mask(  # type: ignore[misc]
+    def voxelize_binary_mask(
         self: DataSet,
         *,
         background_value: int | float = 0,  # noqa: PYI041
@@ -7788,7 +7780,7 @@ def _preprocess_polydata(poly_in):
                 raise TypeError(msg)
 
             reference_volume = pyvista.ImageData()
-            reference_volume.dimensions = dimensions  # type: ignore[assignment]
+            reference_volume.dimensions = dimensions
             # Dimensions are now fixed, now adjust spacing to match poly data bounds
             # Since we are dealing with voxels as points, we want the bounds of the
             # points to be 1/2 spacing width smaller than the polydata bounds
@@ -7820,7 +7812,7 @@ def _preprocess_polydata(poly_in):
             if background_value == 0
             else np.ones(scalars_shape, dtype=scalars_dtype) * background_value
         )
-        binary_mask['mask'] = scalars  # type: ignore[assignment]
+        binary_mask['mask'] = scalars
         # Make sure that we have a clean triangle-strip polydata
         # Note: Poly was partially pre-processed earlier
         poly_ijk = poly_ijk.strip()
@@ -7829,7 +7821,7 @@ def _preprocess_polydata(poly_in):
         poly_to_stencil = _vtk.vtkPolyDataToImageStencil()
         poly_to_stencil.SetInputData(poly_ijk)
         poly_to_stencil.SetOutputSpacing(*reference_volume.spacing)
-        poly_to_stencil.SetOutputOrigin(*reference_volume.origin)  # type: ignore[call-overload]
+        poly_to_stencil.SetOutputOrigin(*reference_volume.origin)
         poly_to_stencil.SetOutputWholeExtent(*reference_volume.extent)
         _update_alg(poly_to_stencil, progress_bar=progress_bar, message='Converting polydata')
 
---FILE---
@@ -105,13 +105,13 @@ def gaussian_smooth(  # noqa: PLR0917
         alg = _vtk.vtkImageGaussianSmooth()
         alg.SetInputDataObject(self)
         if scalars is None:
-            set_default_active_scalars(self)  # type: ignore[arg-type]
-            field, scalars = self.active_scalars_info  # type: ignore[attr-defined]
+            set_default_active_scalars(self)
+            field, scalars = self.active_scalars_info
             if field.value == 1:
                 msg = 'If `scalars` not given, active scalars must be point array.'
                 raise ValueError(msg)
         else:
-            field = self.get_array_association(scalars, preference='point')  # type: ignore[attr-defined]
+            field = self.get_array_association(scalars, preference='point')
             if field.value == 1:
                 msg = 'Can only process point data, given `scalars` are cell data.'
                 raise ValueError(msg)
@@ -123,11 +123,11 @@ def gaussian_smooth(  # noqa: PLR0917
             scalars,
         )  # args: (idx, port, connection, field, name)
         if isinstance(radius_factor, Iterable):
-            alg.SetRadiusFactors(radius_factor)  # type: ignore[call-overload]
+            alg.SetRadiusFactors(radius_factor)
         else:
             alg.SetRadiusFactors(radius_factor, radius_factor, radius_factor)
         if isinstance(std_dev, Iterable):
-            alg.SetStandardDeviations(std_dev)  # type: ignore[call-overload]
+            alg.SetStandardDeviations(std_dev)
         else:
             alg.SetStandardDeviations(std_dev, std_dev, std_dev)
         _update_alg(alg, progress_bar=progress_bar, message='Performing Gaussian Smoothing')
@@ -203,10 +203,10 @@ def median_smooth(  # noqa: PLR0917
         alg = _vtk.vtkImageMedian3D()
         alg.SetInputDataObject(self)
         if scalars is None:
-            set_default_active_scalars(self)  # type: ignore[arg-type]
-            field, scalars = self.active_scalars_info  # type: ignore[attr-defined]
+            set_default_active_scalars(self)
+            field, scalars = self.active_scalars_info
         else:
-            field = self.get_array_association(scalars, preference=preference)  # type: ignore[attr-defined]
+            field = self.get_array_association(scalars, preference=preference)
         alg.SetInputArrayToProcess(
             0,
             0,
@@ -356,13 +356,13 @@ def image_dilate_erode(  # noqa: PLR0917
         alg = _vtk.vtkImageDilateErode3D()
         alg.SetInputDataObject(self)
         if scalars is None:
-            set_default_active_scalars(self)  # type: ignore[arg-type]
-            field, scalars = self.active_scalars_info  # type: ignore[attr-defined]
+            set_default_active_scalars(self)
+            field, scalars = self.active_scalars_info
             if field.value == 1:
                 msg = 'If `scalars` not given, active scalars must be point array.'
                 raise ValueError(msg)
         else:
-            field = self.get_array_association(scalars, preference='point')  # type: ignore[attr-defined]
+            field = self.get_array_association(scalars, preference='point')
             if field.value == 1:
                 msg = 'Can only process point data, given `scalars` are cell data.'
                 raise ValueError(msg)
@@ -458,19 +458,19 @@ def image_threshold(  # noqa: PLR0917
 
         """
         if scalars is None:
-            set_default_active_scalars(self)  # type: ignore[arg-type]
-            field, scalars = self.active_scalars_info  # type: ignore[attr-defined]
+            set_default_active_scalars(self)
+            field, scalars = self.active_scalars_info
         else:
-            field = self.get_array_association(scalars, preference=preference)  # type: ignore[attr-defined]
+            field = self.get_array_association(scalars, preference=preference)
 
         # For some systems integer scalars won't threshold
         # correctly. Cast to float to be robust.
         cast_dtype = np.issubdtype(
-            array_dtype := self.active_scalars.dtype,  # type: ignore[attr-defined]
+            array_dtype := self.active_scalars.dtype,
             int,
         ) and array_dtype != np.dtype(np.uint8)
         if cast_dtype:
-            self[scalars] = self[scalars].astype(float, casting='safe')  # type: ignore[index]
+            self[scalars] = self[scalars].astype(float, casting='safe')
 
         alg = _vtk.vtkImageThreshold()
         alg.SetInputDataObject(self)
@@ -493,19 +493,19 @@ def image_threshold(  # noqa: PLR0917
         # set the replacement values / modes
         if in_value is not None:
             alg.SetReplaceIn(True)
-            alg.SetInValue(np.array(in_value).astype(array_dtype))  # type: ignore[arg-type]
+            alg.SetInValue(np.array(in_value).astype(array_dtype))
         else:
             alg.SetReplaceIn(False)
         if out_value is not None:
             alg.SetReplaceOut(True)
-            alg.SetOutValue(np.array(out_value).astype(array_dtype))  # type: ignore[arg-type]
+            alg.SetOutValue(np.array(out_value).astype(array_dtype))
         else:
             alg.SetReplaceOut(False)
         # run the algorithm
         _update_alg(alg, progress_bar=progress_bar, message='Performing Image Thresholding')
         output = _get_output(alg)
         if cast_dtype:
-            self[scalars] = self[scalars].astype(array_dtype)  # type: ignore[index]
+            self[scalars] = self[scalars].astype(array_dtype)
             output[scalars] = output[scalars].astype(array_dtype)
         return output
 
@@ -570,15 +570,15 @@ def fft(self, output_scalars_name=None, progress_bar: bool = False):  # noqa: FB
 
         """
         # check for active scalars, otherwise risk of segfault
-        if self.point_data.active_scalars_name is None:  # type: ignore[attr-defined]
+        if self.point_data.active_scalars_name is None:
             try:
-                set_default_active_scalars(self)  # type: ignore[arg-type]
+                set_default_active_scalars(self)
             except MissingDataError:
                 msg = 'FFT filter requires point scalars.'
                 raise MissingDataError(msg) from None
 
             # possible only cell scalars were made active
-            if self.point_data.active_scalars_name is None:  # type: ignore[attr-defined]
+            if self.point_data.active_scalars_name is None:
                 msg = 'FFT filter requires point scalars.'
                 raise MissingDataError(msg)
 
@@ -588,7 +588,7 @@ def fft(self, output_scalars_name=None, progress_bar: bool = False):  # noqa: FB
         output = _get_output(alg)
         self._change_fft_output_scalars(
             output,
-            self.point_data.active_scalars_name,  # type: ignore[attr-defined]
+            self.point_data.active_scalars_name,
             output_scalars_name,
         )
         return output
@@ -663,7 +663,7 @@ def rfft(self, output_scalars_name=None, progress_bar: bool = False):  # noqa: F
         output = _get_output(alg)
         self._change_fft_output_scalars(
             output,
-            self.point_data.active_scalars_name,  # type: ignore[attr-defined]
+            self.point_data.active_scalars_name,
             output_scalars_name,
         )
         return output
@@ -744,7 +744,7 @@ def low_pass(  # noqa: PLR0917
         output = _get_output(alg)
         self._change_fft_output_scalars(
             output,
-            self.point_data.active_scalars_name,  # type: ignore[attr-defined]
+            self.point_data.active_scalars_name,
             output_scalars_name,
         )
         return output
@@ -825,7 +825,7 @@ def high_pass(  # noqa: PLR0917
         output = _get_output(alg)
         self._change_fft_output_scalars(
             output,
-            self.point_data.active_scalars_name,  # type: ignore[attr-defined]
+            self.point_data.active_scalars_name,
             output_scalars_name,
         )
         return output
@@ -847,10 +847,10 @@ def _check_fft_scalars(self):
 
         """
         # check for complex active point scalars, otherwise the risk of segfault
-        if self.point_data.active_scalars_name is None:  # type: ignore[attr-defined]
-            possible_scalars = self.point_data.keys()  # type: ignore[attr-defined]
+        if self.point_data.active_scalars_name is None:
+            possible_scalars = self.point_data.keys()
             if len(possible_scalars) == 1:
-                self.set_active_scalars(possible_scalars[0], preference='point')  # type: ignore[attr-defined]
+                self.set_active_scalars(possible_scalars[0], preference='point')
             elif len(possible_scalars) > 1:
                 msg = (
                     'There are multiple point scalars available. Set one to be '
@@ -861,7 +861,7 @@ def _check_fft_scalars(self):
                 msg = 'FFT filters require point scalars.'
                 raise MissingDataError(msg)
 
-        if not np.issubdtype(self.point_data.active_scalars.dtype, np.complexfloating):  # type: ignore[attr-defined]
+        if not np.issubdtype(self.point_data.active_scalars.dtype, np.complexfloating):
             msg = (
                 'Active scalars must be complex data for this filter, represented '
                 'as an array with a datatype of `numpy.complex64` or '
@@ -1002,13 +1002,13 @@ def contour_labeled(  # noqa: PLR0917
 
         alg = _vtk.vtkSurfaceNets3D()
         if scalars is None:
-            set_default_active_scalars(self)  # type: ignore[arg-type]
-            field, scalars = self.active_scalars_info  # type: ignore[attr-defined]
+            set_default_active_scalars(self)
+            field, scalars = self.active_scalars_info
             if field != FieldAssociation.POINT:
                 msg = 'If `scalars` not given, active scalars must be point array.'
                 raise ValueError(msg)
         else:
-            field = self.get_array_association(scalars, preference='point')  # type: ignore[attr-defined]
+            field = self.get_array_association(scalars, preference='point')
             if field != FieldAssociation.POINT:
                 msg = (
                     f'Can only process point data, given `scalars` are {field.name.lower()} data.'
@@ -1029,13 +1029,13 @@ def contour_labeled(  # noqa: PLR0917
         elif output_mesh_type == 'triangles':
             alg.SetOutputMeshTypeToTriangles()
         else:
-            msg = f'Invalid output mesh type "{output_mesh_type}", use "quads" or "triangles"'  # type: ignore[unreachable]
+            msg = f'Invalid output mesh type "{output_mesh_type}", use "quads" or "triangles"'
             raise ValueError(msg)
         if output_style == 'default':
             alg.SetOutputStyleToDefault()
         elif output_style == 'boundary':
             alg.SetOutputStyleToBoundary()
-        elif output_style == 'selected':  # type: ignore[unreachable]
+        elif output_style == 'selected':
             msg = f'Output style "{output_style}" is not implemented'
             raise NotImplementedError(msg)
         else:
@@ -1055,7 +1055,7 @@ def contour_labeled(  # noqa: PLR0917
             )
         return wrap(alg.GetOutput())
 
-    def contour_labels(  # type: ignore[misc]
+    def contour_labels(
         self: ImageData,
         boundary_style: Literal['external', 'internal', 'all', 'strict_external'] = 'external',
         *,
@@ -1549,7 +1549,7 @@ def _configure_boundaries(
             output_ids = output_ids.astype(float)
 
             # Add selected outputs
-            [alg.AddSelectedLabel(label_id) for label_id in output_ids]  # type: ignore[func-returns-value]
+            [alg.AddSelectedLabel(label_id) for label_id in output_ids]
 
             # The following logic enables the generation of internal boundaries
             if input_ids is not None:
@@ -1565,7 +1565,7 @@ def _configure_boundaries(
                     background_value,
                 )
 
-            [alg.SetLabel(int(val), val) for val in internal_ids]  # type: ignore[func-returns-value]
+            [alg.SetLabel(int(val), val) for val in internal_ids]
 
         def _configure_smoothing(
             alg_: _vtk.vtkSurfaceNets3D,
@@ -1697,7 +1697,7 @@ def _is_small_number(num) -> bool | np.bool_:
                 unique_values = np.unique(internal_values, axis=0)
                 for i, value in enumerate(unique_values):
                     is_value = np.all(labels_array == value, axis=1)
-                    labels_array[is_value, 0] = -(i + 1)  # type: ignore[index]
+                    labels_array[is_value, 0] = -(i + 1)
 
             # Keep first component only
             output.cell_data[PV_NAME] = output.cell_data[PV_NAME][:, 0]
@@ -1737,7 +1737,7 @@ def _is_small_number(num) -> bool | np.bool_:
                 del output.cell_data['Normals']
         return output
 
-    def points_to_cells(  # type: ignore[misc]
+    def points_to_cells(
         self: ImageData,
         scalars: str | None = None,
         *,
@@ -1940,7 +1940,7 @@ def points_to_cells(  # type: ignore[misc]
             copy=copy,
         )
 
-    def cells_to_points(  # type: ignore[misc]
+    def cells_to_points(
         self: ImageData,
         scalars: str | None = None,
         *,
@@ -2099,7 +2099,7 @@ def cells_to_points(  # type: ignore[misc]
             copy=copy,
         )
 
-    def _remesh_points_cells(  # type: ignore[misc]
+    def _remesh_points_cells(
         self: ImageData,
         *,
         points_to_cells: bool,
@@ -2428,10 +2428,10 @@ def _get_num_components(array_):
 
         # Validate scalars
         if scalars is None:
-            set_default_active_scalars(self)  # type: ignore[arg-type]
-            field, scalars = self.active_scalars_info  # type: ignore[attr-defined]
+            set_default_active_scalars(self)
+            field, scalars = self.active_scalars_info
         else:
-            field = self.get_array_association(scalars, preference='point')  # type: ignore[attr-defined]
+            field = self.get_array_association(scalars, preference='point')
         if field != FieldAssociation.POINT:
             msg = (
                 f"Scalars '{scalars}' must be associated with point data. "
@@ -2476,13 +2476,13 @@ def _get_num_components(array_):
         dims_mask, _ = self._validate_dimensional_operation(
             operation_mask=dimensionality,
             operator=operator.add,
-            operation_size=all_pad_sizes[::2] + all_pad_sizes[1::2],  # type: ignore[arg-type]
+            operation_size=all_pad_sizes[::2] + all_pad_sizes[1::2],
         )
         all_pad_sizes = all_pad_sizes * np.repeat(dims_mask, 2)
 
         # Define new extents after padding
         pad_xn, pad_xp, pad_yn, pad_yp, pad_zn, pad_zp = all_pad_sizes
-        ext_xn, ext_xp, ext_yn, ext_yp, ext_zn, ext_zp = self.GetExtent()  # type: ignore[attr-defined]
+        ext_xn, ext_xp, ext_yn, ext_yp, ext_zn, ext_zp = self.GetExtent()
 
         padded_extents = (
             ext_xn - pad_xn,  # minX
@@ -2503,12 +2503,12 @@ def _get_num_components(array_):
             if pad_value == 'mirror':
                 alg = _vtk.vtkImageMirrorPad()
             elif pad_value == 'wrap':
-                alg = _vtk.vtkImageWrapPad()  # type: ignore[assignment]
+                alg = _vtk.vtkImageWrapPad()
             else:
                 raise ValueError(error_msg)
         else:
             val = np.atleast_1d(pad_value)
-            num_input_components = _get_num_components(self.active_scalars)  # type: ignore[attr-defined]
+            num_input_components = _get_num_components(self.active_scalars)
             if not (
                 val.ndim == 1
                 and (np.issubdtype(val.dtype, np.floating) or np.issubdtype(val.dtype, np.integer))
@@ -2523,7 +2523,7 @@ def _get_num_components(array_):
             val = np.broadcast_to(val, (num_input_components,))
             if num_input_components > 1:
                 pad_multi_component = True
-                data = self.point_data  # type: ignore[attr-defined]
+                data = self.point_data
                 array_names = data.keys() if pad_all_scalars else [scalars]
                 for array_name in array_names:
                     array = data[array_name]
@@ -2543,7 +2543,7 @@ def _get_num_components(array_):
                         raise ValueError(msg)
             else:
                 pad_multi_component = False
-            alg = _vtk.vtkImageConstantPad()  # type: ignore[assignment]
+            alg = _vtk.vtkImageConstantPad()
 
         alg.SetInputDataObject(self)
         alg.SetOutputWholeExtent(*padded_extents)
@@ -2559,12 +2559,12 @@ def _update_and_get_output():
                 return _get_output(alg)
 
             # Set scalars since the filter only operates on the active scalars
-            self.set_active_scalars(scalars_, preference='point')  # type: ignore[attr-defined]
+            self.set_active_scalars(scalars_, preference='point')
             if pad_multi_component is None:
                 return _update_and_get_output()
             else:
                 # Constant padding
-                alg.SetConstant(val[0])  # type: ignore[attr-defined]
+                alg.SetConstant(val[0])
                 output = _update_and_get_output()
                 if pad_multi_component is False:
                     # Single component padding
@@ -2575,7 +2575,7 @@ def _update_and_get_output():
                     output_scalars = output.active_scalars
                     num_output_components = _get_num_components(output_scalars)
                     for component in range(1, num_output_components):
-                        alg.SetConstant(val[component])  # type: ignore[attr-defined]
+                        alg.SetConstant(val[component])
                         output_scalars[:, component] = _update_and_get_output()[scalars_][
                             :,
                             component,
@@ -2587,7 +2587,7 @@ def _update_and_get_output():
 
         # This filter pads only the active scalars, other arrays are returned empty.
         # We need to pad those other arrays or remove them from the output.
-        for point_array in self.point_data:  # type: ignore[attr-defined]
+        for point_array in self.point_data:
             if point_array != scalars:
                 if pad_all_scalars:
                     output[point_array] = _get_padded_output(point_array)[point_array]
@@ -2597,7 +2597,7 @@ def _update_and_get_output():
             data.remove(cell_array)
 
         # Restore active scalars
-        self.set_active_scalars(scalars, preference='point')  # type: ignore[attr-defined]
+        self.set_active_scalars(scalars, preference='point')
         return output
 
     def label_connectivity(
@@ -2783,7 +2783,7 @@ def label_connectivity(
 
         """
         # Get a copy of input to not overwrite data
-        input_mesh = self.copy()  # type: ignore[attr-defined]
+        input_mesh = self.copy()
 
         if scalars is None:
             set_default_active_scalars(input_mesh)
@@ -2812,7 +2812,7 @@ def label_connectivity(
                 unique_scalars = np.unique(input_mesh.point_data[scalars])
                 scalar_range = (unique_scalars[1], unique_scalars[-1])
             else:
-                scalar_range = _validation.validate_data_range(scalar_range)  # type: ignore[arg-type]
+                scalar_range = _validation.validate_data_range(scalar_range)
             alg.SetScalarRange(*scalar_range)
 
         scalars_casted_to_float = False
@@ -2830,7 +2830,7 @@ def label_connectivity(
             0,
             0,
             field.value,
-            scalars,  # type: ignore[arg-type]
+            scalars,
         )  # args: (idx, port, connection, field, name)
 
         if extraction_mode == 'all':
@@ -2857,7 +2857,7 @@ def label_connectivity(
             alg.SetExtractionModeToSeededRegions()
             alg.SetSeedData(point_seeds)
         else:
-            msg = (  # type: ignore[unreachable]
+            msg = (
                 f'Invalid `extraction_mode` "{extraction_mode}", '
                 f'use "all", "largest", or "seeded".'
             )
@@ -2877,7 +2877,7 @@ def label_connectivity(
                 raise ValueError(msg)
             alg.SetLabelModeToSeedScalar()
         else:
-            msg = f'Invalid `label_mode` "{label_mode}", use "size", "constant", or "seeds".'  # type: ignore[unreachable]
+            msg = f'Invalid `label_mode` "{label_mode}", use "size", "constant", or "seeds".'
             raise ValueError(msg)
 
         _update_alg(
@@ -2895,24 +2895,24 @@ def label_connectivity(
             output = output.points_to_cells(dimensionality=(True, True, True), copy=False)
             # Add label `RegionId` to original dataset as cell data if required
             if inplace:
-                self.cell_data['RegionId'] = output.cell_data['RegionId']  # type: ignore[attr-defined]
-                self.set_active_scalars(name='RegionId', preference='cell')  # type: ignore[attr-defined]
+                self.cell_data['RegionId'] = output.cell_data['RegionId']
+                self.set_active_scalars(name='RegionId', preference='cell')
 
         elif inplace:
             # Add label `RegionId` to original dataset as point data if required
-            self.point_data['RegionId'] = output.point_data['RegionId']  # type: ignore[attr-defined]
-            self.set_active_scalars(name='RegionId', preference='point')  # type: ignore[attr-defined]
+            self.point_data['RegionId'] = output.point_data['RegionId']
+            self.set_active_scalars(name='RegionId', preference='point')
             if scalars_casted_to_float:
                 input_mesh.point_data[scalars] = input_mesh.point_data[scalars].astype(int)
 
         if inplace:
-            return self, labels, sizes  # type: ignore[return-value]
+            return self, labels, sizes
         return output, labels, sizes
 
     def _validate_dimensional_operation(
         self,
         operation_mask: VectorLike[bool] | Literal[0, 1, 2, 3, '0D', '1D', '2D', '3D', 'preserve'],
-        operator: Callable,  # type: ignore[type-arg]
+        operator: Callable,
         operation_size: int | VectorLike[int],
     ) -> tuple[NDArray[np.bool_], NDArray[np.bool_]]:
         """Validate dimensional operations (internal helper).
@@ -2978,7 +2978,7 @@ def _validate_dimensional_operation(
         (array([ True, False,  True]), array([6, 1, 6]))
 
         """
-        dimensions = np.asarray(self.dimensions)  # type: ignore[attr-defined]
+        dimensions = np.asarray(self.dimensions)
         # Build an array of the operation size
         operation_size = _validation.validate_array3(operation_size, reshape=True, broadcast=True)
 
@@ -2999,7 +2999,7 @@ def _validate_dimensional_operation(
         else:
             # Validate that the target dimensionality is valid
             try:
-                target_dimensionality = _validation.validate_dimensionality(operation_mask)  # type: ignore[arg-type]
+                target_dimensionality = _validation.validate_dimensionality(operation_mask)
             except ValueError:
                 msg = (
                     f'`{operation_mask}` is not a valid `operation_mask`.'
@@ -3045,7 +3045,7 @@ def _validate_dimensional_operation(
                 }[target_dimensionality]
                 msg = (
                     f'The operation requires to {operator.__name__} at least {operation_size} '
-                    f'dimension(s) to {self.dimensions}. A {operation_mask} ImageData with dims '  # type: ignore[attr-defined]
+                    f'dimension(s) to {self.dimensions}. A {operation_mask} ImageData with dims '
                     f'{desired_dimensions} cannot be obtained.'
                 )
                 raise ValueError(msg)
@@ -3063,7 +3063,7 @@ def _validate_dimensional_operation(
 
         return dimensions_mask, dimensions_result
 
-    def resample(  # type: ignore[misc]
+    def resample(
         self: ImageData,
         sample_rate: float | VectorLike[float] | None = None,
         interpolation: Literal[
@@ -3461,7 +3461,7 @@ def resample(  # type: ignore[misc]
             name = scalars
             field = self.get_array_association(scalars, preference=preference)
 
-        active_scalars = self.get_array(name, preference=field.name.lower())  # type: ignore[arg-type]
+        active_scalars = self.get_array(name, preference=field.name.lower())
 
         # Validate interpolation and modify scalars as needed
         input_dtype = active_scalars.dtype
@@ -3535,7 +3535,7 @@ def resample(  # type: ignore[misc]
             if dimensions is not None:
                 dimensions_ = np.array(dimensions)
                 dimensions_ = dimensions_ - 1 if processing_cell_scalars else dimensions_
-                reference_image.dimensions = dimensions_  # type: ignore[misc]
+                reference_image.dimensions = dimensions_
             new_dimensions = np.array(reference_image.dimensions)
 
         # Compute the magnification factors to use with the filter
@@ -3573,7 +3573,7 @@ def resample(  # type: ignore[misc]
             interpolator = _vtk.vtkImageSincInterpolator()
             interpolator.SetWindowFunctionToBlackman()
         else:  # pragma: no cover
-            msg = f"Unexpected interpolation mode '{interpolation}'."  # type: ignore[unreachable]
+            msg = f"Unexpected interpolation mode '{interpolation}'."
             raise RuntimeError(msg)
 
         if anti_aliasing and np.any(magnification_factors < 1.0):
@@ -3660,7 +3660,7 @@ def resample(  # type: ignore[misc]
             return self
         return output_image
 
-    def select_values(  # type: ignore[misc]
+    def select_values(
         self: ImageData,
         values: (
             float | VectorLike[float] | MatrixLike[float] | dict[str, float] | dict[float, str]
@@ -3916,7 +3916,7 @@ def select_values(  # type: ignore[misc]
 
         return self._select_values(**kwargs)
 
-    def _select_values(  # type: ignore[misc]
+    def _select_values(
         self: ImageData,
         *,
         values,
---FILE---
@@ -123,27 +123,27 @@ def concatenate(self, other, axis, tolerance=0.0):
             raise RuntimeError(msg)
 
         # check dimensions are compatible
-        for i, (dim1, dim2) in enumerate(zip(self.dimensions, other.dimensions)):  # type: ignore[attr-defined]
+        for i, (dim1, dim2) in enumerate(zip(self.dimensions, other.dimensions)):
             if i == axis:
                 continue
             if dim1 != dim2:
                 msg = (
-                    f'StructuredGrids with dimensions {self.dimensions} and {other.dimensions} '  # type: ignore[attr-defined]
+                    f'StructuredGrids with dimensions {self.dimensions} and {other.dimensions} '
                     'are not compatible.'
                 )
                 raise ValueError(msg)
 
         # check point/cell variables are the same
-        if set(self.point_data.keys()) != set(other.point_data.keys()):  # type: ignore[attr-defined]
+        if set(self.point_data.keys()) != set(other.point_data.keys()):
             msg = 'Grid to concatenate has different point array names.'
             raise RuntimeError(msg)
-        if set(self.cell_data.keys()) != set(other.cell_data.keys()):  # type: ignore[attr-defined]
+        if set(self.cell_data.keys()) != set(other.cell_data.keys()):
             msg = 'Grid to concatenate has different cell array names.'
             raise RuntimeError(msg)
 
         # check that points are coincident (within tolerance) along seam
         if not np.allclose(
-            np.take(self.points_matrix, indices=-1, axis=axis),  # type: ignore[attr-defined]
+            np.take(self.points_matrix, indices=-1, axis=axis),
             np.take(other.points_matrix, indices=0, axis=axis),
             atol=tolerance,
         ):
@@ -156,18 +156,18 @@ def concatenate(self, other, axis, tolerance=0.0):
         # slice to cut off the repeated grid face
         slice_spec = [slice(None, None, None)] * 3
         slice_spec[axis] = slice(0, -1, None)
-        slice_spec = tuple(slice_spec)  # type: ignore[assignment] # trigger basic indexing
+        slice_spec = tuple(slice_spec)  # trigger basic indexing
 
         # concatenate points, cutting off duplicate
         new_points = np.concatenate(
-            (self.points_matrix[slice_spec], other.points_matrix),  # type: ignore[attr-defined]
+            (self.points_matrix[slice_spec], other.points_matrix),
             axis=axis,
         )
 
         # concatenate point arrays, cutting off duplicate
         new_point_data = {}
-        for name, point_array in self.point_data.items():  # type: ignore[attr-defined]
-            arr_1 = self._reshape_point_array(point_array)  # type: ignore[attr-defined]
+        for name, point_array in self.point_data.items():
+            arr_1 = self._reshape_point_array(point_array)
             arr_2 = other._reshape_point_array(other.point_data[name])
             if not np.array_equal(
                 np.take(arr_1, indices=-1, axis=axis),
@@ -182,20 +182,20 @@ def concatenate(self, other, axis, tolerance=0.0):
                 order='F',
             )
 
-        new_dims = np.array(self.dimensions)  # type: ignore[attr-defined]
+        new_dims = np.array(self.dimensions)
         new_dims[axis] += other.dimensions[axis] - 1
 
         # concatenate cell arrays
         new_cell_data = {}
-        for name, cell_array in self.cell_data.items():  # type: ignore[attr-defined]
-            arr_1 = self._reshape_cell_array(cell_array)  # type: ignore[attr-defined]
+        for name, cell_array in self.cell_data.items():
+            arr_1 = self._reshape_cell_array(cell_array)
             arr_2 = other._reshape_cell_array(other.cell_data[name])
             new_cell_data[name] = np.concatenate((arr_1, arr_2), axis=axis).ravel(order='F')
 
         # assemble output
         joined = pyvista.StructuredGrid()
         joined.dimensions = list(new_dims)
-        joined.points = new_points.reshape((-1, 3), order='F')  # type: ignore[misc]
+        joined.points = new_points.reshape((-1, 3), order='F')
         joined.point_data.update(new_point_data)
         joined.cell_data.update(new_cell_data)
 
---FILE---
@@ -179,7 +179,7 @@ class RectilinearGrid(Grid, RectilinearGridFilters, _vtk.vtkRectilinearGrid):
             str,
             type[_vtk.vtkRectilinearGridWriter | _vtk.vtkXMLRectilinearGridWriter],
         ]
-    ] = {  # type: ignore[assignment]
+    ] = {
         '.vtk': _vtk.vtkRectilinearGridWriter,
         '.vtr': _vtk.vtkXMLRectilinearGridWriter,
     }
@@ -205,8 +205,8 @@ def __init__(
             elif isinstance(args[0], (np.ndarray, Sequence)):
                 self._from_arrays(
                     x=np.asanyarray(args[0]),
-                    y=None,  # type: ignore[arg-type]
-                    z=None,  # type: ignore[arg-type]
+                    y=None,
+                    z=None,
                     check_duplicates=check_duplicates,
                 )
             else:
@@ -222,14 +222,14 @@ def __init__(
                 self._from_arrays(
                     x=np.asanyarray(args[0]),
                     y=np.asanyarray(args[1]),
-                    z=np.asanyarray(args[2]),  # type: ignore[misc]
+                    z=np.asanyarray(args[2]),
                     check_duplicates=check_duplicates,
                 )
             elif all([arg0_is_arr, arg1_is_arr]):
                 self._from_arrays(
                     x=np.asanyarray(args[0]),
                     y=np.asanyarray(args[1]),
-                    z=None,  # type: ignore[arg-type]
+                    z=None,
                     check_duplicates=check_duplicates,
                 )
             else:
@@ -326,7 +326,7 @@ def meshgrid(
             out = cast('tuple[NumpyArray[float], NumpyArray[float], NumpyArray[float]]', out)
         return out
 
-    @property  # type: ignore[override]
+    @property
     def points(self: Self) -> NumpyArray[float]:
         """Return a copy of the points as an ``(n, 3)`` numpy array.
 
@@ -491,7 +491,7 @@ def z(self: Self, coords: VectorLike[float]) -> None:
         self._update_dimensions()
         self.Modified()
 
-    @Grid.dimensions.setter  # type: ignore[attr-defined]
+    @Grid.dimensions.setter
     def dimensions(self: Self, _dims: VectorLike[int]) -> None:
         """Set Dimensions.
 
@@ -619,7 +619,7 @@ class ImageData(Grid, ImageDataFilters, _vtk.vtkImageData):
 
     """
 
-    _WRITERS: ClassVar[dict[str, type[_vtk.vtkDataSetWriter | _vtk.vtkXMLImageDataWriter]]] = {  # type: ignore[assignment]
+    _WRITERS: ClassVar[dict[str, type[_vtk.vtkDataSetWriter | _vtk.vtkXMLImageDataWriter]]] = {
         '.vtk': _vtk.vtkDataSetWriter,
         '.vti': _vtk.vtkXMLImageDataWriter,
     }
@@ -648,7 +648,7 @@ def __init__(  # noqa: PLR0917
             elif isinstance(uinput, (str, Path)):
                 self._from_file(uinput)
             else:
-                msg = (  # type: ignore[unreachable]
+                msg = (
                     'First argument, ``uinput`` must be either ``vtkImageData`` '
                     f'or a path, not {type(uinput)}.  Use keyword arguments to '
                     'specify dimensions, spacing, and origin. For example:\n\n'
@@ -661,13 +661,13 @@ def __init__(  # noqa: PLR0917
                 raise TypeError(msg)
         else:
             if dimensions is not None:
-                self.dimensions = dimensions  # type: ignore[assignment]
-            self.origin = origin  # type: ignore[assignment]
-            self.spacing = spacing  # type: ignore[assignment]
+                self.dimensions = dimensions
+            self.origin = origin
+            self.spacing = spacing
             if direction_matrix is not None:
-                self.direction_matrix = direction_matrix  # type: ignore[assignment]
+                self.direction_matrix = direction_matrix
             if offset is not None:
-                self.offset = offset  # type: ignore[assignment]
+                self.offset = offset
 
     def __repr__(self: Self) -> str:
         """Return the default representation."""
@@ -677,7 +677,7 @@ def __str__(self: Self) -> str:
         """Return the default str representation."""
         return DataSet.__str__(self)
 
-    @property  # type: ignore[override]
+    @property
     def points(self: Self) -> NumpyArray[float]:
         """Build a copy of the implicitly defined points as a numpy array.
 
@@ -822,7 +822,7 @@ def origin(self: Self) -> tuple[float]:  # numpydoc ignore=RT01
         >>> pl.show()
 
         """
-        return self.GetOrigin()  # type: ignore[return-value]
+        return self.GetOrigin()
 
     @origin.setter
     def origin(self: Self, origin: VectorLike[float]) -> None:
@@ -1107,9 +1107,9 @@ def index_to_physical_matrix(
                 'Shear is not supported when setting `ImageData` `index_to_physical_matrix`.'
             )
 
-        self.origin = T  # type: ignore[assignment]
+        self.origin = T
         self.direction_matrix = R * N
-        self.spacing = S  # type: ignore[assignment]
+        self.spacing = S
 
     @property
     def physical_to_index_matrix(self: Self) -> NumpyArray[float]:
---FILE---
@@ -5,7 +5,6 @@
 from collections.abc import Iterable
 from collections.abc import Sequence
 import contextlib
-from functools import wraps
 import numbers
 from pathlib import Path
 from textwrap import dedent
@@ -87,7 +86,7 @@ class _PointSet(DataSet):
     This holds methods common to PolyData and UnstructuredGrid.
     """
 
-    _WRITERS: ClassVar[dict[str, type[_vtk.vtkSimplePointsWriter]]] = {  # type: ignore[assignment]
+    _WRITERS: ClassVar[dict[str, type[_vtk.vtkSimplePointsWriter]]] = {
         '.xyz': _vtk.vtkSimplePointsWriter,
     }
 
@@ -119,7 +118,7 @@ def center_of_mass(self, scalars_weight: bool = False) -> NumpyArray[float]:  #
         alg.Update()
         return np.array(alg.GetCenter())
 
-    def shallow_copy(self, to_copy: DataSet) -> None:  # type: ignore[override]
+    def shallow_copy(self, to_copy: DataSet) -> None:
         """Create a shallow copy from a different dataset into this one.
 
         This method mutates this dataset and returns ``None``.
@@ -347,7 +346,7 @@ def __init__(self, var_inp=None, deep: bool = False, force_float: bool = True) -
             if deep:
                 self.deep_copy(var_inp)
             else:
-                self.shallow_copy(var_inp)  # type: ignore[arg-type]
+                self.shallow_copy(var_inp)
         else:
             self.SetPoints(vtk_points(var_inp, deep=deep, force_float=force_float))
 
@@ -412,22 +411,19 @@ def cast_to_unstructured_grid(self) -> pyvista.UnstructuredGrid:
         """
         return self.cast_to_polydata(deep=False).cast_to_unstructured_grid()
 
-    @wraps(DataSet.plot)  # type: ignore[has-type]
     def plot(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and plot."""
         pdata = self.cast_to_polydata(deep=False)
         kwargs.setdefault('style', 'points')
         return pdata.plot(*args, **kwargs)
 
-    @wraps(PolyDataFilters.threshold)  # type: ignore[has-type]
     def threshold(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
         Need this because cell-wise operations fail for PointSets.
         """
         return self.cast_to_polydata(deep=False).threshold(*args, **kwargs).cast_to_pointset()
 
-    @wraps(PolyDataFilters.threshold_percent)  # type:ignore[has-type]
     def threshold_percent(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and threshold.
 
@@ -437,7 +433,6 @@ def threshold_percent(self, *args, **kwargs):  # numpydoc ignore=RT01
             self.cast_to_polydata(deep=False).threshold_percent(*args, **kwargs).cast_to_pointset()
         )
 
-    @wraps(PolyDataFilters.explode)
     def explode(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and explode.
 
@@ -446,7 +441,6 @@ def explode(self, *args, **kwargs):  # numpydoc ignore=RT01
         """
         return self.cast_to_polydata(deep=False).explode(*args, **kwargs).cast_to_pointset()
 
-    @wraps(PolyDataFilters.delaunay_3d)  # type: ignore[has-type]
     def delaunay_3d(self, *args, **kwargs):  # numpydoc ignore=RT01
         """Cast to PolyData and run delaunay_3d."""
         return self.cast_to_polydata(deep=False).delaunay_3d(*args, **kwargs)
@@ -763,7 +757,7 @@ class PolyData(_PointSet, PolyDataFilters, _vtk.vtkPolyData):
             str,
             (type[_PolyDataWriterAlias]),
         ]
-    ] = {  # type: ignore[assignment]
+    ] = {
         '.ply': _vtk.vtkPLYWriter,
         '.vtp': _vtk.vtkXMLPolyDataWriter,
         '.stl': _vtk.vtkSTLWriter,
@@ -819,7 +813,7 @@ def __init__(  # noqa: PLR0917
             if deep:
                 self.deep_copy(var_inp)
             else:
-                self.shallow_copy(var_inp)  # type: ignore[arg-type]
+                self.shallow_copy(var_inp)
             return
 
         # First parameter is points
@@ -861,7 +855,7 @@ def __init__(  # noqa: PLR0917
             setattr(self, k, v)
 
         # deprecated 0.44.0, convert to error in 0.47.0, remove 0.48.0
-        for k, v in (  # type: ignore[assignment]
+        for k, v in (
             ('n_verts', n_verts),
             ('n_strips', n_strips),
             ('n_faces', n_faces),
@@ -1850,7 +1844,7 @@ class UnstructuredGrid(PointGrid, UnstructuredGridFilters, _vtk.vtkUnstructuredG
             str,
             type[_UnstructuredGridWriterAlias],
         ]
-    ] = {  # type: ignore[assignment]
+    ] = {
         '.vtu': _vtk.vtkXMLUnstructuredGridWriter,
         '.vtk': _vtk.vtkUnstructuredGridWriter,
     }
@@ -1868,7 +1862,7 @@ def __init__(self, *args, deep: bool = False, **kwargs) -> None:
                 if deep:
                     self.deep_copy(args[0])
                 else:
-                    self.shallow_copy(args[0])  # type: ignore[arg-type]
+                    self.shallow_copy(args[0])
 
             elif isinstance(args[0], (str, Path)):
                 self._from_file(args[0], **kwargs)
@@ -2099,7 +2093,7 @@ def cells(self, cells) -> None:
 
     def _get_cells(self):
         cells = self.GetCells()
-        return _vtk.vtkCellArray() if cells is None else cells  # type: ignore[redundant-expr]
+        return _vtk.vtkCellArray() if cells is None else cells
 
     @property
     def faces(self) -> NumpyArray[int]:
@@ -2133,7 +2127,7 @@ def polyhedron_faces(self) -> NumpyArray[int]:
             polyhedron_faces = pyvista.convert_array(self.GetFaces())
 
             if polyhedron_faces is None:
-                return np.array([], dtype=int)  # type: ignore[unreachable]
+                return np.array([], dtype=int)
 
             cell_faces = []
             i = 0
@@ -2155,7 +2149,7 @@ def polyhedron_faces(self) -> NumpyArray[int]:
         else:
             faces = self.GetPolyhedronFaces()  # vtkCellArray
             if faces is None:
-                return np.array([], dtype=int)  # type: ignore[unreachable]
+                return np.array([], dtype=int)
             return convert_array(faces.GetData())
 
     @property
@@ -2190,7 +2184,7 @@ def polyhedron_face_locations(self) -> NumpyArray[int]:
             polyhedron_faces = pyvista.convert_array(self.GetFaces())
 
             if polyhedron_faces is None:
-                return np.array([], dtype=int)  # type: ignore[unreachable]
+                return np.array([], dtype=int)
 
             i, face_counts = 0, []
 
@@ -2218,7 +2212,7 @@ def polyhedron_face_locations(self) -> NumpyArray[int]:
         else:
             faces = self.GetPolyhedronFaceLocations()  # vtkCellArray
             if faces is None:
-                return np.array([], dtype=int)  # type: ignore[unreachable]
+                return np.array([], dtype=int)
             return convert_array(faces.GetData())
 
     @property
@@ -2578,7 +2572,7 @@ class StructuredGrid(PointGrid, StructuredGridFilters, _vtk.vtkStructuredGrid):
 
     _WRITERS: ClassVar[
         dict[str, type[_vtk.vtkStructuredGridWriter | _vtk.vtkXMLStructuredGridWriter]]
-    ] = {'.vtk': _vtk.vtkStructuredGridWriter, '.vts': _vtk.vtkXMLStructuredGridWriter}  # type: ignore[assignment]
+    ] = {'.vtk': _vtk.vtkStructuredGridWriter, '.vts': _vtk.vtkXMLStructuredGridWriter}
 
     def __init__(self, uinput=None, y=None, z=None, *args, deep: bool = False, **kwargs) -> None:
         """Initialize the structured grid."""
@@ -2592,7 +2586,7 @@ def __init__(self, uinput=None, y=None, z=None, *args, deep: bool = False, **kwa
             if deep:
                 self.deep_copy(uinput)
             else:
-                self.shallow_copy(uinput)  # type: ignore[arg-type]
+                self.shallow_copy(uinput)
         elif isinstance(uinput, (str, Path)):
             self._from_file(uinput, **kwargs)
         elif (
@@ -2602,7 +2596,7 @@ def __init__(self, uinput=None, y=None, z=None, *args, deep: bool = False, **kwa
         ):
             self._from_arrays(uinput, y, z, **kwargs)
         elif isinstance(uinput, np.ndarray) and y is None and z is None:
-            self.points = uinput  # type: ignore[assignment]
+            self.points = uinput
         elif uinput is None:
             # do nothing, initialize as empty structured grid
             pass
@@ -2774,7 +2768,7 @@ def __getitem__(self, key):
             return super().__getitem__(key)
 
         # convert slice to VOI specification - only "basic indexing" is supported
-        voi = []  # type: ignore[var-annotated]
+        voi = []
         rate = []
         if len(key) != 3:
             msg = 'Slices must have exactly 3 dimensions.'
@@ -2787,7 +2781,7 @@ def __getitem__(self, key):
                 start = stop = k
                 step = 1
             elif isinstance(k, slice):
-                start = k.start if k.start is not None else 0  # type: ignore[assignment]
+                start = k.start if k.start is not None else 0
                 stop = k.stop - 1 if k.stop is not None else self.dimensions[i]
                 step = k.step if k.step is not None else 1
             voi.extend((start, stop))
@@ -2847,7 +2841,7 @@ def hide_cells(self, ind, inplace: bool = False):  # noqa: FBT001, FBT002
         # have no effect
 
         # add but do not make active
-        self.cell_data.set_array(ghost_cells, _vtk.vtkDataSetAttributes.GhostArrayName())  # type: ignore[arg-type]
+        self.cell_data.set_array(ghost_cells, _vtk.vtkDataSetAttributes.GhostArrayName())
         return self
 
     def hide_points(self, ind: VectorLike[bool] | VectorLike[int]) -> None:
@@ -2884,7 +2878,7 @@ def hide_points(self, ind: VectorLike[bool] | VectorLike[int]) -> None:
         ghost_points[ind] = _vtk.vtkDataSetAttributes.HIDDENPOINT
 
         # add but do not make active
-        self.point_data.set_array(ghost_points, _vtk.vtkDataSetAttributes.GhostArrayName())  # type: ignore[arg-type]
+        self.point_data.set_array(ghost_points, _vtk.vtkDataSetAttributes.GhostArrayName())
 
     def cast_to_explicit_structured_grid(self) -> ExplicitStructuredGrid:
         """Cast to an explicit structured grid.
@@ -2924,7 +2918,7 @@ def cast_to_explicit_structured_grid(self) -> ExplicitStructuredGrid:
             for key in s1:
                 grid.cell_data.pop(key, None)
 
-        return grid  # type: ignore[return-value]
+        return grid
 
     def _reshape_point_array(self, array: NumpyArray[float]) -> NumpyArray[float]:
         """Reshape point data to a 3-D matrix."""
@@ -2998,7 +2992,7 @@ class ExplicitStructuredGrid(PointGrid, _vtk.vtkExplicitStructuredGrid):
             str,
             type[_vtk.vtkXMLUnstructuredGridWriter | _vtk.vtkUnstructuredGridWriter],
         ]
-    ] = {'.vtu': _vtk.vtkXMLUnstructuredGridWriter, '.vtk': _vtk.vtkUnstructuredGridWriter}  # type: ignore[assignment]
+    ] = {'.vtu': _vtk.vtkXMLUnstructuredGridWriter, '.vtk': _vtk.vtkUnstructuredGridWriter}
 
     def __init__(self, *args, deep: bool = False, **kwargs):  # noqa: ARG002
         """Initialize the explicit structured grid."""
@@ -3013,9 +3007,9 @@ def __init__(self, *args, deep: bool = False, **kwargs):  # noqa: ARG002
                 if deep:
                     self.deep_copy(arg0)
                 else:
-                    self.shallow_copy(arg0)  # type: ignore[arg-type]
+                    self.shallow_copy(arg0)
             elif isinstance(arg0, (_vtk.vtkStructuredGrid, _vtk.vtkUnstructuredGrid)):
-                grid = arg0.cast_to_explicit_structured_grid()  # type: ignore[union-attr]
+                grid = arg0.cast_to_explicit_structured_grid()
                 self.shallow_copy(grid)
             elif isinstance(arg0, (str, Path)):
                 grid = UnstructuredGrid(arg0)
@@ -3113,7 +3107,7 @@ def _from_cells_points(
             raise ValueError(msg)
 
         else:
-            n_cells = np.prod([n - 1 for n in dims])
+            n_cells = np.prod(np.array([n - 1 for n in dims]))
 
         if isinstance(cells, dict):
             celltypes = list(cells)
@@ -3133,7 +3127,7 @@ def _from_cells_points(
             msg = f'Expected cells to be length {9 * n_cells}'
             raise ValueError(msg)
 
-        self.SetDimensions(dims[0], dims[1], dims[2])  # type: ignore[arg-type]
+        self.SetDimensions(dims[0], dims[1], dims[2])
         self.SetCells(CellArray(cells))
         self.SetPoints(vtk_points(points))
 
@@ -3409,7 +3403,7 @@ def _dimensions(self) -> tuple[int, int, int]:
         # and reimplements `dimensions` to return, for example, the number of cells in the I, J and
         dims = np.reshape(self.GetExtent(), (3, 2))  # K directions.
         dims = np.diff(dims, axis=1)
-        dims = dims.flatten() + 1  # type: ignore[assignment]
+        dims = dims.flatten() + 1
         return int(dims[0]), int(dims[1]), int(dims[2])
 
     @property
@@ -3586,7 +3580,7 @@ def cell_coords(
         else:
             if isinstance(coords[0], np.ndarray):
                 return np.stack(coords, axis=1)
-            return np.asanyarray(coords)  # type: ignore[unreachable]
+            return np.asanyarray(coords)
 
     def neighbors(self, ind: int | VectorLike[int], rel: str = 'connectivity') -> list[int]:
         """Return the indices of neighboring cells.
@@ -3642,7 +3636,7 @@ def connectivity(ind):
                     [(0, 0, +1), (4, 5, 6, 7), (0, 1, 2, 3)],
                 ]
                 for f in faces:
-                    coords = np.sum([cell_coords, f[0]], axis=0)  # type: ignore[arg-type]
+                    coords = np.sum([cell_coords, f[0]], axis=0)
                     ind = self.cell_id(coords)
                     if ind:
                         points = self.get_cell(ind).points
@@ -3658,7 +3652,7 @@ def topological(ind):
             cell_coords = self.cell_coords(ind)
             cell_neighbors = [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)]
             for n in cell_neighbors:
-                coords = np.sum([cell_coords, n], axis=0)  # type: ignore[arg-type]
+                coords = np.sum([cell_coords, n], axis=0)
                 ind = self.cell_id(coords)
                 if ind:
                     indices.append(ind)
@@ -3670,7 +3664,7 @@ def geometric(ind):
             cell_points = self.get_cell(ind).points
             if cell_points.shape[0] == 8:
                 for k in [-1, 1]:
-                    coords = np.sum([cell_coords, (0, 0, k)], axis=0)  # type: ignore[arg-type]
+                    coords = np.sum([cell_coords, (0, 0, k)], axis=0)
                     ind = self.cell_id(coords)
                     if ind:
                         indices.append(ind)
@@ -3687,7 +3681,7 @@ def geometric(ind):
                     cell_z = cell_z.reshape((2, 2))
                     cell_zmin = cell_z.min(axis=1)
                     cell_zmax = cell_z.max(axis=1)
-                    coords = np.sum([cell_coords, f[0]], axis=0)  # type: ignore[arg-type]
+                    coords = np.sum([cell_coords, f[0]], axis=0)
                     for k in range(nk):
                         coords[2] = k
                         ind = self.cell_id(coords)
@@ -3817,9 +3811,9 @@ def compute_connections(self, inplace: bool = False):  # noqa: FBT001, FBT002
             else:
                 grid = self.compute_connectivity(inplace=False)
                 array = grid.cell_data['ConnectivityFlags']
-            array = array.reshape((-1, 1))  # type: ignore[assignment]
-            array = array.astype(np.uint8)  # type: ignore[assignment]
-            array = np.unpackbits(array, axis=1)  # type: ignore[assignment]
+            array = array.reshape((-1, 1))
+            array = array.astype(np.uint8)
+            array = np.unpackbits(array, axis=1)
             array = array.sum(axis=1)
             self.cell_data['number_of_connections'] = array
             return self
---FILE---
@@ -4200,7 +4200,14 @@ def __init__(
         frame_width: float | None = None,
         shrink_factor: float | None = None,
         explode_factor: float | None = None,
-        names: Sequence[str] = ('+X', '-X', '+Y', '-Y', '+Z', '-Z'),
+        names: list[str] | tuple[str, str, str] | tuple[str, str, str, str, str, str] = (
+            '+X',
+            '-X',
+            '+Y',
+            '-Y',
+            '+Z',
+            '-Z',
+        ),
         point_dtype: str = 'float32',
     ) -> None:
         # Init CubeSource
---FILE---
@@ -6,7 +6,6 @@
 from abc import abstractmethod
 from dataclasses import dataclass
 import enum
-from functools import wraps
 import importlib
 import os
 from pathlib import Path
@@ -2612,7 +2611,6 @@ def __init__(self, path):
 
         super().__init__(path)
 
-    @wraps(BaseReader.read)
     def read(self) -> Any:
         """Wrap the base reader to handle the vtk 9.1 --> 9.2 change."""
         try:
---FILE---
@@ -270,7 +270,7 @@ def plot_wave(fps=30, frequency=1, wavetime=3, notebook=None):  # noqa: PLR0917
     # Start a plotter object and set the scalars to the Z height
     plotter = pyvista.Plotter(notebook=notebook)
     plotter.add_mesh(mesh, scalars='Height', show_scalar_bar=False, smooth_shading=True)
-    plotter.camera_position = cpos
+    plotter.camera_position = cpos  # type: ignore[assignment]
     plotter.show(
         title='Wave Example',
         window_size=[800, 600],
@@ -432,7 +432,7 @@ def plot_beam(notebook=None):
         rng=[-d.max(), d.max()],
         cmap=cmap,  # type: ignore[arg-type]
     )
-    plotter.camera_position = cpos
+    plotter.camera_position = cpos  # type: ignore[assignment]
     plotter.add_text('Static Beam Example')
     plotter.show()
 
@@ -495,8 +495,8 @@ def plot_datasets(dataset_type=None):
     # structured grid
     ang = np.linspace(0, np.pi / 2, 10)
     r = np.linspace(6, 10, 8)
-    z = [0]
-    ang, r, z = np.meshgrid(ang, r, z)
+    z_vals = [0]
+    ang, r, z = np.meshgrid(ang, r, z_vals)
 
     x = r * np.sin(ang)
     y = r * np.cos(ang)
---FILE---
@@ -120,7 +120,9 @@ def logo_letters(merge=False, depth=0.3):  # noqa: FBT002
         the keys are the letters and the values are the respective meshes.
 
     """
-    mesh_letters = pyvista.PolyData() if merge else {}
+    mesh_letters: pyvista.PolyData | dict[str, pyvista.PolyData] = (
+        pyvista.PolyData() if merge else {}
+    )
 
     # spacing between letters
     space_factor = 0.9
---FILE---
@@ -2237,9 +2237,6 @@ def download_frog(load=True):  # noqa: FBT002
         :ref:`Frog Dataset <frog_dataset>`
             See this dataset in the Dataset Gallery for more info.
 
-        :ref:`Frog Tissue Dataset <frog_tissue_dataset>`
-            Segmentation labels associated with this dataset.
-
         :ref:`medical_dataset_gallery`
             Browse other medical datasets.
 
---FILE---
@@ -17,7 +17,7 @@ def _download_dataset_texture(
     if texture:
         from pyvista.plotting.texture import Texture  # noqa: PLC0415
 
-        return Texture(dataset)  # type: ignore[abstract]
+        return Texture(dataset)
     return dataset
 
 
@@ -42,15 +42,15 @@ def _sphere_with_texture_map(radius=1.0, lat_resolution=50, lon_resolution=100):
 
     """
     # https://github.com/pyvista/pyvista/pull/2994#issuecomment-1200520035
-    theta, phi = np.mgrid[0 : np.pi : lat_resolution * 1j, 0 : 2 * np.pi : lon_resolution * 1j]  # type: ignore[misc]
+    theta, phi = np.mgrid[0 : np.pi : lat_resolution * 1j, 0 : 2 * np.pi : lon_resolution * 1j]
     x = radius * np.sin(theta) * np.cos(phi)
     y = radius * np.sin(theta) * np.sin(phi)
     z = radius * np.cos(theta)
     sphere = pyvista.StructuredGrid(x, y, z)
     texture_coords = np.empty((sphere.n_points, 2))
     texture_coords[:, 0] = phi.ravel('F') / phi.max()
     texture_coords[:, 1] = theta[::-1, :].ravel('F') / theta.max()
-    sphere.active_texture_coordinates = texture_coords  # type: ignore[assignment]
+    sphere.active_texture_coordinates = texture_coords
     return sphere.extract_surface(pass_pointid=False, pass_cellid=False)
 
 
@@ -471,7 +471,7 @@ def load_saturn_rings(inner=0.25, outer=0.5, c_res=6):  # pragma: no cover
     radius = np.sqrt(disc.points[:, 0] ** 2 + disc.points[:, 1] ** 2)
     texture_coordinates[:, 0] = (radius - inner) / (outer - inner)
     texture_coordinates[:, 1] = 0.0
-    disc.active_texture_coordinates = texture_coordinates  # type: ignore[assignment]
+    disc.active_texture_coordinates = texture_coordinates
     return disc
 
 
---FILE---
@@ -304,7 +304,7 @@ def style(self, new_style: str):
         if new_style == 'wireframe':
             self.SetRepresentationToWireframe()
             if not self._color_set:
-                self.color = self._theme.outline_color  # type: ignore[union-attr] # type: ignore[attr-defined]
+                self.color = self._theme.outline_color
         elif new_style == 'points':
             self.SetRepresentationToPoints()
         elif new_style == 'surface':
@@ -354,8 +354,8 @@ def color(self) -> Color:  # numpydoc ignore=RT01
     @color.setter
     def color(self, value):
         self._color_set = value is not None
-        rgb_color = Color(value, default_color=self._theme.color)  # type: ignore[union-attr]
-        self.SetColor(rgb_color.float_rgb)  # type: ignore[call-overload]
+        rgb_color = Color(value, default_color=self._theme.color)
+        self.SetColor(rgb_color.float_rgb)
 
     @property
     def edge_color(self) -> Color:  # numpydoc ignore=RT01
@@ -387,7 +387,7 @@ def edge_color(self) -> Color:  # numpydoc ignore=RT01
 
     @edge_color.setter
     def edge_color(self, value):
-        rgb_color = Color(value, default_color=self._theme.edge_color)  # type: ignore[union-attr]
+        rgb_color = Color(value, default_color=self._theme.edge_color)
         self.SetEdgeColor(rgb_color.float_rgb)
 
     @property
@@ -527,7 +527,7 @@ def lighting(self) -> bool:  # numpydoc ignore=RT01
     @lighting.setter
     def lighting(self, value: bool | None):
         if value is None:
-            value = self._theme.lighting  # type: ignore[union-attr]
+            value = self._theme.lighting
         self.SetLighting(value)
 
     @property
@@ -827,7 +827,7 @@ def interpolation(self, value: str | int | InterpolationType):
         if value == InterpolationType.PBR:
             self.SetInterpolationToPBR()
         else:
-            self.SetInterpolation(value)  # type: ignore[arg-type]
+            self.SetInterpolation(value)
 
     @property
     def render_points_as_spheres(self) -> bool:  # numpydoc ignore=RT01
@@ -1238,7 +1238,7 @@ def plot(self, **kwargs) -> None:
             cubemap = examples.download_sky_box_cube_map()
             pl.set_environment_texture(cubemap)
 
-        pl.camera_position = 'xy'  # type: ignore[assignment]
+        pl.camera_position = 'xy'
         pl.show(before_close_callback=before_close_callback)
 
     def copy(self) -> Property:
---FILE---
@@ -160,11 +160,11 @@ def _get_tuple(actor_or_actors):
 
         self.position = position
         self.orientation = orientation
-        self.scale = scale
+        self.scale = scale  # type: ignore[assignment]
         self.origin = origin
         self.user_matrix = user_matrix
 
-        self._name = name
+        self._name = name or ''
 
     @property
     def parts(self):
@@ -183,7 +183,7 @@ def _post_set_update(self):
             if isinstance(part, (Prop3D, _Prop3DMixin)) and not np.array_equal(
                 part.user_matrix, new_matrix
             ):
-                part.user_matrix = new_matrix  # type: ignore[misc]
+                part.user_matrix = new_matrix
 
     def _get_bounds(self) -> BoundsTuple:  # numpydoc ignore=RT01
         return BoundsTuple(*self.GetBounds())
@@ -482,7 +482,7 @@ def __init__(
 
         _XYZAssembly.__init__(
             self,
-            xyz_actors=tuple(zip(self._shaft_actors, self._tip_actors)),  # type: ignore[arg-type]
+            xyz_actors=tuple(zip(self._shaft_actors, self._tip_actors)),
             xyz_label_actors=self._label_actors,
             x_label=x_label,
             y_label=y_label,
@@ -693,7 +693,7 @@ def x_color(self) -> tuple[Color, Color]:  # numpydoc ignore=RT01
 
     @x_color.setter
     def x_color(self, color: ColorLike | Sequence[ColorLike]):
-        self.set_actor_prop('color', color, axis=_AxisEnum.x.value)  # type: ignore[arg-type]
+        self.set_actor_prop('color', color, axis=_AxisEnum.x.value)
 
     @property
     def y_color(self) -> tuple[Color, Color]:  # numpydoc ignore=RT01
@@ -702,7 +702,7 @@ def y_color(self) -> tuple[Color, Color]:  # numpydoc ignore=RT01
 
     @y_color.setter
     def y_color(self, color: ColorLike | Sequence[ColorLike]):
-        self.set_actor_prop('color', color, axis=_AxisEnum.y.value)  # type: ignore[arg-type]
+        self.set_actor_prop('color', color, axis=_AxisEnum.y.value)
 
     @property
     def z_color(self) -> tuple[Color, Color]:  # numpydoc ignore=RT01
@@ -711,7 +711,7 @@ def z_color(self) -> tuple[Color, Color]:  # numpydoc ignore=RT01
 
     @z_color.setter
     def z_color(self, color: ColorLike | Sequence[ColorLike]):
-        self.set_actor_prop('color', color, axis=_AxisEnum.z.value)  # type: ignore[arg-type]
+        self.set_actor_prop('color', color, axis=_AxisEnum.z.value)
 
     @_deprecate_positional_args(allowed=['name', 'value'])
     def set_actor_prop(  # noqa: PLR0917
@@ -859,7 +859,7 @@ def set_actor_prop(  # noqa: PLR0917
                 n_values = 3
             else:
                 n_values = 1
-            values = _validate_color_sequence(value, n_values)  # type: ignore[arg-type]
+            values = _validate_color_sequence(value, n_values)
         elif isinstance(value, Sequence) and not isinstance(value, str):
             # Number sequence
             values = value
@@ -1129,8 +1129,8 @@ def __init__(
 
         _XYZAssembly.__init__(
             self,
-            xyz_actors=tuple(zip(self._shaft_actors, self._tip_actors)),  # type: ignore[arg-type]
-            xyz_label_actors=tuple(zip(self._label_actors, self._label_actors_symmetric)),  # type: ignore[arg-type]
+            xyz_actors=tuple(zip(self._shaft_actors, self._tip_actors)),
+            xyz_label_actors=tuple(zip(self._label_actors, self._label_actors_symmetric)),
             x_label=x_label,
             y_label=y_label,
             z_label=z_label,
@@ -1151,7 +1151,7 @@ def __init__(
         )
         self._set_default_label_props()
 
-    @property  # type: ignore[override]
+    @property
     def labels(self) -> tuple[str, str, str, str, str, str]:  # numpydoc ignore=RT01
         """Return or set the axes labels.
 
@@ -1216,7 +1216,7 @@ def _set_axis_label(self, axis: _AxisEnum, label: str | list[str] | tuple[str, s
         self._label_actors[axis].input = label_plus
         self._label_actors_symmetric[axis].input = label_minus
 
-    @property  # type: ignore[override]
+    @property
     def x_label(self) -> tuple[str, str]:  # numpydoc ignore=RT01
         """Return or set the labels for the positive and negative x-axis.
 
@@ -1248,7 +1248,7 @@ def x_label(self) -> tuple[str, str]:  # numpydoc ignore=RT01
     def x_label(self, label: str | list[str] | tuple[str, str]):
         self._set_axis_label(_AxisEnum.x, label)
 
-    @property  # type: ignore[override]
+    @property
     def y_label(self) -> tuple[str, str]:  # numpydoc ignore=RT01
         """Return or set the labels for the positive and negative y-axis.
 
@@ -1280,7 +1280,7 @@ def y_label(self) -> tuple[str, str]:  # numpydoc ignore=RT01
     def y_label(self, label: str | list[str] | tuple[str, str]):
         self._set_axis_label(_AxisEnum.y, label)
 
-    @property  # type: ignore[override]
+    @property
     def z_label(self) -> tuple[str, str]:  # numpydoc ignore=RT01
         """Return or set the labels for the positive and negative z-axis.
 
@@ -1583,7 +1583,7 @@ def __init__(
             name=name,
         )
 
-        self.opacity = opacity
+        self.opacity = opacity  # type: ignore[assignment]
         self.label_mode = label_mode
         self.label_offset = label_offset
         self.label_edge = label_edge
---FILE---
@@ -51,7 +51,7 @@ def __new__(
 
     def __array_finalize__(self, obj):
         """Finalize array (associate with parent metadata)."""
-        _vtk.VTKArray.__array_finalize__(self, obj)  # type: ignore[arg-type]
+        _vtk.VTKArray.__array_finalize__(self, obj)
         if np.shares_memory(self, obj):
             self.table = getattr(obj, 'table', None)
             self.VTKObject = getattr(obj, 'VTKObject', None)
@@ -549,7 +549,7 @@ def nan_opacity(self):  # numpydoc ignore=RT01
 
         """
         color = self.nan_color
-        return color.opacity  # type: ignore[union-attr]
+        return color.opacity
 
     @nan_opacity.setter
     def nan_opacity(self, value):
@@ -674,7 +674,7 @@ def above_range_opacity(self):  # numpydoc ignore=RT01
 
         """
         color = self.above_range_color
-        return color.opacity  # type: ignore[union-attr]
+        return color.opacity
 
     @above_range_opacity.setter
     def above_range_opacity(self, value):
@@ -738,7 +738,7 @@ def below_range_opacity(self):  # numpydoc ignore=RT01
 
         """
         color = self.below_range_color
-        return color.opacity  # type: ignore[union-attr]
+        return color.opacity
 
     @below_range_opacity.setter
     def below_range_opacity(self, value):
@@ -789,7 +789,7 @@ def apply_cmap(
         if flip:
             values = values[::-1]
 
-        self.values = values  # type: ignore[assignment]
+        self.values = values
         self._values_manual = False
 
         # reapply the opacity
@@ -958,9 +958,9 @@ def annotations(self) -> dict[float, str]:  # numpydoc ignore=RT01
         """
         vtk_values = self.GetAnnotatedValues()
         if vtk_values is None:
-            return {}  # type: ignore[unreachable]
+            return {}
         n_items = vtk_values.GetSize()
-        keys = [vtk_values.GetValue(ii).ToFloat() for ii in range(n_items)]  # type: ignore[attr-defined]
+        keys = [vtk_values.GetValue(ii).ToFloat() for ii in range(n_items)]
 
         vtk_str = self.GetAnnotations()
         values = [str(vtk_str.GetValue(ii)) for ii in range(n_items)]
@@ -971,7 +971,7 @@ def annotations(self, values: dict[float, str] | None):
         self.ResetAnnotations()
         if values is not None:
             for val, anno in values.items():
-                self.SetAnnotation(float(val), str(anno))  # type: ignore[call-overload]
+                self.SetAnnotation(float(val), str(anno))
 
     @property
     def _lookup_type(self) -> str:
---FILE---
@@ -3605,7 +3605,7 @@ def add_mesh(  # noqa: PLR0917
         if style == 'points_gaussian':
             self.mapper = PointGaussianMapper(theme=self.theme, emissive=emissive)
         else:
-            self.mapper = DataSetMapper(theme=self.theme)
+            self.mapper = DataSetMapper(theme=self.theme)  # type: ignore[assignment]
 
         if render_lines_as_tubes and show_edges:
             warnings.warn(
@@ -4543,7 +4543,7 @@ def add_volume(  # noqa: PLR0917
                 f'{", ".join(mappers_lookup.keys())}'
             )
             raise TypeError(msg)
-        self.mapper = mappers_lookup[mapper](theme=self._theme)
+        self.mapper = mappers_lookup[mapper](theme=self._theme)  # type: ignore[assignment]
 
         # Set scalars range
         min_, max_ = None, None
@@ -4790,7 +4790,7 @@ def clear(self) -> None:
         self.renderers.clear()
         self.scalar_bars.clear()
         self.mesh = None
-        self.mapper = None
+        self.mapper = None  # type: ignore[assignment]
 
     def link_views(self, views: int | Iterable[int] | None = 0) -> None:
         """Link the views' cameras.
@@ -5016,7 +5016,6 @@ def update_scalars(self, scalars, mesh=None, render: bool = True) -> None:  # no
         if render:
             self.render()
 
-    @_deprecate_positional_args(allowed=['points'])
     def _clear_ren_win(self) -> None:
         """Clear the render window."""
         # Not using `render_window` property here to enforce clean up
@@ -5044,7 +5043,7 @@ def close(self) -> None:
         # reset scalar bars
         self.scalar_bars.clear()
         self.mesh = None
-        self.mapper = None
+        self.mapper = None  # type: ignore[assignment]
 
         # grab the display id before clearing the window
         # this is an experimental feature
@@ -5082,8 +5081,8 @@ def deep_clean(self) -> None:
         if hasattr(self, 'renderers'):
             self.renderers.deep_clean()
         self.mesh = None
-        self.mapper = None
-        self.volume = None
+        self.mapper = None  # type: ignore[assignment]
+        self.volume = None  # type: ignore[assignment]
         self.text: pyvista.CornerAnnotation | Text | None = None
 
     @_deprecate_positional_args(allowed=['text'])
@@ -6926,7 +6925,7 @@ def __init__(  # noqa: PLR0917
             interactor = None
 
         # Add ren win and interactor
-        self.iren = RenderWindowInteractor(self, light_follow_camera=False, interactor=interactor)
+        self.iren = RenderWindowInteractor(self, light_follow_camera=False, interactor=interactor)  # type: ignore[assignment]
         self.iren.set_render_window(self.render_window)  # type: ignore[attr-defined]
         self.reset_key_events()
         self.enable_trackball_style()  # type: ignore[call-arg] # internally calls update_style()
@@ -7178,7 +7177,7 @@ def fun(plotter):
             self.render_window.SetSize(window_size[0], window_size[1])
 
         # reset unless camera for the first render unless camera is set
-        self.camera_position = cpos
+        self.camera_position = cpos  # type: ignore[assignment]
         self._on_first_render_request()
 
         # handle plotter notebook
---FILE---
@@ -71,7 +71,7 @@ def scale(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
 
     @scale.setter
     def scale(self, value: float | VectorLike[float]) -> None:
-        self.SetScale(value)  # type: ignore[arg-type]
+        self.SetScale(value)
 
     @property
     def position(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
@@ -96,7 +96,7 @@ def position(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
 
     @position.setter
     def position(self, value: VectorLike[float]) -> None:
-        self.SetPosition(value)  # type: ignore[call-overload]
+        self.SetPosition(value)
 
     def rotate_x(self, angle: float) -> None:
         """Rotate the entity about the x-axis.
@@ -268,7 +268,7 @@ def orientation(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
 
     @orientation.setter
     def orientation(self, value: VectorLike[float]) -> None:
-        self.SetOrientation(value)  # type: ignore[call-overload]
+        self.SetOrientation(value)
 
     @property
     def origin(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
@@ -283,7 +283,7 @@ def origin(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
 
     @origin.setter
     def origin(self, value: VectorLike[float]) -> None:
-        self.SetOrigin(value)  # type: ignore[arg-type]
+        self.SetOrigin(value)
 
     @property
     def bounds(self) -> BoundsTuple:  # numpydoc ignore=RT01
@@ -507,7 +507,7 @@ def rotation_from(self, rotation: RotationLike) -> None:
         (0.0, -180.0, -89.99999999999999)
 
         """
-        self.orientation = _rotation_matrix_as_orientation(rotation)  # type: ignore[arg-type]
+        self.orientation = _rotation_matrix_as_orientation(rotation)
 
 
 def _rotation_matrix_as_orientation(
@@ -578,63 +578,63 @@ def __init__(self) -> None:
         self._prop3d = Actor()
 
     @property
-    @wraps(Prop3D.scale.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.scale.fget)
     def scale(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.scale."""
         return self._prop3d.scale
 
     @scale.setter
-    @wraps(Prop3D.scale.fset)  # type: ignore[attr-defined]
+    @wraps(Prop3D.scale.fset)
     def scale(self, scale: VectorLike[float]) -> None:
-        self._prop3d.scale = scale  # type: ignore[assignment]
+        self._prop3d.scale = scale
         self._post_set_update()
 
     @property
-    @wraps(Prop3D.position.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.position.fget)
     def position(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.position."""
         return self._prop3d.position
 
     @position.setter
-    @wraps(Prop3D.position.fset)  # type: ignore[attr-defined]
+    @wraps(Prop3D.position.fset)
     def position(self, position: VectorLike[float]) -> None:
-        self._prop3d.position = position  # type: ignore[assignment]
+        self._prop3d.position = position
         self._post_set_update()
 
     @property
-    @wraps(Prop3D.orientation.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.orientation.fget)
     def orientation(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.orientation."""
         return self._prop3d.orientation
 
     @orientation.setter
-    @wraps(Prop3D.orientation.fset)  # type: ignore[attr-defined]
+    @wraps(Prop3D.orientation.fset)
     def orientation(self, orientation: VectorLike[float]) -> None:
-        self._prop3d.orientation = orientation  # type: ignore[assignment]
+        self._prop3d.orientation = orientation
         self._post_set_update()
 
     @property
-    @wraps(Prop3D.origin.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.origin.fget)
     def origin(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.origin."""
         return self._prop3d.origin
 
     @origin.setter
-    @wraps(Prop3D.origin.fset)  # type: ignore[attr-defined]
+    @wraps(Prop3D.origin.fset)
     def origin(self, origin: VectorLike[float]) -> None:
-        self._prop3d.origin = origin  # type: ignore[assignment]
+        self._prop3d.origin = origin
         self._post_set_update()
 
     @property
-    @wraps(Prop3D.user_matrix.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.user_matrix.fget)
     def user_matrix(self) -> NumpyArray[float]:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.user_matrix."""
         return self._prop3d.user_matrix
 
     @user_matrix.setter
-    @wraps(Prop3D.user_matrix.fset)  # type: ignore[attr-defined]
+    @wraps(Prop3D.user_matrix.fset)
     def user_matrix(self, matrix: TransformLike) -> None:
-        self._prop3d.user_matrix = matrix  # type: ignore[assignment]
+        self._prop3d.user_matrix = matrix
         self._post_set_update()
 
     @property
@@ -657,13 +657,13 @@ def _get_bounds(self) -> BoundsTuple:
         """Return the object's 3D bounds."""
 
     @property
-    @wraps(Prop3D.bounds.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.bounds.fget)
     def bounds(self) -> BoundsTuple:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.bounds`."""
         return BoundsTuple(*self._get_bounds())
 
     @property
-    @wraps(Prop3D.center.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.center.fget)
     def center(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.center."""
         bnds = self.bounds
@@ -674,7 +674,7 @@ def center(self) -> tuple[float, float, float]:  # numpydoc ignore=RT01
         )
 
     @property
-    @wraps(Prop3D.length.fget)  # type: ignore[attr-defined]
+    @wraps(Prop3D.length.fget)
     def length(self) -> float:  # numpydoc ignore=RT01
         """Wrap :class:`pyvista.Prop3D.length."""
         bnds = self.bounds
---FILE---
@@ -107,7 +107,7 @@ def __init__(  # noqa: PLR0917
         # Map of observers to events
         self._observers = {}
         self._key_press_event_callbacks = defaultdict(list)
-        self._click_event_callbacks = {  # type: ignore[var-annotated]
+        self._click_event_callbacks = {
             event: {(double, v): [] for double in (False, True) for v in (False, True)}
             for event in ('LeftButtonPressEvent', 'RightButtonPressEvent')
         }
@@ -373,7 +373,7 @@ def _click_event(self, _obj, event):
         double = dp < self._MAX_CLICK_DELTA and dt < self._MAX_CLICK_DELAY
         # Reset click time in case of a double click, otherwise a subsequent third click
         # is considered to be a double click as well.
-        self._click_time = 0 if double else t  # type: ignore[assignment]
+        self._click_time = 0 if double else t
 
         for callback in self._click_event_callbacks[event][double, False]:
             callback(self._plotter.pick_click_position())
@@ -527,7 +527,7 @@ def _toggle_chart_interaction(self, mouse_pos):
         # Loop over all renderers to see whether any charts need to be made interactive
         interactive_scene = None
         for renderer in self._plotter.renderers:
-            if interactive_scene is None and renderer.IsInViewport(*mouse_pos):  # type: ignore[misc]
+            if interactive_scene is None and renderer.IsInViewport(*mouse_pos):
                 # No interactive charts yet and mouse is within this renderer's viewport,
                 # so collect all charts indicated by the mouse (typically only one, except
                 # when there are overlapping charts).
@@ -576,8 +576,8 @@ def _set_context_style(self, scene):
         self._context_style.SetScene(scene)
         if scene is None and self._style == 'Context':
             # Switch back to previous interactor style
-            self._style = self._prev_style  # type: ignore[has-type]
-            self.style = self._prev_style_class  # type: ignore[has-type]
+            self._style = self._prev_style
+            self.style = self._prev_style_class
             self._prev_style = None
             self._prev_style_class = None
         elif scene is not None and self._style != 'Context':
@@ -1117,12 +1117,12 @@ def pan_on_shift_callback(_obj, event):  # pragma: no cover
                 """Trigger left mouse panning if shift is pressed."""
                 if event == 'LeftButtonPressEvent':
                     if self.interactor.GetShiftKey():
-                        self.style.StartPan()  # type: ignore[union-attr]
-                    self.style.OnLeftButtonDown()  # type: ignore[union-attr]
+                        self.style.StartPan()
+                    self.style.OnLeftButtonDown()
                 elif event == 'LeftButtonReleaseEvent':
                     # always stop panning on release
-                    self.style.EndPan()  # type: ignore[union-attr]
-                    self.style.OnLeftButtonUp()  # type: ignore[union-attr]
+                    self.style.EndPan()
+                    self.style.OnLeftButtonUp()
 
             callback = partial(try_callback, pan_on_shift_callback)
 
@@ -1587,7 +1587,7 @@ def close(self):
 
         self.terminate_app()
         self.interactor = None
-        self._click_event_callbacks = None  # type: ignore[assignment]
+        self._click_event_callbacks = None
         self._timer_event = None
 
 
@@ -1609,11 +1609,11 @@ def __init__(self, render_window_interactor: RenderWindowInteractor):
         # Ignore typing.
         self._observers = []
         self._observers.append(
-            self.AddObserver('LeftButtonPressEvent', partial(try_callback, self._press)),  # type: ignore[arg-type]
+            self.AddObserver('LeftButtonPressEvent', partial(try_callback, self._press)),
         )
         self._observers.append(
             self.AddObserver(
-                'LeftButtonReleaseEvent',  # type: ignore[arg-type]
+                'LeftButtonReleaseEvent',
                 partial(try_callback, self._release),
             ),
         )
@@ -1623,17 +1623,17 @@ def _press(self, *_):
         # others
         self.OnLeftButtonDown()
         parent = self._parent()
-        if len(parent._plotter.renderers) > 1:  # type: ignore[union-attr]
-            click_pos = parent.get_event_position()  # type: ignore[union-attr]
-            for renderer in parent._plotter.renderers:  # type: ignore[union-attr]
+        if len(parent._plotter.renderers) > 1:
+            click_pos = parent.get_event_position()
+            for renderer in parent._plotter.renderers:
                 interact = renderer.IsInViewport(*click_pos)
                 renderer.SetInteractive(interact)
 
     def _release(self, *_):
         self.OnLeftButtonUp()
         parent = self._parent()
-        if len(parent._plotter.renderers) > 1:  # type: ignore[union-attr]
-            for renderer in parent._plotter.renderers:  # type: ignore[union-attr]
+        if len(parent._plotter.renderers) > 1:
+            for renderer in parent._plotter.renderers:
                 renderer.SetInteractive(True)
 
     def add_observer(self, event, callback):
---FILE---
@@ -150,7 +150,7 @@ def normalize(poly):
         return norm_poly
 
     if face is None or face == 'none':
-        legendface = pyvista.PolyData([0.0, 0.0, 0.0], faces=np.empty(0, dtype=int))  # type: ignore[arg-type]
+        legendface = pyvista.PolyData([0.0, 0.0, 0.0], faces=np.empty(0, dtype=int))
     elif face in ['-', 'line']:
         legendface = pyvista.Rectangle().scale((1, 0.2, 1))
     elif face in ['^', 'triangle']:
@@ -179,7 +179,7 @@ def normalize(poly):
     # This is needed for asymmetric shapes (like a line) because otherwise the legend actor
     # will do its own scaling and skew the shape
     rect = normalize(pyvista.Rectangle())
-    legendface.points = np.append(legendface.points, rect.points, axis=0)  # type: ignore[assignment]
+    legendface.points = np.append(legendface.points, rect.points, axis=0)
     return legendface
 
 
@@ -271,7 +271,7 @@ def __eq__(self, other):
             return self.to_list() == other.to_list()
         return self.to_list() == other
 
-    __hash__ = None  # type: ignore[assignment]  # https://github.com/pyvista/pyvista/pull/7671
+    __hash__ = None  # https://github.com/pyvista/pyvista/pull/7671
 
     @property
     def position(self):  # numpydoc ignore=RT01
@@ -515,7 +515,7 @@ def camera(self):  # numpydoc ignore=RT01
     @camera.setter
     def camera(self, source) -> None:
         self._camera = source
-        self.SetActiveCamera(self._camera)  # type: ignore[arg-type]
+        self.SetActiveCamera(self._camera)
         self.camera_position = CameraPosition(
             scale_point(source, source.position, invert=True),
             scale_point(source, source.focal_point, invert=True),
@@ -780,7 +780,7 @@ def add_border(self, color='white', width=2.0):
         lines = np.array([[2, 0, 1], [2, 1, 2], [2, 2, 3], [2, 3, 0]]).ravel()
 
         poly = pyvista.PolyData()
-        poly.points = points  # type: ignore[assignment]
+        poly.points = points
         poly.lines = lines
 
         coordinate = _vtk.vtkCoordinate()
@@ -810,14 +810,14 @@ def has_border(self) -> bool:  # numpydoc ignore=RT01
     def border_width(self):  # numpydoc ignore=RT01
         """Return the border width."""
         if self.has_border:
-            return self._border_actor.GetProperty().GetLineWidth()  # type: ignore[union-attr]
+            return self._border_actor.GetProperty().GetLineWidth()
         return 0
 
     @property
     def border_color(self):  # numpydoc ignore=RT01
         """Return the border color."""
         if self.has_border:
-            return Color(self._border_actor.GetProperty().GetColor())  # type: ignore[union-attr]
+            return Color(self._border_actor.GetProperty().GetColor())
         return None
 
     def add_chart(self, chart, *charts):
@@ -842,14 +842,14 @@ def add_chart(self, chart, *charts):
 
         """
         if _vtk.vtkRenderingContextOpenGL2 is None:  # pragma: no cover
-            from pyvista.core.errors import VTKVersionError  # type: ignore[unreachable]
+            from pyvista.core.errors import VTKVersionError
 
             msg = 'VTK is missing vtkRenderingContextOpenGL2. Try installing VTK v9.1.0 or newer.'
             raise VTKVersionError(msg)
         # lazy instantiation here to avoid creating the charts object unless needed.
         if self._charts is None:
             self._charts = Charts(self)
-            self.AddObserver('StartEvent', partial(try_callback, self._before_render_event))  # type: ignore[arg-type]
+            self.AddObserver('StartEvent', partial(try_callback, self._before_render_event))
         self._charts.add_chart(chart, *charts)
 
     @property
@@ -874,7 +874,7 @@ def get_charts(self):  # numpydoc ignore=RT01
            True
 
         """
-        return [*self._charts] if self.has_charts else []  # type: ignore[misc]
+        return [*self._charts] if self.has_charts else []
 
     @wraps(Charts.set_interaction)
     @_deprecate_positional_args(allowed=['interactive'])
@@ -884,12 +884,12 @@ def set_chart_interaction(  # numpydoc ignore=PR01,RT01
         toggle=False,  # noqa: FBT002
     ):
         """Wrap ``Charts.set_interaction``."""
-        return self._charts.set_interaction(interactive, toggle=toggle) if self.has_charts else []  # type: ignore[union-attr]
+        return self._charts.set_interaction(interactive, toggle=toggle) if self.has_charts else []
 
     @wraps(Charts.get_charts_by_pos)
     def _get_charts_by_pos(self, pos):
         """Wrap ``Charts.get_charts_by_pos``."""
-        return self._charts.get_charts_by_pos(pos) if self.has_charts else []  # type: ignore[union-attr]
+        return self._charts.get_charts_by_pos(pos) if self.has_charts else []
 
     def remove_chart(self, chart_or_index) -> None:
         """Remove a chart from this renderer.
@@ -2304,7 +2304,7 @@ def add_bounding_box(  # noqa: PLR0917
             self._bounding_box = _vtk.vtkOutlineCornerSource()
             self._bounding_box.SetCornerFactor(corner_factor)
         else:
-            self._bounding_box = _vtk.vtkCubeSource()  # type: ignore[assignment]
+            self._bounding_box = _vtk.vtkCubeSource()
         self._bounding_box.SetBounds(self.bounds)
         self._bounding_box.Update()
         _output: _vtk.vtkPolyData = self._bounding_box.GetOutput()
@@ -2618,7 +2618,7 @@ def lights(self):  # numpydoc ignore=RT01
          <Light (Camera Light) at 0x7f1dd8155f40>]
 
         """
-        return list(self.GetLights())  # type: ignore[call-overload]
+        return list(self.GetLights())
 
     def remove_all_lights(self) -> None:
         """Remove all lights from the renderer."""
@@ -3783,7 +3783,7 @@ def set_environment_texture(
 
             # Copy the texture
             # TODO: use Texture.copy() once support for cubemaps is added, see https://github.com/pyvista/pyvista/issues/7300
-            texture_copy = pyvista.Texture()  # type: ignore[abstract]
+            texture_copy = pyvista.Texture()
             texture_copy.cube_map = texture.cube_map
             texture_copy.SetMipmap(texture.GetMipmap())
             texture_copy.SetInterpolate(texture.GetInterpolate())
@@ -3818,7 +3818,7 @@ def remove_environment_texture(self) -> None:
         """
         self.UseImageBasedLightingOff()
         self.SetEnvironmentTexture(None)
-        self.SetBackgroundTexture(None)  # type: ignore[arg-type]
+        self.SetBackgroundTexture(None)
         self.Modified()
 
     def close(self) -> None:
@@ -3862,7 +3862,7 @@ def deep_clean(self, render=False) -> None:  # noqa: FBT002
         if hasattr(self, '_box_object'):
             self.remove_bounding_box(render=render)
         if hasattr(self, '_shadow_pass') and self._shadow_pass is not None:
-            self.disable_shadows()  # type: ignore[unreachable]
+            self.disable_shadows()
         try:
             if self._charts is not None:
                 self._charts.deep_clean()
@@ -3875,7 +3875,7 @@ def deep_clean(self, render=False) -> None:  # noqa: FBT002
         self.remove_legend(render=render)
         self.RemoveAllViewProps()
         self._camera = None
-        self._bounding_box = None  # type: ignore[assignment]
+        self._bounding_box = None
         self._marker_actor = None
         self._border_actor = None
         # remove reference to parent last
@@ -4366,7 +4366,7 @@ def add_ruler(  # noqa: PLR0917
 
         ruler.GetPositionCoordinate().SetCoordinateSystemToWorld()
         ruler.GetPosition2Coordinate().SetCoordinateSystemToWorld()
-        ruler.GetPositionCoordinate().SetReferenceCoordinate(None)  # type: ignore[arg-type]
+        ruler.GetPositionCoordinate().SetReferenceCoordinate(None)
         ruler.GetPositionCoordinate().SetValue(pointa[0], pointa[1], pointa[2])
         ruler.GetPosition2Coordinate().SetValue(pointb[0], pointb[1], pointb[2])
 
---FILE---
@@ -410,8 +410,8 @@ def __init__(
         self._name = name
 
         _Prop3DMixin.__init__(self)
-        self.relative_position = relative_position  # type: ignore[assignment]
-        self.position = position  # type: ignore[method-assign]
+        self.relative_position = relative_position
+        self.position = position
         self.size = size
 
     @property
---FILE---
@@ -155,8 +155,8 @@ class _ForceSlots(type):
     """Metaclass to force classes and subclasses to have __slots__."""
 
     @classmethod
-    def __prepare__(cls, name, bases, **kwargs):  # type: ignore[override]
-        super_prepared = super().__prepare__(cls, name, bases, **kwargs)  # type: ignore[arg-type, call-arg, misc]
+    def __prepare__(cls, name, bases, **kwargs):
+        super_prepared = super().__prepare__(cls, name, bases, **kwargs)
         super_prepared['__slots__'] = ()
         return super_prepared
 
@@ -212,7 +212,7 @@ def __eq__(self, other) -> bool:
 
         return True
 
-    __hash__ = None  # type: ignore[assignment]  # https://github.com/pyvista/pyvista/pull/7671
+    __hash__ = None  # https://github.com/pyvista/pyvista/pull/7671
 
     def __getitem__(self, key):
         """Get a value via a key.
@@ -232,7 +232,7 @@ def __setitem__(self, key, value):
     def _all__slots__(cls):
         """Get all slots including parent classes."""
         mro = cls.mro()
-        return tuple(chain.from_iterable(c.__slots__ for c in mro if c is not object))  # type: ignore[attr-defined]
+        return tuple(chain.from_iterable(c.__slots__ for c in mro if c is not object))
 
 
 class _LightingConfig(_ThemeConfig):
@@ -629,7 +629,7 @@ def line_width(self) -> float:  # numpydoc ignore=RT01
 
     @line_width.setter
     def line_width(self, line_width: float):
-        self._line_width = float(line_width)  # type: ignore[assignment]
+        self._line_width = float(line_width)
 
     @property
     def opacity(self) -> float:  # numpydoc ignore=RT01
@@ -676,7 +676,7 @@ def decimate(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.silhouette.decimate = 0.9
 
         """
-        return self._decimate  # type: ignore[return-value]
+        return self._decimate
 
     @decimate.setter
     def decimate(self, decimate: float | None):
@@ -731,7 +731,7 @@ def width(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.colorbar_horizontal.width = 0.2
 
         """
-        return self._width  # type: ignore[return-value]
+        return self._width
 
     @width.setter
     def width(self, width: float):
@@ -747,7 +747,7 @@ def height(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.colorbar_horizontal.height = 0.2
 
         """
-        return self._height  # type: ignore[return-value]
+        return self._height
 
     @height.setter
     def height(self, height: float):
@@ -763,7 +763,7 @@ def position_x(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.colorbar_horizontal.position_x = 0.2
 
         """
-        return self._position_x  # type: ignore[return-value]
+        return self._position_x
 
     @position_x.setter
     def position_x(self, position_x: float):
@@ -779,7 +779,7 @@ def position_y(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.colorbar_horizontal.position_y = 0.2
 
         """
-        return self._position_y  # type: ignore[return-value]
+        return self._position_y
 
     @position_y.setter
     def position_y(self, position_y: float):
@@ -1081,7 +1081,7 @@ def title_size(self) -> int:  # numpydoc ignore=RT01
         >>> pv.global_theme.font.title_size = 20
 
         """
-        return self._title_size  # type: ignore[return-value]
+        return self._title_size
 
     @title_size.setter
     def title_size(self, title_size: int | None):
@@ -1102,7 +1102,7 @@ def label_size(self) -> int:  # numpydoc ignore=RT01
         >>> pv.global_theme.font.label_size = 20
 
         """
-        return self._label_size  # type: ignore[return-value]
+        return self._label_size
 
     @label_size.setter
     def label_size(self, label_size: int | None):
@@ -1139,7 +1139,7 @@ def fmt(self) -> str:  # numpydoc ignore=RT01
         >>> pv.global_theme.font.fmt = '%.6e'
 
         """
-        return self._fmt  # type: ignore[return-value]
+        return self._fmt
 
     @fmt.setter
     def fmt(self, fmt: str):
@@ -1176,7 +1176,7 @@ def __init__(self):
     @property
     def name(self) -> str:  # numpydoc ignore=RT01
         """Return the name of the slider style configuration."""
-        return self._name  # type: ignore[return-value]
+        return self._name
 
     @name.setter
     def name(self, name: str):
@@ -1192,7 +1192,7 @@ def cap_width(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.cap_width = 0.02
 
         """
-        return self._cap_width  # type: ignore[return-value]
+        return self._cap_width
 
     @cap_width.setter
     def cap_width(self, cap_width: float):
@@ -1208,7 +1208,7 @@ def cap_length(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.cap_length = 0.01
 
         """
-        return self._cap_length  # type: ignore[return-value]
+        return self._cap_length
 
     @cap_length.setter
     def cap_length(self, cap_length: float):
@@ -1224,7 +1224,7 @@ def cap_opacity(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.cap_opacity = 1.0
 
         """
-        return self._cap_opacity  # type: ignore[return-value]
+        return self._cap_opacity
 
     @cap_opacity.setter
     def cap_opacity(self, cap_opacity: float):
@@ -1241,7 +1241,7 @@ def tube_color(self) -> Color:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.tube_color = 'black'
 
         """
-        return self._tube_color  # type: ignore[return-value]
+        return self._tube_color
 
     @tube_color.setter
     def tube_color(self, tube_color: ColorLike):
@@ -1257,7 +1257,7 @@ def tube_width(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.tube_width = 0.005
 
         """
-        return self._tube_width  # type: ignore[return-value]
+        return self._tube_width
 
     @tube_width.setter
     def tube_width(self, tube_width: float):
@@ -1273,7 +1273,7 @@ def slider_color(self) -> Color:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.slider_color = 'grey'
 
         """
-        return self._slider_color  # type: ignore[return-value]
+        return self._slider_color
 
     @slider_color.setter
     def slider_color(self, slider_color: ColorLike):
@@ -1289,7 +1289,7 @@ def slider_width(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.slider_width = 0.04
 
         """
-        return self._slider_width  # type: ignore[return-value]
+        return self._slider_width
 
     @slider_width.setter
     def slider_width(self, slider_width: float):
@@ -1305,7 +1305,7 @@ def slider_length(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.slider_styles.modern.slider_length = 0.02
 
         """
-        return self._slider_length  # type: ignore[return-value]
+        return self._slider_length
 
     @slider_length.setter
     def slider_length(self, slider_length: float):
@@ -1368,9 +1368,9 @@ def __init__(self):
         self._classic.name = 'classic'
         self._classic.slider_length = 0.02
         self._classic.slider_width = 0.04
-        self._classic.slider_color = 'gray'  # type: ignore[assignment]
+        self._classic.slider_color = 'gray'
         self._classic.tube_width = 0.005
-        self._classic.tube_color = 'white'  # type: ignore[assignment]
+        self._classic.tube_color = 'white'
         self._classic.cap_opacity = 1
         self._classic.cap_length = 0.01
         self._classic.cap_width = 0.02
@@ -1379,9 +1379,9 @@ def __init__(self):
         self._modern.name = 'modern'
         self._modern.slider_length = 0.02
         self._modern.slider_width = 0.04
-        self._modern.slider_color = (110, 113, 117)  # type: ignore[assignment]
+        self._modern.slider_color = (110, 113, 117)
         self._modern.tube_width = 0.04
-        self._modern.tube_color = (178, 179, 181)  # type: ignore[assignment]
+        self._modern.tube_color = (178, 179, 181)
         self._modern.cap_opacity = 0
         self._modern.cap_length = 0.01
         self._modern.cap_width = 0.02
@@ -1394,7 +1394,7 @@ def classic(self) -> _SliderStyleConfig:  # numpydoc ignore=RT01
     @classic.setter
     def classic(self, config: _SliderStyleConfig):
         if not isinstance(config, _SliderStyleConfig):
-            msg = 'Configuration type must be `_SliderStyleConfig`'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_SliderStyleConfig`'
             raise TypeError(msg)
         self._classic = config
 
@@ -1406,7 +1406,7 @@ def modern(self) -> _SliderStyleConfig:  # numpydoc ignore=RT01
     @modern.setter
     def modern(self, config: _SliderStyleConfig):
         if not isinstance(config, _SliderStyleConfig):
-            msg = 'Configuration type must be `_SliderStyleConfig`'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_SliderStyleConfig`'
             raise TypeError(msg)
         self._modern = config
 
@@ -1495,7 +1495,7 @@ def interactive_ratio(self) -> float:  # numpydoc ignore=RT01
 
     @interactive_ratio.setter
     def interactive_ratio(self, interactive_ratio: float):
-        self._interactive_ratio = interactive_ratio  # type: ignore[assignment]
+        self._interactive_ratio = interactive_ratio
 
     @property
     def still_ratio(self) -> float:  # numpydoc ignore=RT01
@@ -1511,7 +1511,7 @@ def still_ratio(self) -> float:  # numpydoc ignore=RT01
 
     @still_ratio.setter
     def still_ratio(self, still_ratio: float):
-        self._still_ratio = still_ratio  # type: ignore[assignment]
+        self._still_ratio = still_ratio
 
     @property
     def jupyter_server_name(self):  # numpydoc ignore=RT01
@@ -1650,7 +1650,7 @@ def position(self) -> VectorLike[float]:  # numpydoc ignore=RT01
 
     @position.setter
     def position(self, position: VectorLike[float]):
-        self._position = position  # type: ignore[assignment]
+        self._position = position
 
     @property
     def viewup(self) -> VectorLike[float]:  # numpydoc ignore=RT01
@@ -1668,7 +1668,7 @@ def viewup(self) -> VectorLike[float]:  # numpydoc ignore=RT01
 
     @viewup.setter
     def viewup(self, viewup: VectorLike[float]):
-        self._viewup = viewup  # type: ignore[assignment]
+        self._viewup = viewup
 
     @property
     def parallel_projection(self) -> bool:  # numpydoc ignore=RT01
@@ -1700,7 +1700,7 @@ def parallel_scale(self) -> bool:  # numpydoc ignore=RT01
         >>> pv.global_theme.camera.parallel_scale = 2.0
 
         """
-        return self._parallel_scale  # type: ignore[return-value]
+        return self._parallel_scale
 
     @parallel_scale.setter
     def parallel_scale(self, value: bool) -> None:
@@ -1852,8 +1852,8 @@ def __init__(self):
         # Grab system flag for auto-closing
         self._auto_close = os.environ.get('PYVISTA_AUTO_CLOSE', '').lower() != 'false'
 
-        self._jupyter_backend: JupyterBackendOptions = (
-            os.environ.get('PYVISTA_JUPYTER_BACKEND', 'trame')  # type: ignore[assignment]
+        self._jupyter_backend: JupyterBackendOptions = os.environ.get(
+            'PYVISTA_JUPYTER_BACKEND', 'trame'
         )
         self._trame = _TrameConfig()
 
@@ -2141,7 +2141,7 @@ def trame(self) -> _TrameConfig:  # numpydoc ignore=RT01
     @trame.setter
     def trame(self, config: _TrameConfig):
         if not isinstance(config, _TrameConfig):
-            msg = 'Configuration type must be `_TrameConfig`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_TrameConfig`.'
             raise TypeError(msg)
         self._trame = config
 
@@ -2325,7 +2325,7 @@ def font(self) -> _Font:  # numpydoc ignore=RT01
     @font.setter
     def font(self, config: _Font):
         if not isinstance(config, _Font):
-            msg = 'Configuration type must be `_Font`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_Font`.'
             raise TypeError(msg)
         self._font = config
 
@@ -2564,7 +2564,7 @@ def colorbar_horizontal(self) -> _ColorbarConfig:  # numpydoc ignore=RT01
     @colorbar_horizontal.setter
     def colorbar_horizontal(self, config: _ColorbarConfig):
         if not isinstance(config, _ColorbarConfig):
-            msg = 'Configuration type must be `_ColorbarConfig`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_ColorbarConfig`.'
             raise TypeError(msg)
         self._colorbar_horizontal = config
 
@@ -2590,7 +2590,7 @@ def colorbar_vertical(self) -> _ColorbarConfig:  # numpydoc ignore=RT01
     @colorbar_vertical.setter
     def colorbar_vertical(self, config: _ColorbarConfig):
         if not isinstance(config, _ColorbarConfig):
-            msg = 'Configuration type must be `_ColorbarConfig`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_ColorbarConfig`.'
             raise TypeError(msg)
         self._colorbar_vertical = config
 
@@ -2791,10 +2791,10 @@ def anti_aliasing(self, anti_aliasing: str | None):
                 msg = 'anti_aliasing must be either "ssaa", "msaa", or "fxaa"'
                 raise ValueError(msg)
         elif anti_aliasing is not None:
-            msg = 'anti_aliasing must be either "ssaa", "msaa", "fxaa", or None'  # type: ignore[unreachable]
+            msg = 'anti_aliasing must be either "ssaa", "msaa", "fxaa", or None'
             raise TypeError(msg)
 
-        self._anti_aliasing = anti_aliasing  # type: ignore[assignment]
+        self._anti_aliasing = anti_aliasing
 
     @property
     def multi_samples(self) -> int:  # numpydoc ignore=RT01
@@ -2832,7 +2832,7 @@ def multi_rendering_splitting_position(self) -> float:  # numpydoc ignore=RT01
         >>> pv.global_theme.multi_rendering_splitting_position = 0.5
 
         """
-        return self._multi_rendering_splitting_position  # type: ignore[return-value]
+        return self._multi_rendering_splitting_position
 
     @multi_rendering_splitting_position.setter
     def multi_rendering_splitting_position(
@@ -2913,7 +2913,7 @@ def depth_peeling(self) -> _DepthPeelingConfig:  # numpydoc ignore=RT01
     @depth_peeling.setter
     def depth_peeling(self, config: _DepthPeelingConfig):
         if not isinstance(config, _DepthPeelingConfig):
-            msg = 'Configuration type must be `_DepthPeelingConfig`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_DepthPeelingConfig`.'
             raise TypeError(msg)
         self._depth_peeling = config
 
@@ -2936,7 +2936,7 @@ def silhouette(self) -> _SilhouetteConfig:  # numpydoc ignore=RT01
     @silhouette.setter
     def silhouette(self, config: _SilhouetteConfig):
         if not isinstance(config, _SilhouetteConfig):
-            msg = 'Configuration type must be `_SilhouetteConfig`'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_SilhouetteConfig`'
             raise TypeError(msg)
         self._silhouette = config
 
@@ -2948,7 +2948,7 @@ def slider_styles(self) -> _SliderConfig:  # numpydoc ignore=RT01
     @slider_styles.setter
     def slider_styles(self, config: _SliderConfig):
         if not isinstance(config, _SliderConfig):
-            msg = 'Configuration type must be `_SliderConfig`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_SliderConfig`.'
             raise TypeError(msg)
         self._slider_styles = config
 
@@ -2978,7 +2978,7 @@ def axes(self) -> _AxesConfig:  # numpydoc ignore=RT01
     @axes.setter
     def axes(self, config: _AxesConfig):
         if not isinstance(config, _AxesConfig):
-            msg = 'Configuration type must be `_AxesConfig`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_AxesConfig`.'
             raise TypeError(msg)
         self._axes = config
 
@@ -2987,7 +2987,7 @@ def before_close_callback(
         self,
     ) -> Callable[[pyvista.Plotter], None]:  # numpydoc ignore=RT01
         """Return the default before_close_callback function for Plotter."""
-        return self._before_close_callback  # type: ignore[return-value]
+        return self._before_close_callback
 
     @before_close_callback.setter
     def before_close_callback(
@@ -3029,7 +3029,7 @@ def restore_defaults(self):
         >>> pv.global_theme.restore_defaults()
 
         """
-        self.__init__()  # type: ignore[misc]
+        self.__init__()
 
     def __repr__(self):
         """User friendly representation of the current theme."""
@@ -3221,7 +3221,7 @@ def lighting_params(self) -> _LightingConfig:  # numpydoc ignore=RT01
     @lighting_params.setter
     def lighting_params(self, config: _LightingConfig):
         if not isinstance(config, _LightingConfig):
-            msg = 'Configuration type must be `_LightingConfig`.'  # type: ignore[unreachable]
+            msg = 'Configuration type must be `_LightingConfig`.'
             raise TypeError(msg)
         self._lighting_params = config
 
@@ -3326,16 +3326,16 @@ def __init__(self):
         """Initialize the theme."""
         super().__init__()
         self.name = 'dark'
-        self.background = 'black'  # type: ignore[assignment]
+        self.background = 'black'
         self.cmap = 'viridis'
-        self.font.color = 'white'  # type: ignore[assignment]
+        self.font.color = 'white'
         self.show_edges = False
-        self.color = 'lightblue'  # type: ignore[assignment]
-        self.outline_color = 'white'  # type: ignore[assignment]
-        self.edge_color = 'white'  # type: ignore[assignment]
-        self.axes.x_color = 'tomato'  # type: ignore[assignment]
-        self.axes.y_color = 'seagreen'  # type: ignore[assignment]
-        self.axes.z_color = 'blue'  # type: ignore[assignment]
+        self.color = 'lightblue'
+        self.outline_color = 'white'
+        self.edge_color = 'white'
+        self.axes.x_color = 'tomato'
+        self.axes.y_color = 'seagreen'
+        self.axes.z_color = 'blue'
 
 
 class ParaViewTheme(Theme):
@@ -3359,18 +3359,18 @@ def __init__(self):
         """Initialize theme."""
         super().__init__()
         self.name = 'paraview'
-        self.background = 'paraview'  # type: ignore[assignment]
+        self.background = 'paraview'
         self.cmap = 'coolwarm'
         self.font.family = 'arial'
         self.font.label_size = 16
-        self.font.color = 'white'  # type: ignore[assignment]
+        self.font.color = 'white'
         self.show_edges = False
-        self.color = 'white'  # type: ignore[assignment]
-        self.outline_color = 'white'  # type: ignore[assignment]
-        self.edge_color = 'black'  # type: ignore[assignment]
-        self.axes.x_color = 'tomato'  # type: ignore[assignment]
-        self.axes.y_color = 'gold'  # type: ignore[assignment]
-        self.axes.z_color = 'green'  # type: ignore[assignment]
+        self.color = 'white'
+        self.outline_color = 'white'
+        self.edge_color = 'black'
+        self.axes.x_color = 'tomato'
+        self.axes.y_color = 'gold'
+        self.axes.z_color = 'green'
 
 
 class DocumentTheme(Theme):
@@ -3404,19 +3404,19 @@ def __init__(self):
         """Initialize the theme."""
         super().__init__()
         self.name = 'document'
-        self.background = 'white'  # type: ignore[assignment]
+        self.background = 'white'
         self.cmap = 'viridis'
         self.font.size = 18
         self.font.title_size = 18
         self.font.label_size = 18
-        self.font.color = 'black'  # type: ignore[assignment]
+        self.font.color = 'black'
         self.show_edges = False
-        self.color = 'lightblue'  # type: ignore[assignment]
-        self.outline_color = 'black'  # type: ignore[assignment]
-        self.edge_color = 'black'  # type: ignore[assignment]
-        self.axes.x_color = 'tomato'  # type: ignore[assignment]
-        self.axes.y_color = 'seagreen'  # type: ignore[assignment]
-        self.axes.z_color = 'blue'  # type: ignore[assignment]
+        self.color = 'lightblue'
+        self.outline_color = 'black'
+        self.edge_color = 'black'
+        self.axes.x_color = 'tomato'
+        self.axes.y_color = 'seagreen'
+        self.axes.z_color = 'blue'
 
 
 class DocumentProTheme(DocumentTheme):
---FILE---
@@ -82,7 +82,7 @@ def __init__(self):
         super().__init__(JUPYTER_SERVER_DOWN_MESSAGE)
 
 
-class Widget(HTML):  # type: ignore[misc]  # numpydoc ignore=PR01
+class Widget(HTML):  # numpydoc ignore=PR01
     """Custom HTML iframe widget for trame viewer."""
 
     def __init__(self, viewer, src, width=None, height=None, iframe_attrs=None, **kwargs):
@@ -124,7 +124,7 @@ def src(self):  # numpydoc ignore=RT01
         return self._src
 
 
-class EmbeddableWidget(HTML):  # type: ignore[misc]  # numpydoc ignore=PR01
+class EmbeddableWidget(HTML):  # numpydoc ignore=PR01
     """Custom HTML iframe widget for embedding the trame viewer."""
 
     def __init__(self, plotter, width, height, **kwargs):
@@ -431,7 +431,7 @@ def handler(viewer, src, **kwargs):
         iframe_attrs = {}
         src = build_url(
             server,
-            ui=plotter._id_name,  # type: ignore[assignment]
+            ui=plotter._id_name,
             server_proxy_enabled=server_proxy_enabled,
             server_proxy_prefix=server_proxy_prefix,
             host=kwargs.get('host', 'localhost'),
---FILE---
@@ -59,7 +59,7 @@ jobs:
           python-version: "3.13"
           cache: "pip"
 
-      - uses: awalsh128/cache-apt-pkgs-action@7ca5f46d061ad9aa95863cd9b214dd48edef361d
+      - uses: awalsh128/cache-apt-pkgs-action@4c82c3ccdc1344ee11e9775dbdbdf43aa8a5614e
         with:
           packages: libosmesa6-dev libgl1-mesa-dev python3-tk pandoc git-restore-mtime
           version: 3.0
---FILE---
@@ -225,7 +225,7 @@ jobs:
       - name: Core Testing (no GL)
         run: python -m pytest --cov=pyvista --cov-branch -v --ignore=tests/plotting --test_downloads
 
-      - uses: awalsh128/cache-apt-pkgs-action@7ca5f46d061ad9aa95863cd9b214dd48edef361d
+      - uses: awalsh128/cache-apt-pkgs-action@4c82c3ccdc1344ee11e9775dbdbdf43aa8a5614e
         if: always()
         with:
           packages: xvfb
@@ -327,7 +327,7 @@ jobs:
       - name: Core Testing (no GL)
         run: python -m pytest --cov=pyvista --cov-branch -v --ignore=tests/plotting --test_downloads
 
-      - uses: awalsh128/cache-apt-pkgs-action@7ca5f46d061ad9aa95863cd9b214dd48edef361d
+      - uses: awalsh128/cache-apt-pkgs-action@4c82c3ccdc1344ee11e9775dbdbdf43aa8a5614e
         if: always()
         with:
           packages: xvfb
---FILE---
@@ -54,7 +54,7 @@ jobs:
           pip install --upgrade pip
           pip install . --group test
 
-      - uses: awalsh128/cache-apt-pkgs-action@7ca5f46d061ad9aa95863cd9b214dd48edef361d
+      - uses: awalsh128/cache-apt-pkgs-action@4c82c3ccdc1344ee11e9775dbdbdf43aa8a5614e
         with:
           packages: xvfb
           version: 3.0
---FILE---
@@ -400,7 +400,6 @@ ignore = [
   'PLR0913', # Too many arguments in function definition
   'PLR0915', # Too many statements
   'PLR2004', # Magic value used in comparison
-  'PT030',
   'Q0',      # Quotes (temporary)
   'RET505',  # https://github.com/pyvista/pyvista/pull/5911
   'RET506',  # https://github.com/pyvista/pyvista/pull/5911
---FILE---
@@ -8706,3 +8706,48 @@ def download_biplane(load=True):  # noqa: FBT002
 
 
 _dataset_biplane = _SingleFileDownloadableDatasetLoader('biplane_rms_pressure_bs.exo')
+
+
+def download_yinyang(*, load=True):
+    """Download yinyang dataset.
+
+    .. versionadded:: 0.46.0
+
+    Parameters
+    ----------
+    load : bool, default: True
+        Load the dataset after downloading it when ``True``.  Set this
+        to ``False`` and only the filename will be returned.
+
+    Returns
+    -------
+    pyvista.ImageData | str
+        DataSet or filename depending on ``load``.
+
+    Examples
+    --------
+    Load the image and plot it as grayscale pixel cells.
+
+    >>> from pyvista import examples
+    >>> dataset = examples.download_yinyang()
+    >>> pixel_cells = dataset.points_to_cells()
+    >>> pixel_cells.plot(
+    ...     cmap='gray',
+    ...     clim=[0, 255],
+    ...     cpos='xy',
+    ...     zoom='tight',
+    ...     lighting=False,
+    ...     show_scalar_bar=False,
+    ...     show_axes=False,
+    ... )
+
+    .. seealso::
+
+        :ref:`Yinyang Dataset <yinyang_dataset>`
+            See this dataset in the Dataset Gallery for more info.
+
+    """
+    return _download_dataset(_dataset_yinyang, load=load)
+
+
+_dataset_yinyang = _SingleFileDownloadableDatasetLoader('yinyang/Yinyang.png')
---FILE---
@@ -501,7 +501,10 @@ def test_cell_types():
 
 
 def test_n_cells_deprecated():
-    with pytest.warns(pv.PyVistaDeprecationWarning):
+    with pytest.warns(
+        pv.PyVistaDeprecationWarning,
+        match=r'`CellArray parameter `n_cells` is deprecated and no longer used\.',
+    ):
         _ = pv.core.cell.CellArray([3, 0, 1, 2], n_cells=1)
     if pv._version.version_info[:2] > (0, 47):
         msg = 'Convert `n_cells` deprecation warning to error'
@@ -513,7 +516,10 @@ def test_n_cells_deprecated():
 
 @pytest.mark.parametrize('deep', [True, False])
 def test_deep_deprecated(deep: bool):
-    with pytest.warns(pv.PyVistaDeprecationWarning):
+    with pytest.warns(
+        pv.PyVistaDeprecationWarning,
+        match=r'`CellArray parameter `deep` is deprecated and no longer used\.',
+    ):
         _ = pv.core.cell.CellArray([3, 0, 1, 2], deep=deep)
     if pv._version.version_info[:2] > (0, 47):
         msg = 'Convert `deep` deprecation warning to error'
---FILE---
@@ -509,7 +509,9 @@ def test_slice_along_line_composite(multiblock_all):
 
 def test_compute_cell_quality():
     mesh = pv.ParametricEllipsoid().triangulate().decimate(0.8)
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning, match='This filter is deprecated. Use `cell_quality` instead'
+    ):
         qual = mesh.compute_cell_quality(progress_bar=True)
     assert 'CellQuality' in qual.array_names
     with pytest.raises(KeyError):
@@ -761,8 +763,8 @@ def test_transform_imagedata_warns_with_shear(uniform):
 
     with pytest.warns(
         Warning,
-        match='The transformation matrix has a shear component which has been removed. \n'
-        'Shear is not supported when setting `ImageData` `index_to_physical_matrix`.',
+        match=r'The transformation matrix has a shear component which has been removed\. \n'
+        r'Shear is not supported when setting `ImageData` `index_to_physical_matrix`\.',
     ):
         uniform.transform(shear, inplace=True)
 
@@ -1106,7 +1108,7 @@ def test_transform_integers():
         assert poly.point_data[key].dtype == np.int_
         assert poly.cell_data[key].dtype == np.int_
 
-    with pytest.warns(UserWarning):
+    with pytest.warns(UserWarning, match=r'Integer points.*converted.*float32'):
         poly.rotate_x(angle=10, inplace=True)
 
     # check that points were converted and transformed correctly
---FILE---
@@ -667,13 +667,17 @@ def test_glyph(datasets, sphere):
     )
     assert sphere.glyph(geom=geoms[:1], indices=[None], progress_bar=True)
 
-    with pytest.warns(Warning):  # tries to orient but no orientation vector available
-        assert sphere_sans_arrays.glyph(geom=geoms, progress_bar=True)
+    # tries to orient but no orientation vector available
+    with pytest.warns(UserWarning, match=r'No vector-like data to use for orient'):
+        assert sphere_sans_arrays.glyph(geom=geoms, scale=False, progress_bar=True)
 
     sphere_sans_arrays['vec1'] = np.ones((sphere_sans_arrays.n_points, 3))
     sphere_sans_arrays['vec2'] = np.ones((sphere_sans_arrays.n_points, 3))
-    with pytest.warns(Warning):  # tries to orient but multiple orientation vectors are possible
-        assert sphere_sans_arrays.glyph(geom=geoms, progress_bar=True)
+    # tries to orient but multiple orientation vectors are possible
+    with pytest.warns(
+        UserWarning, match=r'It is unclear which one to use. orient will be set to False'
+    ):
+        assert sphere_sans_arrays.glyph(geom=geoms, scale=False, progress_bar=True)
 
     with pytest.raises(TypeError):
         # wrong type for the glyph
@@ -688,8 +692,14 @@ def test_glyph(datasets, sphere):
 
 def test_glyph_warns_ambiguous_data(sphere):
     sphere.compute_normals(inplace=True)
-    with pytest.warns(Warning):
+    with pytest.warns(UserWarning, match='It is unclear which one to use') as warning_info:
         sphere.glyph(scale=True)
+    # Check that at least one of the expected warnings is raised
+    warning_messages = [str(w.message) for w in warning_info]
+    assert any(
+        'It is unclear which one to use. scale will be set to False' in msg
+        for msg in warning_messages
+    )
 
 
 def test_glyph_cell_point_data(sphere):
---FILE---
@@ -516,7 +516,9 @@ def test_merge(hexbeam):
 def test_merge_not_main(hexbeam):
     grid = hexbeam.copy()
     grid.points[:, 0] += 1
-    with pytest.warns(pv.PyVistaDeprecationWarning):
+    with pytest.warns(
+        pv.PyVistaDeprecationWarning, match=r"The keyword 'main_has_priority' is deprecated"
+    ):
         unmerged = grid.merge(hexbeam, inplace=False, merge_points=False, main_has_priority=False)
 
     grid.merge(hexbeam, inplace=True, merge_points=True)
---FILE---
@@ -63,7 +63,10 @@ def test_contour_labeled_deprecated():
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled(frog_tissues):
     # Extract surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         mesh = frog_tissues.contour_labeled()
 
     assert frog_tissues.point_data.active_scalars.max() == 29
@@ -74,7 +77,10 @@ def test_contour_labeled(frog_tissues):
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled_with_smoothing(frog_tissues):
     # Extract smooth surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         mesh = frog_tissues.contour_labeled(smoothing=True)
     # this somehow mutates the object... also the n_labels is likely not correct
 
@@ -85,7 +91,10 @@ def test_contour_labeled_with_smoothing(frog_tissues):
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled_with_reduced_labels_count(frog_tissues):
     # Extract surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         mesh = frog_tissues.contour_labeled(n_labels=2)
     # this somehow mutates the object... also the n_labels is likely not correct
 
@@ -96,7 +105,10 @@ def test_contour_labeled_with_reduced_labels_count(frog_tissues):
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled_with_triangle_output_mesh(frog_tissues):
     # Extract surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         mesh = frog_tissues.contour_labeled(scalars='MetaImage', output_mesh_type='triangles')
 
     assert 'BoundaryLabels' in mesh.cell_data
@@ -106,7 +118,10 @@ def test_contour_labeled_with_triangle_output_mesh(frog_tissues):
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled_with_boundary_output_style(frog_tissues):
     # Extract surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         mesh = frog_tissues.contour_labeled(output_style='boundary')
 
     assert 'BoundaryLabels' in mesh.cell_data
@@ -116,19 +131,28 @@ def test_contour_labeled_with_boundary_output_style(frog_tissues):
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled_with_invalid_output_mesh_type(frog_tissues):
     # Extract surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         with pytest.raises(ValueError):  # noqa: PT011
             frog_tissues.contour_labeled(output_mesh_type='invalid')
 
 
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled_with_invalid_output_style(frog_tissues):
     # Extract surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         with pytest.raises(NotImplementedError):
             frog_tissues.contour_labeled(output_style='selected')
 
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         with pytest.raises(ValueError):  # noqa: PT011
             frog_tissues.contour_labeled(output_style='invalid')
 
@@ -139,7 +163,10 @@ def test_contour_labeled_with_scalars(frog_tissues):
     frog_tissues['labels'] = frog_tissues['MetaImage'] // 2
 
     # Extract surface for each label
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         mesh = frog_tissues.contour_labeled(scalars='labels')
 
     assert 'BoundaryLabels' in mesh.cell_data
@@ -149,19 +176,28 @@ def test_contour_labeled_with_scalars(frog_tissues):
 @pytest.mark.needs_vtk_version(9, 3, 0)
 def test_contour_labeled_with_invalid_scalars(frog_tissues):
     # Nonexistent scalar key
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         with pytest.raises(KeyError):
             frog_tissues.contour_labeled(scalars='nonexistent_key')
 
     # Using cell data
     frog_tissues.cell_data['cell_data'] = np.zeros(frog_tissues.n_cells)
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         with pytest.raises(ValueError, match='Can only process point data'):
             frog_tissues.contour_labeled(scalars='cell_data')
 
     # When no scalas are given and active scalars are not point data
     frog_tissues.set_active_scalars('cell_data', preference='cell')
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This filter produces unexpected results and is deprecated',
+    ):
         with pytest.raises(ValueError, match='active scalars must be point array'):
             frog_tissues.contour_labeled()
 
---FILE---
@@ -424,6 +424,6 @@ def test_polyhedron_faces_and_face_locations(attr, mesh, expected):
     assert np.array_equal(actual, expected)
 
     if pv.vtk_version_info >= (9, 4):
-        with pytest.warns(DeprecationWarning):
+        with pytest.warns(DeprecationWarning, match=r'Call to deprecated method'):
             # Test deprecation warning is emitted by VTK
             getattr(mesh, attr.split('polyhedron_')[1])
---FILE---
@@ -81,7 +81,7 @@ def test_init_from_arrays(faces_is_cell_array):
     assert not np.allclose(vertices[0], mesh.points[0])
 
     # ensure that polydata raises a warning when inputting non-float dtype
-    with pytest.warns(Warning):
+    with pytest.warns((UserWarning, DeprecationWarning)):
         mesh = pv.PolyData(vertices.astype(np.int32), faces)
 
     # array must be immutable
---FILE---
@@ -84,7 +84,10 @@ def test_flip_normals_raises():
         pytest.raises(
             NotAllTrianglesError, match='Can only flip normals on an all triangle mesh.'
         ),
-        pytest.warns(PyVistaDeprecationWarning),
+        pytest.warns(
+            PyVistaDeprecationWarning,
+            match='`flip_normals` is deprecated. Use `flip_faces` instead',
+        ),
     ):
         plane.flip_normals()
 
---FILE---
@@ -1249,3 +1249,12 @@ def test_download_fea_bracket():
 
     mesh = examples.download_fea_bracket()
     assert isinstance(mesh, pv.UnstructuredGrid)
+
+
+def test_download_yinyang():
+    filename = examples.download_yinyang(load=False)
+    assert (p := Path(filename)).is_file()
+    assert p.suffix == '.png'
+
+    mesh = examples.download_yinyang()
+    assert isinstance(mesh, pv.ImageData)
---FILE---
@@ -23,9 +23,18 @@ def test_plotting_top_namespace(name):
 def test_common_plotting_import_paths():
     # These are `pyvista.plotting.plotting` imports found via search on GitHub
     # across multiple public repositories
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='The `pyvista.plotting.plotting` module has been deprecated',
+    ):
         from pyvista.plotting.plotting import _ALL_PLOTTERS  # noqa: F401
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='The `pyvista.plotting.plotting` module has been deprecated',
+    ):
         from pyvista.plotting.plotting import BasePlotter  # noqa: F401
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='The `pyvista.plotting.plotting` module has been deprecated',
+    ):
         from pyvista.plotting.plotting import Plotter  # noqa: F401
---FILE---
@@ -772,9 +772,21 @@ def _test_update_scalars_with_valid_array():
             msg = 'Remove this method'
             raise RuntimeError(msg)
 
-    with pytest.raises(ValueError), pytest.warns(PyVistaDeprecationWarning):  # noqa: PT011
+    with (
+        pytest.raises(ValueError, match='Number of scalars'),
+        pytest.warns(
+            PyVistaDeprecationWarning,
+            match='This method is deprecated and will be removed in a future version',
+        ),
+    ):
         _test_update_scalars_with_invalid_array()
-    with pytest.raises(ValueError), pytest.warns(PyVistaDeprecationWarning):  # noqa: PT011
+    with (
+        pytest.raises(ValueError, match='No active scalars'),
+        pytest.warns(
+            PyVistaDeprecationWarning,
+            match='This method is deprecated and will be removed in a future version',
+        ),
+    ):
         _test_update_scalars_with_valid_array()
 
 
@@ -1278,7 +1290,10 @@ def _test_add_axes_box():
             msg = 'Remove this function'
             raise RuntimeError(msg)
 
-    with pytest.warns(pv.PyVistaDeprecationWarning):
+    with pytest.warns(
+        pv.PyVistaDeprecationWarning,
+        match='`box` is deprecated. Use `add_box_axes` or `add_color_box_axes` method instead.',
+    ):
         _test_add_axes_box()
     plotter.add_mesh(pv.Sphere())
     plotter.show()
@@ -1296,7 +1311,10 @@ def _test_add_axes_color_box():
             msg = 'Remove this function'
             raise RuntimeError(msg)
 
-    with pytest.warns(pv.PyVistaDeprecationWarning):
+    with pytest.warns(
+        pv.PyVistaDeprecationWarning,
+        match='`box` is deprecated. Use `add_box_axes` or `add_color_box_axes` method instead.',
+    ):
         _test_add_axes_color_box()
     plotter.add_mesh(pv.Sphere())
     plotter.show()
@@ -2563,7 +2581,7 @@ def test_interactive_update():
     p.close()
 
     p = pv.Plotter()
-    with pytest.warns(UserWarning):
+    with pytest.warns(UserWarning, match=r'The plotter will close immediately automatically'):
         p.show(auto_close=True, interactive_update=True)
 
 
@@ -3071,11 +3089,11 @@ def test_plot_complex_value(plane, verify_image_cache):
     except:
         ComplexWarning = np.ComplexWarning  # noqa: NPY201
 
-    with pytest.warns(ComplexWarning):
+    with pytest.warns(ComplexWarning, match='Casting complex'):
         plane.plot(scalars=data)
 
     pl = pv.Plotter()
-    with pytest.warns(ComplexWarning):
+    with pytest.warns(ComplexWarning, match='Casting complex'):
         pl.add_mesh(plane, scalars=data, show_scalar_bar=True)
     pl.show()
 
---FILE---
@@ -25,15 +25,21 @@ def _test_start_xvfb():
             msg = 'Remove this method'
             raise RuntimeError(msg)
 
-    with pytest.warns(PyVistaDeprecationWarning):
+    with pytest.warns(
+        PyVistaDeprecationWarning,
+        match='This function is deprecated and will be removed in future version',
+    ):
         _test_start_xvfb()
 
 
 def test_start_xvfb_raises(monkeypatch: pytest.MonkeyPatch, mocker: MockerFixture):
     monkeypatch.setattr(os, 'name', 'foo')
     with (
         pytest.raises(OSError, match='`start_xvfb` is only supported on Linux'),
-        pytest.warns(PyVistaDeprecationWarning),
+        pytest.warns(
+            PyVistaDeprecationWarning,
+            match='This function is deprecated and will be removed in future version',
+        ),
     ):
         pv.start_xvfb()
 
@@ -44,7 +50,10 @@ def test_start_xvfb_raises(monkeypatch: pytest.MonkeyPatch, mocker: MockerFixtur
 
     with (
         pytest.raises(OSError, match=re.escape(xvfb.XVFB_INSTALL_NOTES)),
-        pytest.warns(PyVistaDeprecationWarning),
+        pytest.warns(
+            PyVistaDeprecationWarning,
+            match='This function is deprecated and will be removed in future version',
+        ),
     ):
         pv.start_xvfb()
 
---FILE---
@@ -2,6 +2,8 @@
 
 from __future__ import annotations
 
+from typing import TYPE_CHECKING
+
 import numpy as np
 
 import pyvista
@@ -11,6 +13,9 @@
 from pyvista.core.filters.data_set import DataSetFilters
 from pyvista.core.utilities.misc import abstract_class
 
+if TYPE_CHECKING:
+    from pyvista.core.pointset import StructuredGrid
+
 
 @abstract_class
 class StructuredGridFilters(DataSetFilters):
@@ -79,7 +84,7 @@ def extract_subset(self, voi, rate=(1, 1, 1), boundary: bool = False):  # noqa:
         alg.Update()
         return _get_output(alg)
 
-    def concatenate(self, other, axis, tolerance=0.0):
+    def concatenate(self: StructuredGrid, other, axis, tolerance=0.0):
         """Concatenate a structured grid to this grid.
 
         Joins structured grids into a single structured grid.  Grids
---FILE---
@@ -2,6 +2,7 @@
 
 from __future__ import annotations
 
+from collections.abc import Mapping
 from collections.abc import Sequence
 from pathlib import Path
 from typing import TYPE_CHECKING
@@ -175,7 +176,7 @@ class RectilinearGrid(Grid, RectilinearGridFilters, _vtk.vtkRectilinearGrid):
     """
 
     _WRITERS: ClassVar[
-        dict[
+        Mapping[
             str,
             type[_vtk.vtkRectilinearGridWriter | _vtk.vtkXMLRectilinearGridWriter],
         ]
@@ -619,7 +620,7 @@ class ImageData(Grid, ImageDataFilters, _vtk.vtkImageData):
 
     """
 
-    _WRITERS: ClassVar[dict[str, type[_vtk.vtkDataSetWriter | _vtk.vtkXMLImageDataWriter]]] = {
+    _WRITERS: ClassVar[Mapping[str, type[_vtk.vtkDataSetWriter | _vtk.vtkXMLImageDataWriter]]] = {
         '.vtk': _vtk.vtkDataSetWriter,
         '.vti': _vtk.vtkXMLImageDataWriter,
     }
---FILE---
@@ -3,6 +3,7 @@
 from __future__ import annotations
 
 from collections.abc import Iterable
+from collections.abc import Mapping
 from collections.abc import Sequence
 import contextlib
 import numbers
@@ -86,7 +87,7 @@ class _PointSet(DataSet):
     This holds methods common to PolyData and UnstructuredGrid.
     """
 
-    _WRITERS: ClassVar[dict[str, type[_vtk.vtkSimplePointsWriter]]] = {
+    _WRITERS: ClassVar[Mapping[str, type[_vtk.vtkSimplePointsWriter]]] = {
         '.xyz': _vtk.vtkSimplePointsWriter,
     }
 
@@ -118,7 +119,7 @@ def center_of_mass(self, scalars_weight: bool = False) -> NumpyArray[float]:  #
         alg.Update()
         return np.array(alg.GetCenter())
 
-    def shallow_copy(self, to_copy: DataSet) -> None:
+    def shallow_copy(self, to_copy: DataSet | _vtk.vtkDataObject) -> None:
         """Create a shallow copy from a different dataset into this one.
 
         This method mutates this dataset and returns ``None``.
@@ -753,7 +754,7 @@ class PolyData(_PointSet, PolyDataFilters, _vtk.vtkPolyData):
     _WARNED_DEPRECATED_NONSTRICT_N_FACES = False
 
     _WRITERS: ClassVar[
-        dict[
+        Mapping[
             str,
             (type[_PolyDataWriterAlias]),
         ]
@@ -855,15 +856,16 @@ def __init__(  # noqa: PLR0917
             setattr(self, k, v)
 
         # deprecated 0.44.0, convert to error in 0.47.0, remove 0.48.0
-        for k, v in (
+        for dep_k, dep_v in (
             ('n_verts', n_verts),
             ('n_strips', n_strips),
             ('n_faces', n_faces),
             ('n_lines', n_lines),
         ):
-            if v is not None:
+            if dep_v is not None:
                 warnings.warn(
-                    f'`PolyData` constructor parameter `{k}` is deprecated and no longer used.',
+                    f'`PolyData` constructor parameter `{dep_k}` is deprecated '
+                    'and no longer used.',
                     PyVistaDeprecationWarning,
                 )
 
@@ -1840,7 +1842,7 @@ class UnstructuredGrid(PointGrid, UnstructuredGridFilters, _vtk.vtkUnstructuredG
     """
 
     _WRITERS: ClassVar[
-        dict[
+        Mapping[
             str,
             type[_UnstructuredGridWriterAlias],
         ]
@@ -2092,8 +2094,7 @@ def cells(self, cells) -> None:
         self._get_cells().ImportLegacyFormat(vtk_idarr)
 
     def _get_cells(self):
-        cells = self.GetCells()
-        return _vtk.vtkCellArray() if cells is None else cells
+        return self.GetCells()
 
     @property
     def faces(self) -> NumpyArray[int]:
@@ -2125,10 +2126,6 @@ def polyhedron_faces(self) -> NumpyArray[int]:
         """
         if pyvista.vtk_version_info < (9, 4):
             polyhedron_faces = pyvista.convert_array(self.GetFaces())
-
-            if polyhedron_faces is None:
-                return np.array([], dtype=int)
-
             cell_faces = []
             i = 0
 
@@ -2148,8 +2145,6 @@ def polyhedron_faces(self) -> NumpyArray[int]:
 
         else:
             faces = self.GetPolyhedronFaces()  # vtkCellArray
-            if faces is None:
-                return np.array([], dtype=int)
             return convert_array(faces.GetData())
 
     @property
@@ -2182,10 +2177,6 @@ def polyhedron_face_locations(self) -> NumpyArray[int]:
         """
         if pyvista.vtk_version_info < (9, 4):
             polyhedron_faces = pyvista.convert_array(self.GetFaces())
-
-            if polyhedron_faces is None:
-                return np.array([], dtype=int)
-
             i, face_counts = 0, []
 
             while i < len(polyhedron_faces):
@@ -2211,8 +2202,6 @@ def polyhedron_face_locations(self) -> NumpyArray[int]:
 
         else:
             faces = self.GetPolyhedronFaceLocations()  # vtkCellArray
-            if faces is None:
-                return np.array([], dtype=int)
             return convert_array(faces.GetData())
 
     @property
@@ -2571,7 +2560,7 @@ class StructuredGrid(PointGrid, StructuredGridFilters, _vtk.vtkStructuredGrid):
     """
 
     _WRITERS: ClassVar[
-        dict[str, type[_vtk.vtkStructuredGridWriter | _vtk.vtkXMLStructuredGridWriter]]
+        Mapping[str, type[_vtk.vtkStructuredGridWriter | _vtk.vtkXMLStructuredGridWriter]]
     ] = {'.vtk': _vtk.vtkStructuredGridWriter, '.vts': _vtk.vtkXMLStructuredGridWriter}
 
     def __init__(self, uinput=None, y=None, z=None, *args, deep: bool = False, **kwargs) -> None:
@@ -2988,7 +2977,7 @@ class ExplicitStructuredGrid(PointGrid, _vtk.vtkExplicitStructuredGrid):
     """
 
     _WRITERS: ClassVar[
-        dict[
+        Mapping[
             str,
             type[_vtk.vtkXMLUnstructuredGridWriter | _vtk.vtkUnstructuredGridWriter],
         ]
@@ -3580,7 +3569,8 @@ def cell_coords(
         else:
             if isinstance(coords[0], np.ndarray):
                 return np.stack(coords, axis=1)
-            return np.asanyarray(coords)
+            else:
+                return np.asanyarray(coords)
 
     def neighbors(self, ind: int | VectorLike[int], rel: str = 'connectivity') -> list[int]:
         """Return the indices of neighboring cells.

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR claims a 0.47 deprecation cleanup, mypy 1.16 bump, and associated error fixes, which correspond to the widespread removal of obsolete type ignores, updated typing patterns, version pin changes, and added tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Although large and touching many files, the changes are consistently focused on version bumping, deprecation removal, and mypy compatibility rather than unrelated features.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Reviewers agree that the broad but coherent set of edits matches the upgrade and cleanup goals described in the PR text.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
