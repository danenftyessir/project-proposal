"""Salin hasil build proposal ke folder Google Drive bersama "TA1 - Proposal".

Membutuhkan Google Drive for desktop yang masuk dengan akun yang memiliki
folder "TA1 - Proposal" (akun std.stei.itb.ac.id). Drive for desktop
memasang My Drive sebagai drive virtual, biasanya `G:\\My Drive`.

Berkas ditimpa di tempat (bukan dihapus lalu dibuat ulang), sehingga Google
Drive mencatatnya sebagai versi baru dari berkas yang sama: link dan hak
akses tetap. Berkas yang isinya tidak berubah dilewati agar tidak muncul
versi kosong.

Pemakaian:
    python tools/sync_drive.py            # salin berkas yang berubah
    python tools/sync_drive.py --dry-run  # hanya tampilkan rencana
    python tools/sync_drive.py --drive-root "G:/My Drive/TA1 - Proposal"
    python tools/sync_drive.py --data     # juga salin PDF RAJAL/RANAP dari RSIA-source

Opsi --data hanya membaca RSIA-source/ (tidak mengubah, memindahkan, atau
mengekstrak apa pun di sana). Subfolder tanggal (misalnya 02-05) dibuat di
Drive bila belum ada. Berkas RAJAL.zip dan RANAP.zip tidak disalin karena
isinya sama dengan folder RAJAL/ dan RANAP/.

Lokasi folder Drive juga bisa diatur lewat variabel lingkungan
TA1_DRIVE_ROOT.
"""

from __future__ import annotations

import argparse
import filecmp
import os
import shutil
import string
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRIVE_FOLDER = "TA1 - Proposal"
PREFIX = "13523136-Proposal-IF4091-Capstone-Individu-2026-Draft"
ME = "Capstone Individual/13523136 - Danendra Shafi Athallah"

# berkas lokal (relatif ke repo) -> folder tujuan (relatif ke "TA1 - Proposal")
MAPPING: list[tuple[str, str]] = []
for n, roman in zip(range(1, 5), ["I", "II", "III", "IV"]):
    for ext in ("docx", "pdf"):
        MAPPING.append((f"modular/TA1 bab {n}.{ext}", f"{ME}/Modular/Bab {roman}"))
for suffix in ("Bab1-Bab2", "Bab1-Bab2-Bab3", "Bab1-Bab2-Bab3-Bab4"):
    for ext in ("docx", "pdf"):
        MAPPING.append((f"{PREFIX}-{suffix}.{ext}", f"{ME}/Proposal Lengkap/Draft"))
MAPPING.append((".scratch/drive/README.md", "."))

RAW = "Data/Data Mentah RSIA"
DATA_DIRS = [("RSIA-source/RAJAL", f"{RAW}/Rawat Jalan"), ("RSIA-source/RANAP", f"{RAW}/Rawat Inap")]


def data_mapping(drive: Path) -> list[tuple[str, str]]:
    """Pasangan berkas data per subfolder tanggal; folder tanggal dibuat bila perlu."""
    pairs: list[tuple[str, str]] = []
    for local_dir, dest_dir in DATA_DIRS:
        base = ROOT / local_dir
        if not (drive / dest_dir).is_dir():
            continue  # dilaporkan sebagai peringatan oleh main()
        for f in sorted(base.rglob("*")):
            if f.is_file():
                rel_parent = f.parent.relative_to(base).as_posix()
                dest = dest_dir if rel_parent == "." else f"{dest_dir}/{rel_parent}"
                pairs.append((f.relative_to(ROOT).as_posix(), dest))
    return pairs


def find_drive_root(explicit: str | None) -> Path:
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit))
    if os.environ.get("TA1_DRIVE_ROOT"):
        candidates.append(Path(os.environ["TA1_DRIVE_ROOT"]))
    for letter in string.ascii_uppercase[3:]:  # D: sampai Z:
        candidates.append(Path(f"{letter}:/My Drive/{DRIVE_FOLDER}"))
    for path in candidates:
        if path.is_dir():
            return path
    sys.exit(
        f'Folder "{DRIVE_FOLDER}" tidak ditemukan. Pastikan Google Drive for desktop '
        "sudah berjalan dan masuk dengan akun pemilik folder, atau berikan lokasinya "
        "lewat --drive-root atau TA1_DRIVE_ROOT."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--drive-root", help='lokasi folder "TA1 - Proposal" di drive virtual')
    parser.add_argument("--dry-run", action="store_true", help="tampilkan rencana tanpa menyalin")
    parser.add_argument("--data", action="store_true", help="salin juga PDF RAJAL/RANAP dari RSIA-source")
    args = parser.parse_args()

    drive = find_drive_root(args.drive_root)
    print(f"Folder Drive: {drive}")

    copied = skipped = 0
    problems: list[str] = []
    mapping = list(MAPPING)
    data_targets: set[str] = set()
    if args.data:
        for _, dest_dir in DATA_DIRS:
            if not (drive / dest_dir).is_dir():
                problems.append(f"folder Drive tidak ada: {dest_dir}")
        data_pairs = data_mapping(drive)
        data_targets = {d for _, d in data_pairs}
        mapping += data_pairs
    for local_rel, dest_rel in mapping:
        src = ROOT / local_rel
        dest_dir = drive / dest_rel
        dest = dest_dir / src.name
        if not src.is_file():
            problems.append(f"berkas lokal tidak ada: {local_rel}")
            continue
        # Folder tujuan harus sudah ada: jangan membuat folder baru diam-diam
        # dengan nama yang mungkin keliru.
        if not dest_dir.is_dir():
            if dest_rel in data_targets:
                # subfolder tanggal data RSIA boleh dibuat
                if not args.dry_run:
                    dest_dir.mkdir(parents=True, exist_ok=True)
            else:
                problems.append(f"folder Drive tidak ada: {dest_rel}")
                continue
        if dest.is_file() and filecmp.cmp(src, dest, shallow=False):
            skipped += 1
            continue
        action = "perbarui" if dest.exists() else "baru"
        print(f"  [{action}] {local_rel} -> {dest_rel}/")
        if not args.dry_run:
            # copyfile menulis ke berkas yang sama (truncate), tidak menghapusnya,
            # sehingga ID berkas di Drive dan link yang sudah dibagikan tetap.
            shutil.copyfile(src, dest)
        copied += 1

    verb = "akan disalin" if args.dry_run else "disalin"
    print(f"{copied} berkas {verb}, {skipped} tidak berubah.")
    for p in problems:
        print(f"PERINGATAN: {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
