# phase2/adapter.py
from .driver import Driver
from .request import Request
from .point import Point
from .behaviour import GreedyDistanceBehaviour
from .dispatch_policy import NearestNeighborPolicy
from .mutation import RandomSwitchRule
from .request_generator import RequestGenerator

from .simulation import DeliverySimulation
from .metrics_plot import register_plot_at_exit


_SIM = None


def init_state(drivers_dicts, requests_dicts, timeout, req_rate, width, height):
    """
    Called ONCE by the GUI when the user presses Init.
    Converts dicts -> objects and builds the full simulation engine.
    """
    global _SIM

    # 1. Convert drivers
    drivers = []
    for d in drivers_dicts:
        driver = Driver(
            id=d["id"],
            position=Point(d["x"], d["y"]),
            speed=d.get("speed", 1.0),
            behaviour=GreedyDistanceBehaviour(threshold=200.0),  # large threshold so drivers accept
        )
        drivers.append(driver)

    # 2. Convert requests
    requests = []
    for r in requests_dicts:
        req = Request(
            id=r["id"],
            pickup=Point(r["px"], r["py"]),
            dropoff=Point(r["dx"], r["dy"]),
            creation_time=r["t"],
        )
        requests.append(req)

    # 3. Create dispatch policy + mutation rule
    dispatch = NearestNeighborPolicy()
    mutation = RandomSwitchRule(
        behaviours=[GreedyDistanceBehaviour(200.0)],
        p=0.02
    )

    # 4. Create RequestGenerator so new red dots appear over time
    request_gen = RequestGenerator(
        rate=req_rate,
        width=width,
        height=height
    )

    # 5. Build full OO simulation
    _SIM = DeliverySimulation(
        drivers=drivers,
        requests=requests,
        dispatch_policy=dispatch,
        request_generator=request_gen,
        mutation_rule=mutation,
        timeout=timeout,
    )
    register_plot_at_exit(_SIM)

    # 6. Return initial state dictionary to the GUI
    return _SIM.to_engine_dict()



def simulate_step(state_dict):
    """
    Called EVERY TICK by the GUI (Step or Run).
    The GUI passes state_dict but we ignore it and use our OO simulation.
    """
    global _SIM
    if _SIM is None:
        raise RuntimeError("Simulation not initialized.")

    _SIM.tick()

    return _SIM.to_engine_dict(), {
        "served": _SIM.served,
        "expired": _SIM.expired,
        "avg_wait": _SIM.average_wait(),
    }
