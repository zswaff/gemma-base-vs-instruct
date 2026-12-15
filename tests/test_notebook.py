"""Run the published cells on CPU and check real output, without saving prompts or weights to Git."""

from pathlib import Path

import nbformat
from nbclient import NotebookClient


def test_notebook():
    notebook = Path(__file__).resolve().parents[1] / "playground.ipynb"
    book = nbformat.read(notebook, as_version=4)
    nbformat.validate(book)
    comparison = next(cell for cell in book.cells if cell.id == "compare")
    # Run the unmodified default first, then exercise both form choices in the same kernel.
    chat = nbformat.v4.new_code_cell('compare(prompt, "Plain vs chat")')
    example = nbformat.v4.new_code_cell('compare("What is the capital of Japan?", "Give an example")')
    book.cells.extend([chat, example])
    NotebookClient(book, timeout=420, kernel_name="python3").execute()

    for cell, labels in [
        (comparison, ("Base · Plain text", "Instruct · Plain text")),
        (chat, ("Instruct · Plain text", "Instruct · Chat template")),
        (example, ("Base · Question only", "Base · With an example")),
    ]:
        html = "".join(out.get("data", {}).get("text/html", "") for out in cell.outputs)
        assert all(label in html for label in labels), labels
        assert html.count("GENERATED TEXT") == 2 and "(No visible text)" not in html
        assert html.count("&lt;bos&gt;") == 2
        if cell is chat:
            assert html.count("&lt;start_of_turn&gt;") == 2
            assert html.count("&lt;end_of_turn&gt;") == 1
        if cell is example:
            assert html.count("What is the capital of Japan?") == 2
            assert html.count("What is the capital of Italy?") == 1
        print("Passed", " / ".join(labels))


if __name__ == "__main__":
    test_notebook()
