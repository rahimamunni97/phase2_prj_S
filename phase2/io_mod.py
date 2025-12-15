# phase2/io_adapter.py
#
# IMPORTANT:
#   Engine expects DICTIONARIES until init_state().
#   Only init_state() may convert to OO classes.

from .point import Point
from .driver import Driver
from .request import Request
import random

# -----------------------------
# 1. Load DRIVERS from CSV
# -----------------------------

def load_drivers(path):
    from phase1.parsers import load_drivers_csv
    raw = load_drivers_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 2. Load REQUESTS from CSV
# -----------------------------

def load_requests(path):
    from phase1.parsers import load_requests_csv
    raw = load_requests_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 3. Generate random drivers
# -----------------------------

def generate_drivers(n, width, height):
    out = []
    for i in range(1, n + 1):
        out.append({
            "id": i,
            "x": random.uniform(0, width),
            "y": random.uniform(0, height),
            "speed": 1.0,
            "vx": 0.0,
            "vy": 0.0,
            "tx": None,
            "ty": None,
            "target_id": None,
        })
    return out


# -----------------------------
# 4. Generate random requests
# -----------------------------

def generate_requests(start_t, out_list, req_rate, width, height):
    """
    Must append dicts, not objects.
    Engine calls r.get("t") before init_state().
    """
    if random.random() < req_rate:
        rid = len(out_list) + 1
        out_list.append({
            "id": rid,
            "px": random.uniform(0, width),
            "py": random.uniform(0, height),
            "dx": random.uniform(0, width),
            "dy": random.uniform(0, height),
            "t": start_t,
            "t_wait": 0,
            "status": "waiting",
            "driver_id": None,
        })
# phase2/io_adapter.py
#
# IMPORTANT:
#   Engine expects DICTIONARIES until init_state().
#   Only init_state() may convert to OO classes.

from .point import Point
from .driver import Driver
from .request import Request
import random

# -----------------------------
# 1. Load DRIVERS from CSV
# -----------------------------

def load_drivers(path):
    from phase1.parsers import load_drivers_csv
    raw = load_drivers_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 2. Load REQUESTS from CSV
# -----------------------------

def load_requests(path):
    from phase1.parsers import load_requests_csv
    raw = load_requests_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 3. Generate random drivers
# -----------------------------

def generate_drivers(n, width, height):
    out = []
    for i in range(1, n + 1):
        out.append({
            "id": i,
            "x": random.uniform(0, width),
            "y": random.uniform(0, height),
            "speed": 1.0,
            "vx": 0.0,
            "vy": 0.0,
            "tx": None,
            "ty": None,
            "target_id": None,
        })
    return out


# -----------------------------
# 4. Generate random requests
# -----------------------------

def generate_requests(start_t, out_list, req_rate, width, height):
    """
    Must append dicts, not objects.
    Engine calls r.get("t") before init_state().
    """
    if random.random() < req_rate:
        rid = len(out_list) + 1
        out_list.append({
            "id": rid,
            "px": random.uniform(0, width),
            "py": random.uniform(0, height),
            "dx": random.uniform(0, width),
            "dy": random.uniform(0, height),
            "t": start_t,
            "t_wait": 0,
            "status": "waiting",
            "driver_id": None,
        })
# phase2/io_adapter.py
#
# IMPORTANT:
#   Engine expects DICTIONARIES until init_state().
#   Only init_state() may convert to OO classes.

from .point import Point
from .driver import Driver
from .request import Request
import random

# -----------------------------
# 1. Load DRIVERS from CSV
# -----------------------------

def load_drivers(path):
    from phase1.parsers import load_drivers_csv
    raw = load_drivers_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 2. Load REQUESTS from CSV
# -----------------------------

def load_requests(path):
    from phase1.parsers import load_requests_csv
    raw = load_requests_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 3. Generate random drivers
# -----------------------------

def generate_drivers(n, width, height):
    out = []
    for i in range(1, n + 1):
        out.append({
            "id": i,
            "x": random.uniform(0, width),
            "y": random.uniform(0, height),
            "speed": 1.0,
            "vx": 0.0,
            "vy": 0.0,
            "tx": None,
            "ty": None,
            "target_id": None,
        })
    return out


# -----------------------------
# 4. Generate random requests
# -----------------------------

def generate_requests(start_t, out_list, req_rate, width, height):
    """
    Must append dicts, not objects.
    Engine calls r.get("t") before init_state().
    """
    if random.random() < req_rate:
        rid = len(out_list) + 1
        out_list.append({
            "id": rid,
            "px": random.uniform(0, width),
            "py": random.uniform(0, height),
            "dx": random.uniform(0, width),
            "dy": random.uniform(0, height),
            "t": start_t,
            "t_wait": 0,
            "status": "waiting",
            "driver_id": None,
        })
# phase2/io_adapter.py
#
# IMPORTANT:
#   Engine expects DICTIONARIES until init_state().
#   Only init_state() may convert to OO classes.

from .point import Point
from .driver import Driver
from .request import Request
import random

# -----------------------------
# 1. Load DRIVERS from CSV
# -----------------------------

def load_drivers(path):
    from phase1.parsers import load_drivers_csv
    raw = load_drivers_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 2. Load REQUESTS from CSV
# -----------------------------

def load_requests(path):
    from phase1.parsers import load_requests_csv
    raw = load_requests_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 3. Generate random drivers
# -----------------------------

def generate_drivers(n, width, height):
    out = []
    for i in range(1, n + 1):
        out.append({
            "id": i,
            "x": random.uniform(0, width),
            "y": random.uniform(0, height),
            "speed": 1.0,
            "vx": 0.0,
            "vy": 0.0,
            "tx": None,
            "ty": None,
            "target_id": None,
        })
    return out


# -----------------------------
# 4. Generate random requests
# -----------------------------

def generate_requests(start_t, out_list, req_rate, width, height):
    """
    Must append dicts, not objects.
    Engine calls r.get("t") before init_state().
    """
    if random.random() < req_rate:
        rid = len(out_list) + 1
        out_list.append({
            "id": rid,
            "px": random.uniform(0, width),
            "py": random.uniform(0, height),
            "dx": random.uniform(0, width),
            "dy": random.uniform(0, height),
            "t": start_t,
            "t_wait": 0,
            "status": "waiting",
            "driver_id": None,
        })
# phase2/io_adapter.py
#
# IMPORTANT:
#   Engine expects DICTIONARIES until init_state().
#   Only init_state() may convert to OO classes.

from .point import Point
from .driver import Driver
from .request import Request
import random

# -----------------------------
# 1. Load DRIVERS from CSV
# -----------------------------

def load_drivers(path):
    from phase1.parsers import load_drivers_csv
    raw = load_drivers_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 2. Load REQUESTS from CSV
# -----------------------------

def load_requests(path):
    from phase1.parsers import load_requests_csv
    raw = load_requests_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 3. Generate random drivers
# -----------------------------

def generate_drivers(n, width, height):
    out = []
    for i in range(1, n + 1):
        out.append({
            "id": i,
            "x": random.uniform(0, width),
            "y": random.uniform(0, height),
            "speed": 1.0,
            "vx": 0.0,
            "vy": 0.0,
            "tx": None,
            "ty": None,
            "target_id": None,
        })
    return out


# -----------------------------
# 4. Generate random requests
# -----------------------------

def generate_requests(start_t, out_list, req_rate, width, height):
    """
    Must append dicts, not objects.
    Engine calls r.get("t") before init_state().
    """
    if random.random() < req_rate:
        rid = len(out_list) + 1
        out_list.append({
            "id": rid,
            "px": random.uniform(0, width),
            "py": random.uniform(0, height),
            "dx": random.uniform(0, width),
            "dy": random.uniform(0, height),
            "t": start_t,
            "t_wait": 0,
            "status": "waiting",
            "driver_id": None,
        })
# phase2/io_adapter.py
#
# IMPORTANT:
#   Engine expects DICTIONARIES until init_state().
#   Only init_state() may convert to OO classes.

from .point import Point
from .driver import Driver
from .request import Request
import random

# -----------------------------
# 1. Load DRIVERS from CSV
# -----------------------------

def load_drivers(path):
    from phase1.parsers import load_drivers_csv
    raw = load_drivers_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 2. Load REQUESTS from CSV
# -----------------------------

def load_requests(path):
    from phase1.parsers import load_requests_csv
    raw = load_requests_csv(path)
    return raw   # MUST be dicts for _engine.py


# -----------------------------
# 3. Generate random drivers
# -----------------------------

def generate_drivers(n, width, height):
    out = []
    for i in range(1, n + 1):
        out.append({
            "id": i,
            "x": random.uniform(0, width),
            "y": random.uniform(0, height),
            "speed": 1.0,
            "vx": 0.0,
            "vy": 0.0,
            "tx": None,
            "ty": None,
            "target_id": None,
        })
    return out


# -----------------------------
# 4. Generate random requests
# -----------------------------

def generate_requests(start_t, out_list, req_rate, width, height):
    """
    Must append dicts, not objects.
    Engine calls r.get("t") before init_state().
    """
    if random.random() < req_rate:
        rid = len(out_list) + 1
        out_list.append({
            "id": rid,
            "px": random.uniform(0, width),
            "py": random.uniform(0, height),
            "dx": random.uniform(0, width),
            "dy": random.uniform(0, height),
            "t": start_t,
            "t_wait": 0,
            "status": "waiting",
            "driver_id": None,
        })
