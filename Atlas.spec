"""Atlas AI: define el empaquetado de la aplicación con PyInstaller."""

from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files

raiz = Path(SPECPATH)
datos = collect_data_files("kernels")
datos += [
    (str(raiz / "distribucion" / "config.json"), "plantillas"),
    (str(raiz / "data" / "info.json"), "plantillas"),
    (str(raiz / "LICENSE"), "."),
]

a = Analysis(
    [str(raiz / "src" / "main.py")],
    pathex=[str(raiz)],
    datas=datos,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="Atlas", console=True)
coll = COLLECT(exe, a.binaries, a.datas, name="Atlas")
