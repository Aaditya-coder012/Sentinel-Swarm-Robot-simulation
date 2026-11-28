import math
import tkinter as tk

FN = "Consolas"
# Futuristic cyber-palette
COL = {
  "PATROL": "#00ff9c",    # Vibrant neon green
  "RECEIVED": "#ffb703",  # Amber / Warning alert
  "ALERT": "#ff2a5f"      # Intense neon crimson
}
FLS = {
  "RECEIVED": "#ffe49e", 
  "ALERT": "#ffffff"
}

class SimCanvas(tk.Canvas):
  def __init__(self, p, wd):
    super().__init__(p, bg="#050811", highlightthickness=0)
    self.wd = wd
    self.k = 1.0
    self.ox = 0.0
    self.oy = 0.0
    self.trails = True
    self.rings = True
    self.grid_lines = True
    self.bind("<Configure>", self.fit)

  def fit(self, e):
    self.k = min(e.width / self.wd.w, e.height / self.wd.h)
    self.ox = (e.width - self.wd.w * self.k) / 2
    self.oy = (e.height - self.wd.h * self.k) / 2
    self.draw()

  def X(self, x):
    return self.ox + x * self.k

  def Y(self, y):
    return self.oy + y * self.k

  def draw_grid_background(self, x0, y0, x1, y1):
    step = 40 * self.k
    # Subtle coordinate grid
    cx = x0
    while cx < x1:
      self.create_line(cx, y0, cx, y1, fill="#0d1829", width=1)
      cx += step
    cy = y0
    while cy < y1:
      self.create_line(x0, cy, x1, cy, fill="#0d1829", width=1)
      cy += step

  def draw(self):
    self.delete("all")
    wd, k, X, Y = self.wd, self.k, self.X, self.Y
    
    # Outer arena boundary & tactical background
    bx0, by0, bx1, by1 = X(0), Y(0), X(wd.w), Y(wd.h)
    self.create_rectangle(bx0, by0, bx1, by1, fill="#070c18", outline="#1b3a5b", width=2)
    
    # Grid overlay
    if self.grid_lines:
      self.draw_grid_background(bx0, by0, bx1, by1)

    # Zones with tactical HUD headers & corner markings
    for z in wd.zones:
      x0, y0, x1, y1 = z.r
      zx0, zy0, zx1, zy1 = X(x0), Y(y0), X(x1), Y(y1)
      
      # Zone bounding border
      self.create_rectangle(zx0, zy0, zx1, zy1, outline="#112d42", width=1)
      
      # Tactical corner brackets
      c_len = min(16 * k, (zx1 - zx0) * 0.2)
      self.create_line(zx0, zy0, zx0 + c_len, zy0, fill="#00f2fe", width=1.5)
      self.create_line(zx0, zy0, zx0, zy0 + c_len, fill="#00f2fe", width=1.5)
      
      self.create_line(zx1, zy1, zx1 - c_len, zy1, fill="#00f2fe", width=1.5)
      self.create_line(zx1, zy1, zx1, zy1 - c_len, fill="#00f2fe", width=1.5)

      # Zone badge header
      badge_w = 64 * k
      badge_h = 16 * k
      self.create_rectangle(zx0 + 2, zy0 + 2, zx0 + badge_w, zy0 + badge_h, fill="#0b1e33", outline="#1c476b", width=1)
      self.create_text(zx0 + 6, zy0 + 4, text=f"SECTOR {z.i:02d}", anchor="nw", fill="#38bdf8", font=(FN, max(7, int(8 * k)), "bold"))

    if not wd.robots:
      # Standby HUD message with glowing target reticle
      cx, cy = X(wd.w / 2), Y(wd.h / 2)
      self.create_oval(cx - 50, cy - 50, cx + 50, cy + 50, outline="#1b3a5b", width=1, dash=(3, 3))
      self.create_oval(cx - 30, cy - 30, cx + 30, cy + 30, outline="#00f2fe", width=1)
      self.create_line(cx - 60, cy, cx + 60, cy, fill="#1b3a5b", width=1)
      self.create_line(cx, cy - 60, cx, cy + 60, fill="#1b3a5b", width=1)
      self.create_text(cx, cy + 70, text="GRID OFFLINE // AWAITING FLEET DEPLOYMENT", fill="#38bdf8", font=(FN, 12, "bold"))
      return

    # 1. Motion trails
    if self.trails:
      for r in wd.robots:
        if len(r.tr) > 1:
          pts = [q for p in r.tr for q in (X(p[0]), Y(p[1]))]
          trail_color = "#382947" if r.st == "ALERT" else "#0c3b2e"
          self.create_line(*pts, fill=trail_color, width=1.5)

    # 2. Scanner / Detection Rings & Sensor Cones
    if self.rings:
      for r in wd.robots:
        rr = r.dr * k
        rx, ry = X(r.x), Y(r.y)
        al = r.st == "ALERT"
        rec = r.st == "RECEIVED"
        
        ring_color = "#ff2a5f" if al else ("#ffb703" if rec else "#00b4d8")
        ring_dash = (2, 2) if al else (4, 4)
        
        # Outer scanner perimeter
        self.create_oval(rx - rr, ry - rr, rx + rr, ry + rr, outline=ring_color, width=2 if al else 1, dash=ring_dash)
        
        # Heading radar ray
        hx, hy = r.hx, r.hy
        self.create_line(rx, ry, rx + hx * rr, ry + hy * rr, fill=ring_color, width=1, dash=(2, 6))

    # 3. Wave Broadcast Visual Effects (Inter-robot communication)
    for f in wd.fx:
      a = f["a"] / 1.2
      d = f["d"]
      x, y = X(d.x), Y(d.y)
      rr = (10 + 440 * a) * k
      pulse_col = "#ff2a5f" if a < 0.5 else "#ff7b72"
      
      # Expanding pulse wave
      self.create_oval(x - rr, y - rr, x + rr, y + rr, outline=pulse_col, width=max(1, round(3 * (1 - a))))
      
      # Neural comms link between robots during an alert broadcast
      if a < 0.7:
        for r in wd.robots:
          if r is not d:
            self.create_line(x, y, X(r.x), Y(r.y), fill="#ff8c00" if a < 0.3 else "#9a3412", dash=(3, 3), width=1)

    # 4. Intruders (Targets)
    for it in wd.intruders:
      x, y, s = X(it.x), Y(it.y), 10 * k
      if it.found:
        # Detected pulsating target lock ring
        pulse = 6 + 4 * math.sin(wd.t * 10)
        pr = s + pulse * k
        self.create_oval(x - pr, y - pr, x + pr, y + pr, outline="#ff2a5f", width=2)
        # Lock brackets
        b_len = 5 * k
        self.create_line(x - pr, y, x - pr + b_len, y, fill="#ff2a5f", width=2)
        self.create_line(x + pr, y, x + pr - b_len, y, fill="#ff2a5f", width=2)
        self.create_line(x, y - pr, x, y - pr + b_len, fill="#ff2a5f", width=2)
        self.create_line(x, y + pr, x, y + pr - b_len, fill="#ff2a5f", width=2)

      # Intruder diamond icon
      target_fill = "#ff2a5f" if it.found else "#e11d48"
      self.create_polygon(x, y - s, x + s, y, x, y + s, x - s, y, fill=target_fill, outline="#ffe4e6", width=1.5)
      
      # Target ID label with badge
      self.create_text(x, y + s + 10, text=f"[{it.id}]", fill="#fda4af", font=(FN, max(7, int(8 * k)), "bold"))

    # 5. Robots (Sentinels)
    for r in wd.robots:
      c = COL[r.st]
      if r.st != "PATROL" and int(wd.t * 10) % 2:
        c = FLS[r.st]
      
      x, y, cr = X(r.x), Y(r.y), r.cr * k
      
      # Robot Outer Glow & Chassis
      self.create_oval(x - cr, y - cr, x + cr, y + cr, fill="#091424", outline=c, width=2)
      
      # Directional pointer wedge
      head_x = x + r.hx * (cr + 5 * k)
      head_y = y + r.hy * (cr + 5 * k)
      self.create_line(x, y, head_x, head_y, fill=c, width=2.5)
      
      # Center power core
      core_r = max(2.5, 4 * k)
      self.create_oval(x - core_r, y - core_r, x + core_r, y + core_r, fill=c, outline="")

      # Robot ID Tag
      self.create_text(x, y - cr - 10, text=r.id, fill=c, font=(FN, max(8, int(9 * k)), "bold"))
