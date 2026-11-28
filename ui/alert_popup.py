import customtkinter as ctk

class AlertPopup(ctk.CTkToplevel):
  def __init__(self, app, d, n=0):
    super().__init__(app)
    self.title("ALERT")
    self.configure(fg_color="#1a0b0d")
    x = app.winfo_rootx() + app.winfo_width() // 2 - 180 + n * 26
    y = app.winfo_rooty() + 110 + n * 26
    self.geometry(f"360x250+{x}+{y}")
    self.resizable(False, False)
    self.attributes("-topmost", True)
    ctk.CTkLabel(self, text="INTRUDER DETECTED!", text_color="#ff4d4d", font=ctk.CTkFont(size=22, weight="bold")).pack(pady=(18, 2))
    ctk.CTkLabel(self, text="HIGH PRIORITY ALERT", text_color="#ffa028", font=ctk.CTkFont(size=13, weight="bold")).pack()
    m = ctk.CTkFont(family="Consolas", size=13)
    rows = [("Detected by", f"Robot {d['rid']}"), ("Location", f"Zone {d['zone']}"), ("Intruder ID", d["iid"]), ("Time", d["ts"]), ("Fleet alert", "Broadcast initiated")]
    fr = ctk.CTkFrame(self, fg_color="transparent")
    fr.pack(pady=12, padx=24, fill="x")
    for i, (k, v) in enumerate(rows):
      ctk.CTkLabel(fr, text=k, text_color="#8b949e", font=m, anchor="w").grid(row=i, column=0, sticky="w")
      ctk.CTkLabel(fr, text=v, text_color="#f0f6fc", font=m, anchor="e").grid(row=i, column=1, sticky="e", padx=(16, 0))
    fr.grid_columnconfigure(1, weight=1)
    ctk.CTkButton(self, text="DISMISS", command=self.close, fg_color="#b62324", hover_color="#da3633", width=120).pack()
    self.after(6000, self.close)

  def close(self):
    try:
      self.destroy()
    except Exception:
      pass
