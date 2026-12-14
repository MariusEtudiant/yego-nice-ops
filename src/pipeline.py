import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PY = sys.executable
DBT = pathlib.Path(PY).with_name("dbt.exe" if sys.platform == "win32" else "dbt")


def step(title: str, cmd: list[str], cwd: pathlib.Path = ROOT) -> None:
    print(f"\n=== {title} ===", flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


if __name__ == "__main__":
    step("Suivi des vehicules", [PY, "src/track_vehicles.py"])
    step("dbt build", [str(DBT), "build", "--profiles-dir", "."], cwd=ROOT / "transform")
    step("Note d'analyse", [PY, "src/build_report.py"])
    step("Rapport LaTeX (anglais)", [PY, "src/build_latex.py"])
    step("Export du schema en etoile (Power BI, API)", [PY, "src/export_bi.py"])
    step("Modele Power BI (TMDL)", [PY, "powerbi/generate_tmdl.py"])
