import customtkinter as ctk

# ── Theme ──────────────────────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

BG_DARK     = "#1a1a2e"
BG_PANEL    = "#16213e"
BG_INPUT    = "#0d1b2a"
ACCENT      = "#e94560"
ACCENT_DIM  = "#c0392b"
BORDER      = "#0f3460"
TEXT_WHITE  = "#ffffff"
TEXT_MUTED  = "#8892b0"
TEXT_LABEL  = "#ccd6f6"
TEXT_GRAY   = "#4a5568"
GREEN       = "#28c840"

# ── App Window ─────────────────────────────────────────────────────────────────
app = ctk.CTk()
app.title("Vowel / Consonant Checker")
app.geometry("480x780")
app.resizable(False, False)
app.configure(fg_color=BG_DARK)

# ── Title Bar ──────────────────────────────────────────────────────────────────
title_bar = ctk.CTkFrame(app, fg_color=BG_PANEL, corner_radius=0, height=42)
title_bar.pack(fill="x", padx=24, pady=(24, 0))
title_bar.pack_propagate(False)

dots_frame = ctk.CTkFrame(title_bar, fg_color="transparent")
dots_frame.pack(side="left", padx=12, pady=12)

for color in ("#ff5f57", "#febc2e", "#28c840"):
    dot = ctk.CTkLabel(dots_frame, text="  ", width=14, height=14,
                       fg_color=color, corner_radius=7)
    dot.pack(side="left", padx=3)

title_label = ctk.CTkLabel(
    title_bar, text="Vowel / Consonant Checker",
    font=ctk.CTkFont(family="Segoe UI", size=11),
    text_color=TEXT_MUTED
)
title_label.pack(side="left", padx=6)

# ── Main Panel ─────────────────────────────────────────────────────────────────
panel = ctk.CTkFrame(app, fg_color=BG_PANEL, corner_radius=0)
panel.pack(fill="both", expand=True, padx=24, pady=(0, 0))

inner = ctk.CTkFrame(panel, fg_color="transparent")
inner.pack(fill="both", expand=True, padx=28, pady=24)

# ── Header ─────────────────────────────────────────────────────────────────────
header_icon = ctk.CTkLabel(
    inner, text="Aa", width=60, height=60,
    font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
    fg_color=ACCENT, corner_radius=14, text_color=TEXT_WHITE
)
header_icon.pack(pady=(0, 10))

ctk.CTkLabel(
    inner, text="Letter Checker",
    font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
    text_color=TEXT_WHITE
).pack()

ctk.CTkLabel(
    inner, text="Identify vowels and consonants instantly",
    font=ctk.CTkFont(family="Segoe UI", size=11),
    text_color=TEXT_MUTED
).pack(pady=(2, 18))

# ── Input Label ────────────────────────────────────────────────────────────────
ctk.CTkLabel(
    inner, text="ENTER A LETTER OR WORD",
    font=ctk.CTkFont(family="Segoe UI", size=9, weight="bold"),
    text_color=TEXT_LABEL, anchor="w"
).pack(fill="x", pady=(0, 4))

# ── Input Entry ────────────────────────────────────────────────────────────────
entry_var = ctk.StringVar()
entry = ctk.CTkEntry(
    inner, textvariable=entry_var,
    placeholder_text="e.g.  A, b, Apple...",
    font=ctk.CTkFont(family="Segoe UI", size=13),
    fg_color=BG_INPUT, border_color=BORDER, border_width=1,
    text_color=TEXT_WHITE, placeholder_text_color=TEXT_GRAY,
    corner_radius=12, height=46
)
entry.pack(fill="x")

ctk.CTkLabel(
    inner, text="Type a single letter or a full word to analyze",
    font=ctk.CTkFont(family="Segoe UI", size=9),
    text_color=TEXT_GRAY, anchor="w"
).pack(fill="x", pady=(3, 14))

# ── Mode Toggle ────────────────────────────────────────────────────────────────
ctk.CTkLabel(
    inner, text="CHECK MODE",
    font=ctk.CTkFont(family="Segoe UI", size=9, weight="bold"),
    text_color=TEXT_LABEL, anchor="w"
).pack(fill="x", pady=(0, 4))

mode_frame = ctk.CTkFrame(inner, fg_color="transparent")
mode_frame.pack(fill="x", pady=(0, 16))
mode_frame.columnconfigure((0, 1), weight=1)

mode_var = ctk.StringVar(value="letter")

btn_letter = ctk.CTkButton(
    mode_frame, text="Single Letter",
    font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
    fg_color=ACCENT, hover_color=ACCENT_DIM,
    text_color=TEXT_WHITE, corner_radius=12, height=40,
    command=lambda: mode_var.set("letter")
)
btn_letter.grid(row=0, column=0, padx=(0, 6), sticky="ew")

btn_word = ctk.CTkButton(
    mode_frame, text="Full Word",
    font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
    fg_color=BG_INPUT, hover_color=BORDER,
    text_color=TEXT_MUTED, corner_radius=12, height=40,
    border_width=1, border_color=BORDER,
    command=lambda: mode_var.set("word")
)
btn_word.grid(row=0, column=1, padx=(6, 0), sticky="ew")

# ── Check Button ───────────────────────────────────────────────────────────────
check_btn = ctk.CTkButton(
    inner, text="⚡  Check Character",
    font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
    fg_color=ACCENT, hover_color=ACCENT_DIM,
    text_color=TEXT_WHITE, corner_radius=12, height=48
)
check_btn.pack(fill="x", pady=(0, 16))

# ── Result Card ────────────────────────────────────────────────────────────────
result_card = ctk.CTkFrame(inner, fg_color=BG_INPUT, corner_radius=16)
result_card.pack(fill="x")

result_inner = ctk.CTkFrame(result_card, fg_color="transparent")
result_inner.pack(fill="x", padx=16, pady=14)

# Result header row
result_header = ctk.CTkFrame(result_inner, fg_color="transparent")
result_header.pack(fill="x", pady=(0, 10))

ctk.CTkLabel(
    result_header, text="RESULT",
    font=ctk.CTkFont(family="Segoe UI", size=9, weight="bold"),
    text_color=TEXT_MUTED
).pack(side="left")

detected_badge = ctk.CTkLabel(
    result_header, text="✓  Detected",
    font=ctk.CTkFont(family="Segoe UI", size=9, weight="bold"),
    fg_color="#0d2b12", text_color=GREEN,
    corner_radius=10, padx=8, pady=2
)
detected_badge.pack(side="right")

# Letter + type row
letter_row = ctk.CTkFrame(result_inner, fg_color="transparent")
letter_row.pack(fill="x", pady=(0, 12))

letter_box = ctk.CTkLabel(
    letter_row, text="A", width=64, height=64,
    font=ctk.CTkFont(family="Segoe UI", size=32, weight="bold"),
    fg_color="#2a1020", text_color=ACCENT, corner_radius=14
)
letter_box.pack(side="left")

type_col = ctk.CTkFrame(letter_row, fg_color="transparent")
type_col.pack(side="left", padx=14)

result_type_label = ctk.CTkLabel(
    type_col, text="Vowel",
    font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
    text_color=TEXT_WHITE, anchor="w"
)
result_type_label.pack(anchor="w")

result_sub_label = ctk.CTkLabel(
    type_col, text="English alphabet · Position 1",
    font=ctk.CTkFont(family="Segoe UI", size=10),
    text_color=TEXT_MUTED, anchor="w"
)
result_sub_label.pack(anchor="w")

# Info grid (2x2)
grid_frame = ctk.CTkFrame(result_inner, fg_color="transparent")
grid_frame.pack(fill="x")
grid_frame.columnconfigure((0, 1), weight=1)

info_data = [
    ("TYPE",    "Vowel 🔵",  ACCENT,      0, 0),
    ("CASE",    "Uppercase", TEXT_LABEL,  0, 1),
    ("ASCII",   "65",        TEXT_LABEL,  1, 0),
    ("UNICODE", "U+0041",    TEXT_LABEL,  1, 1),
]

for title, value, val_color, row, col in info_data:
    cell = ctk.CTkFrame(grid_frame, fg_color=BG_PANEL, corner_radius=10)
    cell.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")
    ctk.CTkLabel(cell, text=title,
                 font=ctk.CTkFont(family="Segoe UI", size=8),
                 text_color=TEXT_GRAY).pack(anchor="w", padx=10, pady=(8, 0))
    ctk.CTkLabel(cell, text=value,
                 font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
                 text_color=val_color).pack(anchor="w", padx=10, pady=(2, 8))

# ── Vowels Reference Row ───────────────────────────────────────────────────────
vowel_row = ctk.CTkFrame(inner, fg_color="transparent")
vowel_row.pack(fill="x", pady=(14, 0))

ctk.CTkLabel(
    vowel_row, text="Vowels:",
    font=ctk.CTkFont(family="Segoe UI", size=9),
    text_color=TEXT_GRAY
).pack(side="left")

for v in ["A", "E", "I", "O", "U"]:
    ctk.CTkLabel(
        vowel_row, text=v, width=28, height=28,
        font=ctk.CTkFont(family="Segoe UI", size=10, weight="bold"),
        fg_color="#2a1020", text_color=ACCENT, corner_radius=8
    ).pack(side="right", padx=2)

# ── Footer Tag ─────────────────────────────────────────────────────────────────
ctk.CTkLabel(
    app, text="Built with CustomTkinter · Python GUI",
    font=ctk.CTkFont(family="Segoe UI", size=9),
    text_color=TEXT_GRAY
).pack(pady=(8, 18))

# ── Run ────────────────────────────────────────────────────────────────────────
app.mainloop()