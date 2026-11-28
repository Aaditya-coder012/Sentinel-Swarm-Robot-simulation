import customtkinter as ctk

class ControlPanel(ctk.CTkFrame):
  def __init__(self, p, app):
    super().__init__(p, width=280, fg_color="#080d1a", border_width=1, border_color="#1c2d4a", corner_radius=10)
    self.grid_propagate(False)
    self.app = app
    self.fn = ctk.CTkFont(family="Consolas", size=12)
    self.fb = ctk.CTkFont(family="Consolas", size=12, weight="bold")
    self.grid_columnconfigure((0, 1), weight=1)
    
    # Section: Fleet Deployment
    self.hd("// FLEET CONFIGURATION", 0, "#00f2fe")
    self.en = self.fld("Patrol Sentinels", "10", 1)
    self.emin = self.fld("Min Speed (m/s)", "1.0", 2)
    self.emax = self.fld("Max Speed (m/s)", "5.0", 3)
    self.edr = self.fld("Sensor Range (px)", "80", 4)
    self.btn("DEPLOY SENTINEL FLEET", self.dep, "#00838f", "#00acc1", 5)
    
    # Section: Intruder Simulation
    self.hd("// INTRUSION TESTING", 6, "#ff0055")
    self.btn("INJECT SINGLE INTRUDER", self.app.inject, "#991b1b", "#dc2626", 7)
    self.ek = self.fld("Intruder Count", "5", 8)
    self.btn("DEPLOY INTRUSION WAVE", self.rnd, "#b45309", "#d97706", 9)
    
    # Section: Simulation Controls
    self.hd("// GRID CONTROLS", 10, "#38bdf8")
    self.pb = self.btn("PAUSE", self.pz, "#1e293b", "#334155", 11, 0, 1, (14, 4))
    self.btn("RESET", self.rs, "#1e293b", "#334155", 11, 1, 1, (4, 14))
    
    self.sw1 = ctk.CTkSwitch(self, text="Motion Trails", font=self.fn, command=self.opt, progress_color="#00f2fe")
    self.sw1.select()
    self.sw1.grid(row=12, column=0, columnspan=2, sticky="w", padx=14, pady=(12, 4))
    
    self.sw2 = ctk.CTkSwitch(self, text="Radar Range", font=self.fn, command=self.opt, progress_color="#00f2fe")
    self.sw2.select()
    self.sw2.grid(row=13, column=0, columnspan=2, sticky="w", padx=14, pady=4)
    
    self.sw3 = ctk.CTkSwitch(self, text="Audio Alarm", font=self.fn, command=self.opt_sound, progress_color="#ff0055")
    self.sw3.select()
    self.sw3.grid(row=14, column=0, columnspan=2, sticky="w", padx=14, pady=4)
    
    # Status Card
    stat_card = ctk.CTkFrame(self, fg_color="#0c1527", border_width=1, border_color="#1c2d4a", corner_radius=8)
    stat_card.grid(row=15, column=0, columnspan=2, sticky="ew", padx=12, pady=(14, 8))
    
    self.sl = ctk.CTkLabel(stat_card, text="", font=self.fb, text_color="#38bdf8", justify="left")
    self.sl.pack(padx=12, pady=10, fill="x")
    
    self.stat(0, 0, 0)

  def hd(self, t, r, col="#00f2fe"):
    ctk.CTkLabel(self, text=t, font=self.fb, text_color=col).grid(row=r, column=0, columnspan=2, sticky="w", padx=14, pady=(12, 2))

  def fld(self, t, v, r):
    ctk.CTkLabel(self, text=t, font=self.fn, text_color="#94a3b8").grid(row=r, column=0, sticky="w", padx=(14, 4), pady=3)
    e = ctk.CTkEntry(self, width=80, justify="right", font=self.fn, fg_color="#050811", border_color="#1e293b", text_color="#f8fafc")
    e.insert(0, v)
    e.grid(row=r, column=1, sticky="e", padx=(4, 14), pady=3)
    return e

  def btn(self, t, cmd, fg, hv, r, c=0, cs=2, px=(14, 14)):
    b = ctk.CTkButton(self, text=t, command=cmd, fg_color=fg, hover_color=hv, font=self.fb, height=32, corner_radius=6)
    b.grid(row=r, column=c, columnspan=cs, sticky="ew", padx=px, pady=4)
    return b

  def dep(self):
    try:
      n = int(self.en.get())
      a = float(self.emin.get())
      b = float(self.emax.get())
      d = float(self.edr.get())
    except ValueError:
      self.app.up.add("Invalid deployment parameters", "warn")
      return
    if not 1 <= n <= 40 or a <= 0 or b < a or not 10 <= d <= 300:
      self.app.up.add("Requirements: 1-40 sentinels, 0 < min <= max, radius 10-300", "warn")
      return
    self.app.deploy(n, a, b, d)

  def rnd(self):
    try:
      k = int(self.ek.get())
    except ValueError:
      self.app.up.add("Invalid intruder count", "warn")
      return
    if not 1 <= k <= 50:
      self.app.up.add("Intruder count must be 1-50", "warn")
      return
    self.app.inject_many(k)

  def pz(self):
    paused = self.app.toggle()
    self.pb.configure(text="RESUME" if paused else "PAUSE")
    self.app.status_tag.configure(
      text="STATUS: PAUSED" if paused else ("STATUS: FLEET PATROLLING" if self.app.wd.robots else "STATUS: STANDBY"),
      text_color="#f59e0b" if paused else ("#00ff9c" if self.app.wd.robots else "#8b949e")
    )

  def rs(self):
    self.app.reset()
    self.pb.configure(text="PAUSE")

  def opt(self):
    self.app.cv.trails = bool(self.sw1.get())
    self.app.cv.rings = bool(self.sw2.get())
    self.app.cv.draw()

  def opt_sound(self):
    from communication.sound_effects import set_sound_enabled
    enabled = bool(self.sw3.get())
    set_sound_enabled(enabled)
    self.app.up.add(f"Audio alarm {'enabled' if enabled else 'muted'}", "info")

  def stat(self, r, i, a):
    self.sl.configure(text=f"ACTIVE FLEET : {r:>3}\nINTRUDERS    : {i:>3}\nTOTAL ALERTS : {a:>3}")
