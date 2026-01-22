import core
import os
import tkinter as tk
from tkinter.filedialog import askopenfilename
from tkinter import messagebox
from pathlib import Path
import pandas as pd
import numpy as np


def run(file_path: str, download: str) -> str:
    """Process the transcript PDF at `file_path` and write an Excel to `download`.

    Returns the path to the written Excel file.
    """
    reader = core.Reader(file_path)
    reader.read_all()

    if len(reader.courses_list) != len(reader.grades_list):
        raise ValueError('Regex value error, cannot find all corresponding courses and grades.')

    unique_list = reader.get_unique_list(reader.courses_list)
    hash_grade = reader.get_hashed_grade_list(unique_list, reader.courses_list)

    p = core.Process(4)
    avg_list = p.cal_avg(hash_grade)
    gpa_list = p.cal_gpa(avg_list)

    np.warnings.filterwarnings('ignore', category=np.VisibleDeprecationWarning)
    compiled_array = np.column_stack((unique_list, hash_grade, avg_list, gpa_list))

    df = pd.DataFrame(compiled_array)
    filename = Path(file_path).stem
    filepath = os.path.join(download, f"{filename}.xlsx")
    df.to_excel(filepath, index=False, header=["Course Name", "Grades", "Average", "GPA"], engine='openpyxl')

    return filepath


if __name__ == "__main__":
    # Minimal GUI file picker; provide clear behavior if canceled.
    tk.Tk().withdraw()
    file = askopenfilename(filetypes=[("PDF files", "*.pdf"), ("All files", "*")])
    if not file:
        messagebox.showinfo("Cancelled", "No file selected. Exiting.")
        raise SystemExit(0)

    try:
        downloadpath = str(Path.home() / "Downloads")
        filepath = run(file, downloadpath)
        messagebox.showinfo("Complete!", f"{Path(file).name} has been processed.\nOutput: {filepath}")
    except ValueError as e:
        messagebox.showerror("Processing error", str(e))
    except Exception as e:
        messagebox.showerror("Unexpected error", str(e))