import os
import subprocess
import sys
import tkinter as tk
from tkinter.scrolledtext import ScrolledText

from models import Measurement
from config import ALERT_TEMP

FOLDER = os.path.dirname(os.path.abspath(__file__))


def show(text):
    output.insert("end", text + "\n\n")
    output.see("end")


def add():
    try:
        t = float(temp.get())
        h = float(hum.get())
    except ValueError:
        show("Қате: температура мен ылғалдылық сан болуы керек")
        return
    m = Measurement(city.get(), t, h)
    text = str(m).replace("влажность", "ылғалдылық")
    if hasattr(m, "is_hot"):
        hot = "иә" if m.is_hot() else "жоқ"
        text += f"\nКүн ыстық па: {hot}"
    status = "ДАБЫЛ" if t > ALERT_TEMP else "қалыпты"
    show(text + f"\nШекті мән {ALERT_TEMP} °C: {status}")


def run(command):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(command, cwd=FOLDER, env=env, capture_output=True,
                          text=True, encoding="utf-8", errors="replace")


def tests():
    if not os.path.exists(os.path.join(FOLDER, "tests.py")):
        show("tests.py файлы әлі жоқ")
        return
    r = run([sys.executable, "tests.py"])
    if r.returncode == 0:
        show("Барлық тесттер сәтті өтті")
    else:
        show("Тест қатесі:\n" + r.stderr)


def history():
    r = run(["git", "log", "--graph", "--oneline", "--all"])
    show("Git тарихы:\n" + r.stdout + r.stderr)


root = tk.Tk()
root.title("12-нұсқа: Метеостанция")
root.geometry("700x600")


def field(label, value):
    tk.Label(root, text=label).pack()
    entry = tk.Entry(root, width=30)
    entry.insert(0, value)
    entry.pack()
    return entry


city = field("Қала", "Тайынша")
temp = field("Температура, °C", "34")
hum = field("Ылғалдылық, %", "40")

tk.Button(root, text="Өлшем қосу", command=add).pack(pady=5)
tk.Button(root, text="Тесттерді іске қосу", command=tests).pack()
tk.Button(root, text="Git тарихы", command=history).pack(pady=5)

output = ScrolledText(root, height=20)
output.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()