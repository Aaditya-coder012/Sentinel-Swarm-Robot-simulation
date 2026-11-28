import threading
import sys
import time

# Sound alert state
SOUND_ENABLED = True

def _play_alarm():
  if not SOUND_ENABLED:
    return
  try:
    if sys.platform == "win32":
      import winsound
      # Distinct two-tone tactical security beep: high beep followed by higher alert beep
      winsound.Beep(980, 120)
      time.sleep(0.04)
      winsound.Beep(1480, 180)
    else:
      # Cross-platform terminal bell fallback
      sys.stdout.write('\a')
      sys.stdout.flush()
  except Exception:
    pass

def trigger_alert_sound():
  """Plays an alarming security alert sound in a background thread without freezing the UI or simulation."""
  if not SOUND_ENABLED:
    return
  t = threading.Thread(target=_play_alarm, daemon=True)
  t.start()

def set_sound_enabled(enabled: bool):
  global SOUND_ENABLED
  SOUND_ENABLED = bool(enabled)

def is_sound_enabled() -> bool:
  return SOUND_ENABLED
