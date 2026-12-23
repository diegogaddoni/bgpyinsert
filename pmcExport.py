from __future__ import annotations

from pythonscad import *
from pyboxbuilder import BoxType, Color, LabelMode, LidBuilder, Project, PatternBuilder, PatternType, export, StackableMode, stack, columns, rows, FingerCut, run, LabelFinial, ScoopSide
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING

from pybosl2.shapes3d import Bosl2Solid

MMU = "mmu"
SINGLE = "single"

class pmcExport(Project):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def write_piece(
        self,
        label: str,
        part: str,
        mode: str,
        solid: Bosl2Solid | None = None,
        inserts: list[Bosl2Solid] | None = None,
        size: tuple[float, float, float] | None = None,
        fingerprint: str = "",
        force: bool = False,
        geometry_check: bool = True,
    ) -> str | None:
        """Export one piece, skipping the write when nothing about it changed.

        Args:
            label: Box label.
            part: "body" or "lid".
            mode: "mmu" or "single".
            solid: The main geometry. There must be some: see Raises.
            inserts: Positive coloured inserts. Kept as separate objects in mmu
                mode and unioned into `solid` in single mode (T068a).
            size: Bounding box to record when it cannot be measured from `solid`.
            fingerprint: Digest of the description this piece was built from,
                recorded beside the file for the next run to compare against.
            force: Rewrite even when the geometry on disk already matches.
            geometry_check: Compare the shape (bounding box + volume) against the
                file already on disk and skip when they agree. Defaults to True so
                metadata or description changes with invariant geometry do not
                rewrite 3MF files.

        Returns:
            The relative path if written, None if skipped.

        Raises:
            RuntimeError: If the piece has no geometry to write, or if the
                backend accepts it and produces no file.
            MissingDependencyError: If the geometry backend is not installed.

        Note:
            Whether a write is *needed* is :meth:`is_current`'s decision, taken
            before the geometry is built. This writes what it is given — but it
            also re-measures the geometry on disk first, so a piece whose bytes
            changed without its shape changing is not rewritten.

        """
        path = self.path_for(label, part, mode)
        path.parent.mkdir(parents=True, exist_ok=True)

        payload = self._compose(solid, inserts, mode)
        measured = _measure(payload) or size
        if measured is not None:
            self.state.bounds.append(
                PieceBounds(label=f"{label}_{part}", size=measured, mode=mode)
            )

        # Keep the .3mf suffix on the temp file — the exporter picks its format
        # from the extension and silently falls back to STL without it.
        candidate = path.with_name(f".{path.stem}.tmp.3mf")
        wrote_candidate = _export_3mf(payload, candidate)

        if not wrote_candidate:
            # Nothing to write. This used to touch an empty file and report it
            # as exported, which is the failure mode a user cannot see: a tree
            # full of 0-byte 3MFs and an export that said it succeeded
            # (FR-000h). A lidless box never gets here — `write_box` guards the
            # lid on `has_lid` — so an empty piece is a box that failed to build.
            candidate.unlink(missing_ok=True)
            raise RuntimeError(
                f"{label} {part} built no geometry, so {path.name} would be an "
                "empty file. A box that cannot be built must say so rather than "
                "exporting nothing."
            )

        # The fingerprint is the fast path; this is the honest one. The bytes
        # OpenSCAD writes are not deterministic (e.g. CreationDate, UUIDs, zip
        # headers, solver retriangulations), so compare the shape itself —
        # bounding box and volume — against the file already on disk and leave
        # it alone when they agree.
        if (
            geometry_check
            and not force
            and path.exists()
            and same_geometry(read_3mf_geometry(candidate), read_3mf_geometry(path))
        ):
            candidate.unlink(missing_ok=True)
            fp.record(path, fingerprint)
            self.state.skipped.append(self.relative(path))
            return None

        candidate.replace(path)
        fp.record(path, fingerprint)
        self.state.written.append(self.relative(path))
        return self.relative(path)

    def write_box(
        self,
        label: str,
        body: Bosl2Solid | None = None,
        lid: Bosl2Solid | None = None,
        body_inserts: list[Bosl2Solid] | None = None,
        lid_inserts: list[Bosl2Solid] | None = None,
        size: tuple[float, float, float] | None = None,
        has_lid: bool = True,
    ) -> list[str]:
        """Export a box's body and (optionally) lid in both colour modes."""
        out = []
        for mode in (MMU, SINGLE):
            written = self.write_piece(label, "body", mode, body, body_inserts, size)
            if written:
                out.append(written)
            if has_lid:
                written = self.write_piece(label, "lid", mode, lid, lid_inserts, size)
                if written:
                    out.append(written)
        return out

    def _pmc_export(self, label: str, part: str, mode: str, solid: Bosl2Solid | None = None, inserts: list[Bosl2Solid] | None = None, size: tuple[float, float, float] | None = None, fingerprint: str = "", force: bool = False, geometry_check: bool = True) -> str | None:
        """Export one piece"""
        #return self.write_piece(label, part, mode, solid, inserts, size, fingerprint, force, geometry_check)
        

    def _export_3mf(payload: Bosl2Solid | list[Bosl2Solid] | None, path: Path) -> bool:
        """Write a 3MF file.

        Args:
            payload: The solid, or the list of them that make up one piece.
            path: Where to write it.

        Returns:
            ``False`` when there was **nothing to write** — a lidless type's lid,
            or a piece whose geometry came back empty. That is the only false this
            returns: a backend that is missing, or a write that fails, raises.

        Raises:
            MissingDependencyError: If the geometry backend is not installed.
            RuntimeError: If the write is attempted and produces no file.

        """
        if payload is None:
            return False

        solids = payload if isinstance(payload, list) else [payload]
        if not solids:
            return False

        # Not imported at module scope: the FFI is only needed once there is
        # something to write, and a project that builds but never exports should
        # not require it. Missing at this point is fatal, though — the caller asked
        # for a file, and the alternative was reporting success having written none.
        export = require("openscad", f"write {path.name}").export

        from pybosl2.shapes3d.base import CsgSolid

        # Mesh each SdfSolid individually via `.to_csg()` so multi-color MMU parts
        # keep their separate colors in the exported 3MF.
        csg_solids: list[Bosl2Solid] = []
        for solid in solids:
            if isinstance(solid, CsgSolid):
                csg_solids.append(solid)
            elif hasattr(solid, "to_csg"):
                csg_solids.append(solid.to_csg())
            else:
                csg_solids.append(solid)

        combined = csg_solids[0]
        for solid in csg_solids[1:]:
            combined = combined | solid
        # `export` only takes native PyOpenSCAD objects; `.shape` is how a
        # pybosl2 wrapper crosses that boundary.
        export(combined.shape if isinstance(combined, CsgSolid) else combined, str(path))
        if not path.exists():
            raise RuntimeError(
                f"exporting {path} reported success but wrote no file. "
                "The geometry backend accepted the solid and produced nothing."
            )
        return True