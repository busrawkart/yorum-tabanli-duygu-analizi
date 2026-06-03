import os
import sys
import tkinter as tk
from tkinter import ttk
from main import predict_from_text

# --------------------------------------------------
# Sabitler ve durum
# --------------------------------------------------
PLACEHOLDER_TEXT = "Yorumunuzu buraya yazınız..."
analysis_done = False
last_text = ""
last_sentiment = ""
confidence_visible = False

# Hafif vurgu renkleri
BG_POSITIVE = "#e8f5e9"
BG_NEGATIVE = "#fdecea"
BG_NEUTRAL  = "#f2f2f2"
BG_WHITE    = "white"


# --------------------------------------------------
# PyInstaller path çözümü
# --------------------------------------------------
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # exe içi
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


# --------------------------------------------------
# Analiz (Buton + Enter)
# --------------------------------------------------
def analyze(event=None):
    global analysis_done, last_text, last_sentiment, confidence_visible

    text = text_entry.get("1.0", tk.END).strip()

    if not text or text == PLACEHOLDER_TEXT:
        result_label.config(
            text="Lütfen bir metin giriniz.",
            fg="orange",
            bg=BG_WHITE
        )
        return "break"

    status_label.config(text="Analiz ediliyor...")
    result_label.config(text="", bg=BG_WHITE)
    analysis_bar["value"] = 0
    root.update_idletasks()

    for i in range(0, 101, 4):
        analysis_bar["value"] = i
        root.update()
        root.after(8)

    sentiment, confidence = predict_from_text(text)

    if "Olumsuz" in sentiment:
        color = "red"
        bg_color = BG_NEGATIVE
        last_sentiment = "Olumsuz"
    elif "Olumlu" in sentiment:
        color = "green"
        bg_color = BG_POSITIVE
        last_sentiment = "Olumlu"
    else:
        color = "gray"
        bg_color = BG_NEUTRAL
        last_sentiment = "Nötr"

    result_label.config(
        text=f"Duygu: {sentiment}\nGüven: %{confidence:.2f}",
        fg=color,
        bg=bg_color
    )

    if not confidence_visible:
        confidence_title.pack()
        confidence_bar.pack(pady=4)
        confidence_visible = True

    confidence_bar["value"] = confidence

    analysis_bar["value"] = 0
    status_label.config(text="")

    last_text = text
    analysis_done = True

    return "break"


# --------------------------------------------------
# Tek klavye olayı
# --------------------------------------------------
def on_key_press(event):
    global analysis_done, confidence_visible

    if event.keysym == "Return":
        return

    current_text = text_entry.get("1.0", tk.END).strip()

    if current_text == PLACEHOLDER_TEXT:
        text_entry.delete("1.0", tk.END)
        text_entry.config(fg="black")
        return

    if analysis_done:
        last_text_label.config(
            text=f"Bir önceki yorum:\n{last_text} ({last_sentiment})"
        )

        text_entry.delete("1.0", tk.END)
        result_label.config(text="", bg=BG_WHITE)

        confidence_title.pack_forget()
        confidence_bar.pack_forget()
        confidence_visible = False

        analysis_done = False


# --------------------------------------------------
# GUI
# --------------------------------------------------
root = tk.Tk()
root.title("Yorum Tabanlı Duygu Analizi")
root.geometry("520x580")
root.resizable(False, False)
root.configure(bg=BG_WHITE)

# 🖼️ Pencere ikonu (PNG – STABİL)
icon = tk.PhotoImage(file=resource_path("logo.png"))
root.iconphoto(True, icon)

tk.Label(
    root,
    text="Yorum Tabanlı Duygu Analizi",
    font=("Segoe UI", 16, "bold"),
    bg=BG_WHITE
).pack(pady=10)

text_entry = tk.Text(
    root,
    height=5,
    width=58,
    font=("Segoe UI", 10),
    fg="gray"
)
text_entry.pack(pady=10)
text_entry.insert("1.0", PLACEHOLDER_TEXT)

text_entry.bind("<Return>", analyze)
text_entry.bind("<KeyPress>", on_key_press)

tk.Button(
    root,
    text="Analiz Et",
    font=("Segoe UI", 12),
    command=analyze,
    bg="#f2f2f2",
    width=22
).pack(pady=6)

status_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 10, "italic"),
    fg="gray",
    bg=BG_WHITE
)
status_label.pack(pady=2)

analysis_bar = ttk.Progressbar(
    root,
    length=320,
    maximum=100
)
analysis_bar.pack(pady=4)

result_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 14),
    bg=BG_WHITE
)
result_label.pack(pady=10)

confidence_title = tk.Label(
    root,
    text="Güven Oranı",
    font=("Segoe UI", 10),
    bg=BG_WHITE
)

confidence_bar = ttk.Progressbar(
    root,
    length=220,
    maximum=100
)

last_text_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 9),
    fg="gray",
    bg=BG_WHITE,
    wraplength=480,
    justify="left"
)
last_text_label.pack(pady=10)

tk.Label(
    root,
    text="Çıkmak için pencereyi kapatabilirsiniz.",
    font=("Segoe UI", 9),
    fg="gray",
    bg=BG_WHITE
).pack(side="bottom", pady=10)

root.mainloop()
