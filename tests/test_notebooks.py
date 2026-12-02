from pathlib import Path
import os
import nbformat
import pytest
import matplotlib
matplotlib.use("Agg")

ROOT=Path(__file__).resolve().parents[1]
NOTEBOOKS=sorted((ROOT/"notebooks").glob("[0-9][0-9]_*.ipynb"))
def test_inventory():
    assert len(NOTEBOOKS)==16

@pytest.mark.parametrize("path",NOTEBOOKS,ids=lambda p:p.stem)
def test_notebook_cells(path,monkeypatch):
    if path.name.startswith("14_"):pytest.importorskip("torch")
    monkeypatch.chdir(ROOT)
    nb=nbformat.read(path,as_version=4);nbformat.validate(nb)
    scope={"__name__":"__main__"}
    import matplotlib.pyplot as plt
    try:
        for i,cell in enumerate(nb.cells):
            if cell.cell_type=="code":exec(compile(cell.source,f"{path.name}:cell{i}","exec"),scope)
    finally:plt.close("all")
