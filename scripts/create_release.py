import os
import sys
import shutil
import zipfile
import subprocess
from datetime import date

# =========================
# Configuration
# =========================
DATE = date.today().strftime("%Y-%m-%d")

# Paths relative to repo root (one level up from scripts/)
REPO_ROOT   = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(REPO_ROOT) == "scripts":
    REPO_ROOT = os.path.dirname(REPO_ROOT)

ZIPS = [
    ("Assetto Corsa", f"hyundai_dash_v1_ac_{DATE}.zip"),
    ("BeamNG",        f"hyundai_dash_v1_bng_{DATE}.zip"),
]

SCRIPTS_DIR = os.path.join(REPO_ROOT, "scripts")
GUI_SCRIPT  = "hdv1_gui.py"
DIST_DIR    = os.path.join(SCRIPTS_DIR, "dist")
RELEASE_DIR = os.path.join(REPO_ROOT, "release")

# =========================
# Helpers
# =========================
def make_zip(folder, zip_name):
    folder_path = os.path.join(REPO_ROOT, folder)
    out_path = os.path.join(RELEASE_DIR, zip_name)
    print(f"Zipping '{folder}' -> {out_path}")
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                abs_path = os.path.join(root, file)
                # Strip the game folder from the top, keep everything inside it
                arc_path = os.path.relpath(abs_path, start=folder_path)
                zf.write(abs_path, arc_path)
    print(f"  Done: {out_path}")

def build_exe():
    print(f"\nBuilding exe from '{GUI_SCRIPT}'...")
    result = subprocess.run(
        [sys.executable, "-m", "PyInstaller", "--onefile", "--windowed", GUI_SCRIPT],
        cwd=SCRIPTS_DIR
    )
    if result.returncode != 0:
        print("ERROR: PyInstaller failed.")
        sys.exit(1)

    exe_name = GUI_SCRIPT.replace(".py", ".exe")
    exe_name_dated = GUI_SCRIPT.replace(".py", f"_{DATE}.exe")
    src = os.path.join(DIST_DIR, exe_name)
    dst = os.path.join(RELEASE_DIR, exe_name_dated)

    if not os.path.exists(src):
        print(f"ERROR: Expected exe not found at '{src}'")
        sys.exit(1)

    os.replace(src, dst)
    print(f"  Done: {dst}")

    # Clean up PyInstaller artifacts
    print("\nCleaning up build artifacts...")
    for path in [
        DIST_DIR,
        os.path.join(SCRIPTS_DIR, "build"),
        os.path.join(SCRIPTS_DIR, GUI_SCRIPT.replace(".py", ".spec")),
    ]:
        if os.path.isdir(path):
            shutil.rmtree(path)
            print(f"  Removed: {path}")
        elif os.path.isfile(path):
            os.remove(path)
            print(f"  Removed: {path}")

# =========================
# Main
# =========================
def main():
    # Verify expected folders exist
    for folder, _ in ZIPS:
        folder_path = os.path.join(REPO_ROOT, folder)
        if not os.path.isdir(folder_path):
            print(f"ERROR: Folder '{folder_path}' not found.")
            sys.exit(1)
    if not os.path.isfile(os.path.join(SCRIPTS_DIR, GUI_SCRIPT)):
        print(f"ERROR: '{GUI_SCRIPT}' not found in '{SCRIPTS_DIR}'.")
        sys.exit(1)

    os.makedirs(RELEASE_DIR, exist_ok=True)

    for folder, zip_name in ZIPS:
        make_zip(folder, zip_name)

    build_exe()

    print(f"\nRelease ready in 'release/':")
    for f in sorted(os.listdir(RELEASE_DIR)):
        print(f"  {f}")

if __name__ == "__main__":
    main()
