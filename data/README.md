# data

| File | Columns |
|---|---|
| `phases.csv` | phase, t_start_s, t_end_s, speed_kmh, driver_route, driver_danger_pct, safest_route, safest_danger_pct, driver_took_safest, score |
| `routes.csv` | phase, route, danger_pct, driver (1 = his line), read_at_s |
| `speed.csv` | t_s, speed_kmh — read off the steering-wheel display |
| `verify.py` | checks the tables and prints the headline numbers |
