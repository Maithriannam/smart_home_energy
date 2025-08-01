def simulate_power_draw(devices):
    total = 0.0
    for name, (is_on, power_kw) in devices.items():
        if is_on:
            total += power_kw
    return total
