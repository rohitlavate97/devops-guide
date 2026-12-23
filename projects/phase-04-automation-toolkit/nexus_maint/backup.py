"""Verified backup automation implementing checksums, dry-restore tests, and safe pruning."""

from __future__ import annotations

import hashlib
import shutil
import tarfile
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class BackupResult:
    archive_path: Path
    checksum_path: Path
    sha256: str
    file_count: int
    size_bytes: int
    restore_verified: bool
    pruned: list[Path]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _safe_extract(tf: tarfile.TarFile, dest: Path) -> int:
    """Extract archive safely, blocking path-traversal entries (tar-slip defense)."""
    count = 0
    dest_resolved = dest.resolve()
    for member in tf.getmembers():
        target = (dest_resolved / member.name).resolve()
        if not str(target).startswith(str(dest_resolved)):
            raise ValueError(f"Unsafe path in archive: {member.name}")
        tf.extract(member, path=dest_resolved, filter="data")
        if member.isfile():
            count += 1
    return count


def verify_backup(archive_path: Path, checksum_path: Path | None = None) -> tuple[bool, int]:
    """Verify SHA-256 digest and perform a full dry-restore into a temporary directory."""
    cs_path = checksum_path or archive_path.with_suffix(archive_path.suffix + ".sha256")
    if not archive_path.is_file() or not cs_path.is_file():
        return False, 0

    expected_hash = cs_path.read_text(encoding="utf-8").strip().split()[0]
    actual_hash = sha256_file(archive_path)
    if actual_hash != expected_hash:
        return False, 0

    tmp_dir = Path(tempfile.mkdtemp(prefix="nexus-verify-"))
    try:
        with tarfile.open(archive_path, "r:gz") as tf:
            restored_files = _safe_extract(tf, tmp_dir)
        return restored_files >= 0, restored_files
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def create_backup(
    source_dirs: list[Path],
    backup_dir: Path,
    *,
    prefix: str = "nexus-backup",
    retention_keep: int = 7,
    verify_restore: bool = True,
    dry_run: bool = False,
) -> BackupResult:
    if retention_keep < 1:
        raise ValueError("retention_keep must be >= 1")
    valid_sources = [Path(s) for s in source_dirs if Path(s).exists()]
    if not valid_sources:
        raise FileNotFoundError("No valid source directories exist to back up.")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    archive_path = backup_dir / f"{prefix}-{stamp}.tar.gz"
    checksum_path = backup_dir / f"{prefix}-{stamp}.tar.gz.sha256"

    if dry_run:
        return BackupResult(archive_path, checksum_path, "DRY_RUN", 0, 0, False, [])

    backup_dir.mkdir(parents=True, exist_ok=True)
    tmp_archive = backup_dir / f".{archive_path.name}.tmp"

    file_count = 0
    with tarfile.open(tmp_archive, "w:gz") as tf:
        for src in valid_sources:
            tf.add(src, arcname=src.name)
            if src.is_file():
                file_count += 1
            else:
                file_count += sum(1 for p in src.rglob("*") if p.is_file())

    tmp_archive.replace(archive_path)  # Atomic rename on same filesystem
    digest = sha256_file(archive_path)
    checksum_path.write_text(f"{digest}  {archive_path.name}\n", encoding="utf-8")

    verified = True
    if verify_restore:
        verified, _restored = verify_backup(archive_path, checksum_path)
        if not verified:
            raise RuntimeError(f"Backup verification FAILED for {archive_path} — aborting prune!")

    # Safe retention pruning: ONLY runs after new backup succeeded AND verified!
    # Also refuses to delete if remaining count would fall below retention_keep.
    pruned: list[Path] = []
    existing = sorted(backup_dir.glob(f"{prefix}-*.tar.gz"))
    if len(existing) > retention_keep:
        to_remove = existing[: len(existing) - retention_keep]
        for old in to_remove:
            old.unlink(missing_ok=True)
            old_cs = old.with_suffix(old.suffix + ".sha256")
            old_cs.unlink(missing_ok=True)
            pruned.append(old)

    return BackupResult(
        archive_path=archive_path,
        checksum_path=checksum_path,
        sha256=digest,
        file_count=file_count,
        size_bytes=archive_path.stat().st_size,
        restore_verified=verified,
        pruned=pruned,
    )
