"""Run the interactive simulation or a headless mission."""
import argparse
import json
from pathlib import Path
import sys
from rescue_drone.config import load_config
from rescue_drone.mission import Mission

ROOT = Path(__file__).resolve().parent


def save(mission, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(mission.summary(), indent=2), encoding="utf-8")
    print("Results saved:", path.resolve())


def sensor_test(cfg):
    from rescue_drone.world import World
    from rescue_drone.navigation import Map
    from rescue_drone.perception import Detector
    world = World(cfg)
    xy = cfg.home
    scan = world.lidar(*xy)
    grid = Map(cfg)
    grid.update(xy, scan, world.hazard_readings(*xy))
    person = next(m for m in world.markers if m.kind == "person")
    frame = world.camera(person.x, person.y, cfg.altitude)
    found = Detector().detect(frame)
    hazards = world.hazards[0]
    grid.update((hazards.x, hazards.y), world.lidar(hazards.x, hazards.y),
                world.hazard_readings(hazards.x, hazards.y))
    checks = {"lidar_returns": bool(scan[2].any()), "map_free_cells": bool((grid.log < -.3).any()),
              "camera_detects_person": any(__import__("math").dist(d["xy"],(person.x,person.y)) < .8 for d in found),
              "hazard_layer": bool(grid.hazard.any())}
    print(json.dumps(checks, indent=2))
    return all(checks.values())


def main():
    p = argparse.ArgumentParser(description="AI Disaster Rescue Drone simulation")
    p.add_argument("--mode", choices=["demo","random"], default="demo")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--headless", action="store_true")
    p.add_argument("--sensor-test", action="store_true")
    p.add_argument("--config", type=Path, default=None)
    p.add_argument("--output", type=Path, default=None)
    args = p.parse_args()
    cfg = load_config(args.config)
    if args.sensor_test:
        return 0 if sensor_test(cfg) else 2
    mission = Mission(args.mode, args.seed, cfg)
    output = args.output or ROOT/"results"/f"mission_{args.mode}_{args.seed}.json"
    if args.headless:
        while not mission.finished:
            mission.step()
        save(mission,output)
        result = mission.summary()
        print(f"Success: {result['success']} | matched {result['actual_victims_matched']}/{result['victims_in_scene']}"
              f" | {result['sim_time_s']} s | contacts {result['contacts']}")
        return 0 if result["success"] else 2
    from rescue_drone.viewer import Dashboard
    dashboard = Dashboard(mission, lambda m:save(m,output), args.mode, args.seed)
    dashboard.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
