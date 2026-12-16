"""
防毒意識宣導 - 視覺模擬示範
僅開啟一份 PDF 並顯示提示視窗，不做任何其他行為。
"""

import os
import sys
import subprocess
import platform
import tkinter as tk
from tkinter import messagebox

PDF_FILENAME = "課程講義.pdf"
TITLE = "模擬測試"
MESSAGE = (
    "這是一個模擬測試。\n\n"
    "如果是真正的木馬程式，\n"
    "你的資料現在已經外洩了。\n\n"
    "請勿點開來源不明的檔案。"
)

def get_base_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

def open_pdf(pdf_path):
    try:
        if platform.system() == "Windows":
            os.startfile(pdf_path)
        elif platform.system() == "Darwin":
            subprocess.Popen(["open", pdf_path])
        else:
            subprocess.Popen(["xdg-open", pdf_path])
    except Exception:
        pass

def show_warning():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    messagebox.showwarning(TITLE, MESSAGE)
    root.destroy()

def main():
    base = get_base_dir()
    pdf_path = os.path.join(base, PDF_FILENAME)
    if os.path.exists(pdf_path):
        open_pdf(pdf_path)
    show_warning()

if __name__ == "__main__":
    main()0
