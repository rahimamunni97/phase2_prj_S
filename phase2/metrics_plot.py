# metrics_plot.py

import matplotlib.pyplot as plt
import numpy as np
import atexit
import sys  # Standard library, used for safely checking atexit status

# Global variable to hold a reference to the simulation object
_SIM_REF = None


def register_plot_at_exit(sim_object):
    """
    Stores the simulation object and registers the plotting function.
    This function is called once during simulation initialization.
    """
    global _SIM_REF
    _SIM_REF = sim_object

    # Register plot_simulation_metrics to be called when the program terminates normally.
    atexit.register(plot_simulation_metrics)


def plot_simulation_metrics():
    """
    Generates and displays a 2x2 grid of subplots for simulation metrics.
    This function is executed automatically upon program exit via atexit.
    """
    global _SIM_REF
    sim_obj = _SIM_REF

    # Check if the simulation object exists and if the program is exiting normally
    # (avoid plotting if an unhandled exception is causing the exit)
    if sim_obj is None or sys.exc_info()[0] is not None:
        return

        # --- Data Retrieval ---
    try:
        # These methods must be implemented in your DeliverySimulation class (see Step 2)
        time_history = sim_obj.get_time_history()
        metric_history = sim_obj.get_metrics_history()
    except AttributeError:
        # Fail silently if the simulation object is missing history methods
        return

    t = np.array(time_history)

    # Define the 4 plots: (metric_key, title, Y-axis label, color)
    metrics_to_plot = [
        ('mean_wait_time', 'Mean Wait Time (per step)', 'Time Units', 'tab:blue'),
        ('driver_utilization', 'Driver Utilization (Ratio)', 'Ratio (0.0 - 1.0)', 'tab:orange'),
        ('expired_requests', 'Expired Requests (Per Step)', 'Count', 'tab:red'),
        ('delivered_requests', 'Delivered Requests (Cumulative)', 'Count', 'tab:green')
    ]

    if len(t) < 2:
        print("Not enough data collected to plot metrics.")
        return

    # Create a 2x2 grid of subplots
    fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(10, 8))
    ax = axes.flatten()  # Flattens the 2x2 array of axes to a 1D array

    # --- Plotting Loop ---
    for i, (key, title, ylabel, color) in enumerate(metrics_to_plot):
        data = np.array(metric_history.get(key, [0] * len(t)))

        # Plotting
        ax[i].plot(t, data, color=color)

        # Customization
        ax[i].set_title(title)
        ax[i].set_xlabel('Time Step')
        ax[i].set_ylabel(ylabel)
        ax[i].grid(True, linestyle='--', alpha=0.6)

    # Final Touches
    fig.suptitle('Simulation Metrics Over Time', fontsize=16)
    plt.tight_layout(rect=[0, 0, 1, 0.96])  # Adjust to make space for suptitle

    # Show the plot
    plt.show()
    #