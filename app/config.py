sensors_config = {
    # Analog signal
    "reactor_temp": {"type": "analog", "val": 320.0, "min": 318.0, "max": 322.0, "step": 0.5},
    "primary_pressure": {"type": "analog", "val": 15.7, "min": 15.5, "max": 15.9, "step": 0.05},
    "turbine_rpm": {"type": "analog", "val": 3000.0, "min": 2995.0, "max": 3005.0, "step": 2.0},
    "gen_power": {"type": "analog", "val": 1000.0, "min": 990.0, "max": 1010.0, "step": 3.0},
    "coolant_level": {"type": "analog", "val": 8.5, "min": 8.0, "max": 9.0, "step": 0.02},
    "steam_flow": {"type": "analog", "val": 1470.0, "min": 1450.0, "max": 1490.0, "step": 5.0},

    # Discrete signal
    "control_rods": {"type": "discrete", "val": 100, "states": [0, 25, 50, 75, 100]},
    "valves_state": {"type": "discrete", "val": 1, "states": [0, 1, 2]}, 

    # Digital signal
    "pump_status": {"type": "digital", "val": 1},
    "gen_breaker": {"type": "digital", "val": 1}
}