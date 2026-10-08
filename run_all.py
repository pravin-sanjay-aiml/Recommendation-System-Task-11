"""Run every Task 11 notebook top-to-bottom (in order) and finish with the scorecard.
Usage:  python run_all.py          (needs: jupyter, nbconvert, pandas, numpy, scipy, scikit-learn, matplotlib)"""
import glob, subprocess, sys, shutil, pathlib

here = pathlib.Path(__file__).resolve().parent
shutil.rmtree(here / "scores", ignore_errors=True)
nbs = sorted(glob.glob(str(here / "0*.ipynb"))) + [str(here / "Task11_Scorecard.ipynb")]
for nb in nbs:
    print("running", pathlib.Path(nb).name)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace",
                    "--ExecutePreprocessor.timeout=900", nb], check=True, cwd=here)
subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", "--no-input", str(here / "Task11_Scorecard.ipynb")], check=True, cwd=here)
print("done -> open Task11_Scorecard.html / Task11_Scorecard.ipynb")
