import time
import customtkinter as ctk

LV = {
  "ok": "#10b981",     # Emerald
  "info": "#38bdf8",   # Sky blue
  "warn": "#f59e0b",   # Amber
  "alert": "#f43f5e"   # Rose / Crimson
}

class UpdatesPanel(ctk.CTkFrame):
  def __init__(self, p):
    super().__init__(p, width=340, fg_color="#080d1a", border_width=1, border_color="#1c2d4a", corner_radius=10)
    self.pack_propagate(False)
    
    header = ctk.CTkFrame(self, fg_color="transparent")
    header.pack(fill="x", padx=14, pady=(12, 6))
    
    ctk.CTkLabel(
      header, 
      text="// TELEMETRY & ALERTS", 
      text_color="#00f2fe", 
      font=ctk.CTkFont(family="Consolas", size=13, weight="bold")
    ).pack(side="left")
    
    self.badge = ctk.CTkLabel(
      header, 
      text="LIVE", 
      text_color="#10b981", 
      fg_color="#064e3b", 
      corner_radius=4, 
      font=ctk.CTkFont(family="Consolas", size=10, weight="bold"),
      padx=6,
      pady=2
    )
    self.badge.pack(side="right")

    self.tb = ctk.CTkTextbox(
      self, 
      font=ctk.CTkFont(family="Consolas", size=11), 
      fg_color="#050811", 
      text_color="#cbd5e1", 
      wrap="word", 
      border_width=1, 
      border_color="#1c2d4a",
      corner_radius=8
    )
    self.tb.pack(fill="both", expand=True, padx=10, pady=(0, 10))
    
    for k, c in LV.items():
      self.tb.tag_config(k, foreground=c)
    self.tb.configure(state="disabled")

  def add(self, m, lv="info"):
    t = time.strftime("%H:%M:%S")
    self.tb.configure(state="normal")
    prefix = "»"
    if lv == "alert":
      prefix = "✖ [BREACH]"
    elif lv == "warn":
      prefix = "▲ [WARN]"
    elif lv == "ok":
      prefix = "✔ [OK]"
    elif lv == "info":
      prefix = "ℹ [INFO]"
      
    self.tb.insert("end", f"[{t}] {prefix} {m}\n", lv)
    n = int(self.tb.index("end-1c").split(".")[0])
    if n > 500:
      self.tb.delete("1.0", f"{n - 500}.0")
    self.tb.configure(state="disabled")
    self.tb.see("end")

  def clear(self):
    self.tb.configure(state="normal")
    self.tb.delete("1.0", "end")
    self.tb.configure(state="disabled")
