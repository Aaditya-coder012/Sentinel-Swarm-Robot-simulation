import time
import customtkinter as ctk
from simulation.world import World
from simulation.simulation_engine import Engine
from ui.control_panel import ControlPanel
from ui.simulation_canvas import SimCanvas
from ui.updates_panel import UpdatesPanel

class App(ctk.CTk):
  def __init__(self):
    super().__init__()
    ctk.set_appearance_mode("dark")
    self.title("SentinelSwarm - Autonomous Robot Surveillance System")
    sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
    self.geometry(f"{min(1440, sw - 40)}x{max(660, min(820, sh - 90))}")
    self.minsize(1000, 660)
    self.configure(fg_color="#010409")
    self.grid_columnconfigure(1, weight=1)
    self.grid_rowconfigure(1, weight=1)
    
    # Title Banner with sleek subheader and status indicator
    header_frame = ctk.CTkFrame(self, fg_color="transparent")
    header_frame.grid(row=0, column=0, columnspan=3, pady=(10, 8), sticky="ew", padx=16)
    header_frame.grid_columnconfigure(1, weight=1)
    
    ctk.CTkLabel(
      header_frame, 
      text="SENTINEL SWARM // AUTONOMOUS SURVEILLANCE & DEFENSE GRID", 
      text_color="#00f2fe", 
      font=ctk.CTkFont(family="Consolas", size=18, weight="bold")
    ).grid(row=0, column=0, sticky="w")
    
    self.status_tag = ctk.CTkLabel(
      header_frame,
      text="STATUS: STANDBY",
      text_color="#8b949e",
      font=ctk.CTkFont(family="Consolas", size=13, weight="bold")
    )
    self.status_tag.grid(row=0, column=2, sticky="e")

    self.wd = World()
    self.up = UpdatesPanel(self)
    self.eng = Engine(self.wd, self.up.add, self.on_alert)
    self.cp = ControlPanel(self, self)
    self.cv = SimCanvas(self, self.wd)
    self.cp.grid(row=1, column=0, sticky="ns", padx=(10, 5), pady=(0, 10))
    self.cv.grid(row=1, column=1, sticky="nsew", padx=5, pady=(0, 10))
    self.up.grid(row=1, column=2, sticky="ns", padx=(5, 10), pady=(0, 10))
    self.pa = False
    self.ls = None
    self.last = time.perf_counter()
    self.up.add("System initialized. Grid ready for fleet deployment.", "info")
    self.after(33, self.loop)

  def on_alert(self, d):
    # Sidebar alert notification without invasive modal popup windows
    self.status_tag.configure(text="STATUS: SECURITY BREACH", text_color="#ff4d4d")
    self.after(5000, lambda: self.status_tag.configure(
      text="STATUS: FLEET PATROLLING" if self.wd.robots and not self.pa else "STATUS: STANDBY",
      text_color="#00ff9c" if self.wd.robots and not self.pa else "#8b949e"
    ))

  def loop(self):
    n = time.perf_counter()
    dt = min(n - self.last, 0.1)
    self.last = n
    if not self.pa and self.wd.robots:
      self.eng.tick(dt)
      self.cv.draw()
    st = (len(self.wd.robots), len(self.wd.intruders), self.wd.al)
    if st != self.ls:
      self.ls = st
      self.cp.stat(*st)
    self.after(33, self.loop)

  def deploy(self, n, a, b, dr):
    self.wd.deploy(n, a, b, dr)
    self.up.clear()
    for r in self.wd.robots:
      self.up.add(f"{r.id} deployed in Zone {r.z.i} @ {r.v:.1f} m/s", "ok")
    self.up.add(f"Fleet of {n} robots on autonomous patrol", "info")
    self.status_tag.configure(text="STATUS: FLEET PATROLLING", text_color="#00ff9c")
    self.pa = False
    self.cp.pb.configure(text="PAUSE")
    self.cv.draw()

  def inject(self):
    if not self.wd.robots:
      self.up.add("Deploy robots first", "warn")
      return
    it, z = self.wd.spawn()
    self.up.add(f"Intruder {it.id} injected in Zone {z.i}", "warn")
    self.cv.draw()

  def inject_many(self, k):
    if not self.wd.robots:
      self.up.add("Deploy robots first", "warn")
      return
    for it, z in self.wd.spawn_many(k):
      self.up.add(f"Intruder {it.id} injected in Zone {z.i}", "warn")
    self.cv.draw()

  def toggle(self):
    self.pa = not self.pa
    self.up.add("Simulation paused" if self.pa else "Simulation resumed", "info")
    return self.pa

  def reset(self):
    self.wd.reset()
    self.pa = False
    self.status_tag.configure(text="STATUS: STANDBY", text_color="#8b949e")
    self.up.clear()
    self.up.add("Simulation reset", "info")
    self.cv.draw()
