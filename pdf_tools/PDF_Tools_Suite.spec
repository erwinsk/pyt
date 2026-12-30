# -*- mode: python ; coding: utf-8 -*-
# Build PDF Tools Suite (pdf_suite/main.py) dengan seluruh dependensi Python
# termasuk ocrmypdf dan archive-pdf-tools (recode_pdf) yang dibundel sebagai
# subcommand internal (`--run-tool ocrmypdf` / `--run-tool recode_pdf`).
# Jalankan spec ini dari dalam folder pdf_tools/ memakai venv proyek:
#   .venv/bin/pyinstaller --noconfirm --clean PDF_Tools_Suite.spec
# CATATAN: biner sistem (Ghostscript, Tesseract, jbig2enc, pngquant, unpaper,
# jpegoptim) TIDAK ikut dibundel dan tetap memakai alat yang terpasang di OS.

from pathlib import Path
from PyInstaller.utils.hooks import collect_all, copy_metadata

datas = []
binaries = []
hiddenimports = [
    'platformdirs',
    'optimiser',
    'sauvola',
    'importlib_resources',
    'xmltodict',
    'roman',
    'pywt',
    'ocrmypdf.__main__',
]

for pkg in ('ocrmypdf', 'internetarchivepdf', 'hocr'):
    p_datas, p_bins, p_hidden = collect_all(pkg)
    datas += p_datas
    binaries += p_bins
    hiddenimports += p_hidden

for dist_name in ('ocrmypdf', 'archive-pdf-tools', 'archive-hocr-tools', 'pikepdf', 'img2pdf', 'pdfminer.six', 'pluggy'):
    try:
        datas += copy_metadata(dist_name)
    except Exception:
        pass

recode_script = Path('.venv/bin/recode_pdf')
if recode_script.exists():
    datas.append((str(recode_script), 'bundled_scripts'))

flexiblas_dir = Path('/usr/lib64/flexiblas')
if flexiblas_dir.is_dir():
    for so_file in flexiblas_dir.glob('*.so'):
        binaries.append((str(so_file), 'flexiblas'))

a = Analysis(
    ['pdf_suite/main.py'],
    pathex=['pdf_suite'],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='PDF_Tools_Suite',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.ico'],
)
