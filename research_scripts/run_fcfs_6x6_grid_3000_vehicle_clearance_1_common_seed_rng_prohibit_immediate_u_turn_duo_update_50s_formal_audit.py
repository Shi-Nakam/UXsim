"""
Formal-audit clearance=1 FCFS on the 6x6, 3000-vehicle grid, with immediate
U-turn prohibited on the internal grid only, and duo_update_time=50 seconds.

validation_scope:
fcfs_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s_formal_audit

Independent copy of
research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_formal_audit.py.
That 3,000-vehicle DUO 600-second formal-audit runner and its output
directory are not changed. Major experimental change versus that paired
runner: the real World duo_update_time is 50 seconds. Other route settings
stay UXsim defaults. Internal grid nodes g_0_0 through g_5_5 (36 nodes)
are created with prohibit_immediate_u_turn=True. The 24 external OD nodes
stay at the default False. Vehicle count, departure, tmax, seeds, links,
FCFS clearance=1, demand, and cohort are unchanged. This runner checks
World.DUO_UPDATE_TIME == 50 after the World is built.

After full completion, traffic clearance, and waiting-time evaluation checks,
this runner audits internal immediate U-turns on the live World and on
network_wide_waiting_time_vehicles.csv route_audit_identity, then compares
the two. Formal output requires zero internal immediate U-turns and World/CSV
agreement. The audit connection follows the paired 3,000-vehicle 600-second
formal-audit runner and research_scripts/audit_immediate_u_turn_common.py.
The audit does not change simulation behavior.

This is a fresh full-completion run on the current production. It does not
overwrite an older FCFS directory and it does not require the new traffic
result to equal that older result. Traffic, cohort, seeds, and clearance=1
stay on the same 6x6 3,000-vehicle conditions. The new directory is later
input for a same-condition FCFS versus TVT-MP comparison of total travel
time and waiting time by VOT for the 2400 participating vehicles, including
Spearman rank, quintiles, and Q5−Q1.

This file calls evaluate_network_wide_waiting_time once on the finished World.
cumulative_* fields stay Route-Conditional. average_waiting_time_s is the
OD-based AWT. Full completion and traffic clearance are required.

The real World sets only duo_update_time. hard_deterministic_mode,
duo_update_weight, duo_noise, route_choice_update_gradual, and route_pref
are not set here.

The 2400/600 split is an evaluation cohort. It is not an FCFS participating
status. method_specific_participation_status_by_vehicle_name is not passed.

Run from the repository root:

    python research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s_formal_audit.py --static-validate-only
    python research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s_formal_audit.py

Timing audit: manifest.json stores only durations fixed before manifest write starts.
run_summary.txt stores durations fixed before run_summary write starts.
run_summary_write_seconds and script_total_seconds are printed to the console only.
Neither manifest.json nor run_summary.txt is rewritten to update those final times.
"""

from __future__ import annotations

import ast
import csv
import hashlib
import json
import math
import random
import sys
import time
from dataclasses import asdict, is_dataclass
from pathlib import Path

import numpy as np

from uxsim import World
from uxsim.analyzer import Analyzer
from uxsim.network_wide_waiting_time_evaluation import (
    evaluate_network_wide_waiting_time,
)
from uxsim.uxsim import Link, Node, Vehicle

import audit_immediate_u_turn_common as immediate_u_turn_audit

# ---------------------------------------------------------------------------
# 1. Constants
# ---------------------------------------------------------------------------

VALIDATION_SCOPE = (
    "fcfs_3000_vehicle_clearance_1_common_seed_rng_"
    "prohibit_immediate_u_turn_duo_update_50s_formal_audit"
)
COMMON_SEED_RNG_RERUN = True
REFERENCE_EQUALITY_COMPARISON_PERFORMED = False
LATER_FCFS_TVT_MP_VOT_TRAVEL_TIME_COMPARISON_INPUT = True
COMMON_SEED_RNG_PRODUCTION_ACTIVE = True
RUN_PURPOSE_NOTE = (
    "This is a clearance=1 FCFS 3,000-vehicle prohibit run with formal "
    "immediate U-turn audit and duo_update_time=50 seconds. It does not "
    "overwrite an older result and it does not require equality with that "
    "result. The new directory is input for a later same-condition FCFS "
    "versus TVT-MP comparison by VOT for the 2400 participating vehicles. "
    "Full completion and traffic clearance are required. Independent copy of "
    "the paired 3000-vehicle 600-second formal-audit runner "
    "run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_formal_audit.py. "
    "Immediate U-turn is prohibited on the 36 internal grid nodes only. "
    "The 24 external OD nodes stay False. Other experimental conditions "
    "except the DUO update interval are unchanged. World and CSV immediate "
    "U-turn audits must both report zero internal U-turns and must agree "
    "before manifest write. The paired 600-second runner and its output "
    "are not changed."
)
FUTURE_COMPATIBILITY_NOTE = (
    "This validation script does not automatically adopt future changes to BATCH, "
    "TVT-MP, demand generation, or seed contracts."
)
PRODUCTION_SOURCE_STATE_NOTE = (
    "Uses evaluate_network_wide_waiting_time after the OD free-flow reference "
    "was added. cumulative_* remains Route-Conditional. "
    "average_waiting_time_s is the OD-based AWT. "
    "average_weighted_waiting_time is the OD-based AWWT. "
    "This script does not change the production module."
)
CURRENT_SEED_CONTRACT_NOTE = (
    "Current contract only: traffic seed 0, demand generation seed 42, "
    "true VOT seed 1, cohort assignment seed 3."
)

SOURCE_FORMAL_FCFS_SCENARIO_NAME = (
    "fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_"
    "departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3"
)
EXISTING_PROHIBIT_FCFS_SCENARIO_NAME = (
    SOURCE_FORMAL_FCFS_SCENARIO_NAME + "_prohibit_immediate_u_turn"
)
PAIRED_600S_FORMAL_AUDIT_SCENARIO_NAME = (
    SOURCE_FORMAL_FCFS_SCENARIO_NAME
    + "_prohibit_immediate_u_turn_formal_audit"
)
SCENARIO_NAME = (
    SOURCE_FORMAL_FCFS_SCENARIO_NAME
    + "_prohibit_immediate_u_turn_duo_update_50s_formal_audit"
)
SOURCE_EXISTING_PROHIBIT_FCFS_SCRIPT = (
    "research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_"
    "prohibit_immediate_u_turn.py"
)
SOURCE_PAIRED_600S_FORMAL_AUDIT_SCRIPT = (
    "research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_"
    "prohibit_immediate_u_turn_formal_audit.py"
)
SOURCE_AUDIT_REFERENCE_FCFS_SCRIPT = (
    "research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_"
    "prohibit_immediate_u_turn.py"
)
SOURCE_DUO_50S_REFERENCE_FCFS_SCRIPT = (
    "research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_"
    "prohibit_immediate_u_turn_duo_update_50s.py"
)
OLD_ROUTE_CONDITIONAL_SCENARIO_NAME = (
    "fcfs_6x6_grid_3000_vehicle_network_wide_acwt_acwwt_"
    "validation_departure_999_seed_0_demand_seed_42_"
    "vot_seed_1_cohort_seed_3"
)
OLD_REFERENCE_VALIDATION_SCENARIO_NAME = (
    "fcfs_6x6_grid_3000_vehicle_awt_awwt_od_reference_"
    "validation_departure_999_seed_0_demand_seed_42_"
    "vot_seed_1_cohort_seed_3"
)
SOURCE_FCFS_SCRIPT = (
    "research_scripts/run_fcfs_6x6_grid_3000_vehicle_all_links_200m_"
    "speed_60kph_departure_999_tmax_5000_completion_check.py"
)
SOURCE_ROUTE_CONDITIONAL_VALIDATION_SCRIPT = (
    "research_scripts/run_fcfs_6x6_grid_3000_vehicle_network_wide_"
    "acwt_acwwt_validation.py"
)
PRODUCTION_MODULE_NAME = "uxsim.network_wide_waiting_time_evaluation"
PRODUCTION_ENTRY_POINT = "evaluate_network_wide_waiting_time"
METHOD_NAME = "fcfs"
NODE_CONTROL_METHOD = "fcfs"

PARTICIPATING_COHORT = "tvt_participating_cohort"
NONPARTICIPATING_COHORT = "tvt_nonparticipating_cohort"

EXPECTED_VEHICLE_PLAN_SHA256 = (
    "0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9"
)
EXPECTED_PARTICIPATION_ASSIGNMENT_SHA256 = (
    "240948f02de649c69963f54ae6be0cfc387295517a0c01ea5c0a616cf1fe727c"
)
EXPECTED_NONPARTICIPATING_NAME_SHA256 = (
    "d03652284a7e07af117c0c60b77b627a52d2185c4cd316a7506710f0680d2529"
)
EXPECTED_PARTICIPATING_NAME_SHA256 = (
    "79866a40a53f065634d7766b6c944a3083e19cad5558f0b1c4a1306bbabb9481"
)

NUM_VEHICLES = 3000
NONPARTICIPATING_VEHICLE_COUNT = 600
PARTICIPATING_VEHICLE_COUNT = 2400
NONPARTICIPATION_SEED = 3

DEPARTURE_START = 0
DEPARTURE_END = 999
MIN_OD_MANHATTAN_DISTANCE = 5
FINAL_OBSERVATION_TIMESTEP = 4999
TMAX = 5000
EXPECTED_WORLD_T_AFTER_SIM = 5000

RANDOM_SEED = 0
DEMAND_GEN_SEED = 42
VOT_SEED = 1
VOT_LOG_MU = -math.log(10) / 2
VOT_LOG_SIGMA = math.sqrt(math.log(10))

GRID_SIZE = 6
INTERNAL_GRID_NODE_COUNT = 36
EXTERNAL_OD_NODE_COUNT = 24
TOTAL_NODE_COUNT = 60
INTERNAL_DIRECTED_LINK_COUNT = 120
OD_CONNECTOR_DIRECTED_LINK_COUNT = 48
TOTAL_LINK_COUNT = 168

MERGE_PRIORITY = 1
NUMBER_OF_LANES = 1
FCFS_CLEARANCE_TIMESTEPS = 1
REACTION_TIME = 1
INTERNAL_LINK_LENGTH = 200
OD_CONNECTOR_LENGTH = 200
FREE_FLOW_SPEED_KMH = 60
FREE_FLOW_SPEED = FREE_FLOW_SPEED_KMH / 3.6
JAM_DENSITY = 0.2
DUO_UPDATE_TIME_SECONDS = 50
EXPECTED_DUO_UPDATE_TIME = DUO_UPDATE_TIME_SECONDS
CHANGED_MAJOR_EXPERIMENTAL_CONDITIONS = ["duo_update_time_seconds"]

# This rerun does not compare traffic metrics or replay counters to a saved
# FCFS directory. Internal consistency checks use only this run's results.
AUDIT_ABS_TOL = 1e-9
WEIGHTED_IDENTITY_ABS_TOL = 1e-6

VEHICLES_CSV_NAME = "network_wide_waiting_time_vehicles.csv"
COHORTS_CSV_NAME = "network_wide_waiting_time_cohorts.csv"
SUMMARY_JSON_NAME = "network_wide_waiting_time_summary.json"
VOT_COHORT_CSV_NAME = "vehicle_vot_and_cohort.csv"
PLAN_AUDIT_JSON_NAME = "vehicle_plan_audit.json"
IMMEDIATE_U_TURN_AUDIT_JSON_NAME = "immediate_u_turn_audit.json"
MANIFEST_JSON_NAME = "manifest.json"
RUN_SUMMARY_TXT_NAME = "run_summary.txt"

DATA_FILE_NAMES = (
    VEHICLES_CSV_NAME,
    COHORTS_CSV_NAME,
    SUMMARY_JSON_NAME,
    VOT_COHORT_CSV_NAME,
    PLAN_AUDIT_JSON_NAME,
    IMMEDIATE_U_TURN_AUDIT_JSON_NAME,
)

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[1]
TRIAL_OUTPUT_DIR = REPO_ROOT / "research_outputs" / "trial" / SCENARIO_NAME

FORBIDDEN_IMPORT_MODULE_PARTS = (
    "run_fcfs_6x6_grid_3000_vehicle_network_wide_acwt_acwwt_validation",
    "validate_uxsim_3000_vehicle_od_minimum_free_flow_reference_route_choice",
)


# ---------------------------------------------------------------------------
# 2. Network names. Same construction as the current FCFS completion script.
# ---------------------------------------------------------------------------

def _grid_node_name(row: int, column: int) -> str:
    return f"g_{row}_{column}"


def _external_od_node_names() -> tuple[str, ...]:
    names = []
    for column in range(GRID_SIZE):
        names.append(f"top_{column}")
        names.append(f"bottom_{column}")
    for row in range(GRID_SIZE):
        names.append(f"left_{row}")
        names.append(f"right_{row}")
    return tuple(names)


def _internal_grid_node_names() -> tuple[str, ...]:
    names = []
    for row in range(GRID_SIZE):
        for column in range(GRID_SIZE):
            names.append(_grid_node_name(row, column))
    return tuple(names)


def _od_to_grid_coord_map() -> dict[str, tuple[int, int]]:
    mapping = {}
    for column in range(GRID_SIZE):
        mapping[f"top_{column}"] = (0, column)
        mapping[f"bottom_{column}"] = (GRID_SIZE - 1, column)
    for row in range(GRID_SIZE):
        mapping[f"left_{row}"] = (row, 0)
        mapping[f"right_{row}"] = (row, GRID_SIZE - 1)
    return mapping


def _build_link_specs() -> tuple[tuple, tuple]:
    internal = []
    connectors = []
    for row in range(GRID_SIZE):
        for column in range(GRID_SIZE - 1):
            left_node = _grid_node_name(row, column)
            right_node = _grid_node_name(row, column + 1)
            internal.append(
                (f"h_{row}_{column}_{column + 1}", left_node, right_node, INTERNAL_LINK_LENGTH, 0)
            )
            internal.append(
                (f"h_{row}_{column + 1}_{column}", right_node, left_node, INTERNAL_LINK_LENGTH, 0)
            )
    for row in range(GRID_SIZE - 1):
        for column in range(GRID_SIZE):
            upper_node = _grid_node_name(row, column)
            lower_node = _grid_node_name(row + 1, column)
            internal.append(
                (f"v_{row}_{row + 1}_{column}", upper_node, lower_node, INTERNAL_LINK_LENGTH, 1)
            )
            internal.append(
                (f"v_{row + 1}_{row}_{column}", lower_node, upper_node, INTERNAL_LINK_LENGTH, 1)
            )
    for column in range(GRID_SIZE):
        top_node = f"top_{column}"
        bottom_node = f"bottom_{column}"
        north_grid = _grid_node_name(0, column)
        south_grid = _grid_node_name(GRID_SIZE - 1, column)
        connectors.append((f"top_{column}_to_g_0_{column}", top_node, north_grid, OD_CONNECTOR_LENGTH, 1))
        connectors.append((f"g_0_{column}_to_top_{column}", north_grid, top_node, OD_CONNECTOR_LENGTH, 1))
        connectors.append((f"bottom_{column}_to_g_5_{column}", bottom_node, south_grid, OD_CONNECTOR_LENGTH, 1))
        connectors.append((f"g_5_{column}_to_bottom_{column}", south_grid, bottom_node, OD_CONNECTOR_LENGTH, 1))
    for row in range(GRID_SIZE):
        left_node = f"left_{row}"
        right_node = f"right_{row}"
        west_grid = _grid_node_name(row, 0)
        east_grid = _grid_node_name(row, GRID_SIZE - 1)
        connectors.append((f"left_{row}_to_g_{row}_0", left_node, west_grid, OD_CONNECTOR_LENGTH, 0))
        connectors.append((f"g_{row}_0_to_left_{row}", west_grid, left_node, OD_CONNECTOR_LENGTH, 0))
        connectors.append((f"right_{row}_to_g_{row}_5", right_node, east_grid, OD_CONNECTOR_LENGTH, 0))
        connectors.append((f"g_{row}_5_to_right_{row}", east_grid, right_node, OD_CONNECTOR_LENGTH, 0))
    return tuple(internal), tuple(connectors)


def _manhattan_distance(origin_coord, destination_coord) -> int:
    return abs(origin_coord[0] - destination_coord[0]) + abs(
        origin_coord[1] - destination_coord[1]
    )


INTERNAL_GRID_NODES = _internal_grid_node_names()
EXTERNAL_OD_NODES = _external_od_node_names()
OD_TO_GRID_COORD = _od_to_grid_coord_map()
INTERNAL_LINK_SPECS, OD_CONNECTOR_LINK_SPECS = _build_link_specs()
ALL_LINK_SPECS = INTERNAL_LINK_SPECS + OD_CONNECTOR_LINK_SPECS


# ---------------------------------------------------------------------------
# 3. Vehicle plan, true VOT, and evaluation cohort
# ---------------------------------------------------------------------------

def generate_vehicle_plans() -> list[dict]:
    """Same OD, departure, and seed order as the current FCFS completion script."""
    rng = random.Random(DEMAND_GEN_SEED)
    plans = []
    vehicle_index = 0
    while len(plans) < NUM_VEHICLES:
        origin = rng.choice(EXTERNAL_OD_NODES)
        destination = rng.choice(EXTERNAL_OD_NODES)
        if origin == destination:
            continue
        origin_grid_coord = OD_TO_GRID_COORD[origin]
        destination_grid_coord = OD_TO_GRID_COORD[destination]
        manhattan_distance = _manhattan_distance(origin_grid_coord, destination_grid_coord)
        if manhattan_distance < MIN_OD_MANHATTAN_DISTANCE:
            continue
        departure_time = DEPARTURE_START + (
            (DEPARTURE_END - DEPARTURE_START) * len(plans) / max(NUM_VEHICLES - 1, 1)
        )
        plans.append(
            {
                "origin": origin,
                "destination": destination,
                "departure_time": departure_time,
                "name": f"veh_{vehicle_index}",
                "origin_grid_coord": origin_grid_coord,
                "destination_grid_coord": destination_grid_coord,
                "manhattan_distance": manhattan_distance,
            }
        )
        vehicle_index = vehicle_index + 1
    return plans


def _vehicle_plan_digest(plans: list[dict]) -> str:
    hasher = hashlib.sha256()
    for plan in plans:
        line = (
            f"{plan['name']}|{plan['origin']}|{plan['destination']}|"
            f"{plan['departure_time']!r}\n"
        )
        hasher.update(line.encode("utf-8"))
    return hasher.hexdigest()


def verify_vehicle_plans(plans: list[dict]) -> dict:
    if len(plans) != NUM_VEHICLES:
        raise RuntimeError(f"Vehicle plan count is {len(plans)}, expected {NUM_VEHICLES}.")
    external = []
    for name in EXTERNAL_OD_NODES:
        external.append(name)
    departures = []
    previous_departure = None
    for index, plan in enumerate(plans):
        expected_name = f"veh_{index}"
        if plan["name"] != expected_name:
            raise RuntimeError(
                f"Vehicle plan {index} name is {plan['name']!r}, expected {expected_name!r}."
            )
        if plan["origin"] == plan["destination"]:
            raise RuntimeError(f"{plan['name']} origin equals destination.")
        if plan["origin"] not in external or plan["destination"] not in external:
            raise RuntimeError(f"{plan['name']} OD is not an external OD node.")
        if plan["manhattan_distance"] < MIN_OD_MANHATTAN_DISTANCE:
            raise RuntimeError(
                f"{plan['name']} Manhattan distance is {plan['manhattan_distance']}."
            )
        departure_time = plan["departure_time"]
        if departure_time < DEPARTURE_START or departure_time > DEPARTURE_END:
            raise RuntimeError(
                f"{plan['name']} departure {departure_time!r} is outside "
                f"T={DEPARTURE_START}..{DEPARTURE_END}."
            )
        if previous_departure is not None and departure_time < previous_departure:
            raise RuntimeError(f"{plan['name']} departure decreased.")
        previous_departure = departure_time
        departures.append(departure_time)
    if departures[0] != DEPARTURE_START:
        raise RuntimeError(f"First departure is {departures[0]!r}, expected {DEPARTURE_START}.")
    if departures[-1] != DEPARTURE_END:
        raise RuntimeError(f"Last departure is {departures[-1]!r}, expected {DEPARTURE_END}.")
    digest = _vehicle_plan_digest(plans)
    if digest != EXPECTED_VEHICLE_PLAN_SHA256:
        raise RuntimeError(
            "vehicle_plan_sha256 mismatch. "
            f"expected {EXPECTED_VEHICLE_PLAN_SHA256}, got {digest}."
        )
    return {
        "plan_count": len(plans),
        "first_departure": departures[0],
        "last_departure": departures[-1],
        "vehicle_plan_sha256": digest,
        "demand_gen_seed": DEMAND_GEN_SEED,
        "traffic_seed": RANDOM_SEED,
    }


def _ordered_vehicle_names(plans: list[dict]) -> list[str]:
    names = []
    for plan in plans:
        names.append(plan["name"])
    return names


def select_nonparticipating_names(population: list[str]) -> tuple[str, ...]:
    """Same selector as the current TVT-MP 3000-vehicle script."""
    sampled = set(
        random.Random(NONPARTICIPATION_SEED).sample(
            population,
            NONPARTICIPATING_VEHICLE_COUNT,
        )
    )
    selected = []
    for name in population:
        if name in sampled:
            selected.append(name)
    if len(selected) != NONPARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            "Nonparticipating selection count is "
            f"{len(selected)}, expected {NONPARTICIPATING_VEHICLE_COUNT}."
        )
    return tuple(selected)


def _participating_names(population: list[str], nonparticipating_names: tuple[str, ...]) -> tuple[str, ...]:
    selected = []
    for name in nonparticipating_names:
        selected.append(name)
    names = []
    for name in population:
        if name not in selected:
            names.append(name)
    if len(names) != PARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            f"Participating name count is {len(names)}, expected {PARTICIPATING_VEHICLE_COUNT}."
        )
    return tuple(names)


def _hash_names(names: tuple[str, ...] | list[str]) -> str:
    payload = "\n".join(names).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def participation_assignment_digest(plans: list[dict], nonparticipating_names: tuple[str, ...]) -> str:
    selected = []
    for name in nonparticipating_names:
        selected.append(name)
    hasher = hashlib.sha256()
    for plan in plans:
        if plan["name"] in selected:
            flag = "nonparticipating"
        else:
            flag = "participating"
        line = f"{plan['name']}|{flag}\n"
        hasher.update(line.encode("utf-8"))
    return hasher.hexdigest()


def verify_cohort_hashes(
    plans: list[dict],
    nonparticipating_names: tuple[str, ...],
    participating_names: tuple[str, ...],
) -> dict[str, str]:
    participation_digest = participation_assignment_digest(plans, nonparticipating_names)
    nonparticipating_digest = _hash_names(nonparticipating_names)
    participating_digest = _hash_names(participating_names)
    if participation_digest != EXPECTED_PARTICIPATION_ASSIGNMENT_SHA256:
        raise RuntimeError(
            "participation_assignment_sha256 mismatch. "
            f"expected {EXPECTED_PARTICIPATION_ASSIGNMENT_SHA256}, got {participation_digest}."
        )
    if nonparticipating_digest != EXPECTED_NONPARTICIPATING_NAME_SHA256:
        raise RuntimeError(
            "nonparticipating_name_sha256 mismatch. "
            f"expected {EXPECTED_NONPARTICIPATING_NAME_SHA256}, got {nonparticipating_digest}."
        )
    if participating_digest != EXPECTED_PARTICIPATING_NAME_SHA256:
        raise RuntimeError(
            "participating_name_sha256 mismatch. "
            f"expected {EXPECTED_PARTICIPATING_NAME_SHA256}, got {participating_digest}."
        )
    if len(nonparticipating_names) != NONPARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            f"Nonparticipating count is {len(nonparticipating_names)}, expected 600."
        )
    if len(participating_names) != PARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            f"Participating count is {len(participating_names)}, expected 2400."
        )
    return {
        "participation_assignment_sha256": participation_digest,
        "nonparticipating_name_sha256": nonparticipating_digest,
        "participating_name_sha256": participating_digest,
    }


def generate_true_vot_per_second(count: int) -> list[float]:
    """Same lognormal draw as the current TVT-MP 3000-vehicle trial. Not divided by 3600."""
    rng = np.random.default_rng(VOT_SEED)
    samples = rng.lognormal(mean=VOT_LOG_MU, sigma=VOT_LOG_SIGMA, size=count)
    values = []
    for value in samples:
        if isinstance(value, bool):
            raise RuntimeError(f"true VOT sample is bool: {value!r}.")
        number = float(value)
        if math.isfinite(number) is not True or number <= 0.0:
            raise RuntimeError(f"true VOT sample is not a positive finite float: {number!r}.")
        values.append(number)
    if len(values) != count:
        raise RuntimeError(f"true VOT count is {len(values)}, expected {count}.")
    return values


def build_vot_and_cohort_ledgers(
    plans: list[dict],
    vot_values: list[float],
    nonparticipating_names: tuple[str, ...],
) -> tuple[dict[str, float], dict[str, str]]:
    if len(plans) != len(vot_values):
        raise RuntimeError(
            f"Plan count {len(plans)} and true VOT count {len(vot_values)} differ."
        )
    nonparticipating = []
    for name in nonparticipating_names:
        nonparticipating.append(name)
    vot_by_name = {}
    cohort_by_name = {}
    participating_count = 0
    nonparticipating_count = 0
    for plan, vot in zip(plans, vot_values):
        vehicle_name = plan["name"]
        if isinstance(vot, bool) or not isinstance(vot, float):
            raise RuntimeError(
                f"true_vot_per_second for {vehicle_name} is not a float: {vot!r}."
            )
        if math.isfinite(vot) is not True or vot <= 0.0:
            raise RuntimeError(
                f"true_vot_per_second for {vehicle_name} is not positive and finite: {vot!r}."
            )
        vot_by_name[vehicle_name] = vot
        if vehicle_name in nonparticipating:
            cohort_by_name[vehicle_name] = NONPARTICIPATING_COHORT
            nonparticipating_count = nonparticipating_count + 1
        else:
            cohort_by_name[vehicle_name] = PARTICIPATING_COHORT
            participating_count = participating_count + 1
    if participating_count != PARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            f"Participating cohort count is {participating_count}, expected 2400."
        )
    if nonparticipating_count != NONPARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            f"Nonparticipating cohort count is {nonparticipating_count}, expected 600."
        )
    return vot_by_name, cohort_by_name


# ---------------------------------------------------------------------------
# 4. FCFS world. Defaults for route choice are left unchanged.
# ---------------------------------------------------------------------------

def build_world_and_network() -> World:
    world = World(
        name=SCENARIO_NAME,
        deltan=1,
        reaction_time=REACTION_TIME,
        tmax=TMAX,
        random_seed=RANDOM_SEED,
        duo_update_time=DUO_UPDATE_TIME_SECONDS,
        print_mode=1,
        save_mode=0,
        show_mode=0,
        show_progress=1,
    )
    spacing = 1.0
    for row in range(GRID_SIZE):
        for column in range(GRID_SIZE):
            world.addNode(
                _grid_node_name(row, column),
                column * spacing,
                -row * spacing,
                prohibit_immediate_u_turn=True,
            )
    for column in range(GRID_SIZE):
        world.addNode(f"top_{column}", column * spacing, spacing)
        world.addNode(f"bottom_{column}", column * spacing, -GRID_SIZE * spacing)
    for row in range(GRID_SIZE):
        world.addNode(f"left_{row}", -spacing, -row * spacing)
        world.addNode(f"right_{row}", GRID_SIZE * spacing, -row * spacing)

    for link_name, start_node, end_node, length, signal_group in ALL_LINK_SPECS:
        world.addLink(
            link_name,
            start_node,
            end_node,
            length=length,
            free_flow_speed=FREE_FLOW_SPEED,
            jam_density=JAM_DENSITY,
            number_of_lanes=NUMBER_OF_LANES,
            merge_priority=MERGE_PRIORITY,
            signal_group=signal_group,
        )

    eligible_nodes = world.infer_order_control_eligible_nodes()
    eligible_names = []
    for node in eligible_nodes:
        eligible_names.append(node.name)
    for node_name in INTERNAL_GRID_NODES:
        if node_name not in eligible_names:
            raise RuntimeError(f"Internal node {node_name} was not inferred eligible.")
    for node_name in eligible_names:
        if node_name not in INTERNAL_GRID_NODES:
            raise RuntimeError(f"Non-internal node {node_name} was inferred eligible.")
    for node_name in INTERNAL_GRID_NODES:
        node = world.get_node(node_name)
        if node.order_control_eligible is not True:
            raise RuntimeError(f"{node_name} order_control_eligible is not True.")
    for node_name in EXTERNAL_OD_NODES:
        node = world.get_node(node_name)
        if node.order_control_eligible is not False:
            raise RuntimeError(f"External OD node {node_name} must not be eligible.")

    world.set_order_control_clearance_timesteps(FCFS_CLEARANCE_TIMESTEPS)
    world.set_order_control_for_nodes(
        INTERNAL_GRID_NODES,
        order_control_type="fcfs",
    )
    for node_name in INTERNAL_GRID_NODES:
        node = world.get_node(node_name)
        if node.order_control_type != "fcfs":
            raise RuntimeError(f"{node_name} order_control_type is {node.order_control_type!r}.")
        if node.order_control_clearance_timesteps != FCFS_CLEARANCE_TIMESTEPS:
            raise RuntimeError(f"{node_name} clearance is not {FCFS_CLEARANCE_TIMESTEPS}.")
    for node_name in EXTERNAL_OD_NODES:
        node = world.get_node(node_name)
        if node.order_control_type == "fcfs":
            raise RuntimeError(f"External OD node {node_name} must not use FCFS.")
    return world


def verify_network_runtime(world: World) -> None:
    if len(world.NODES) != TOTAL_NODE_COUNT:
        raise RuntimeError(f"Node count is {len(world.NODES)}, expected {TOTAL_NODE_COUNT}.")
    if len(world.LINKS) != TOTAL_LINK_COUNT:
        raise RuntimeError(f"Link count is {len(world.LINKS)}, expected {TOTAL_LINK_COUNT}.")
    if len(INTERNAL_LINK_SPECS) != INTERNAL_DIRECTED_LINK_COUNT:
        raise RuntimeError("Internal directed link count is not 120.")
    if len(OD_CONNECTOR_LINK_SPECS) != OD_CONNECTOR_DIRECTED_LINK_COUNT:
        raise RuntimeError("OD connector directed link count is not 48.")
    for link_name, start_node, end_node, length, _signal_group in ALL_LINK_SPECS:
        link = world.get_link(link_name)
        if link.start_node.name != start_node or link.end_node.name != end_node:
            raise RuntimeError(f"Link {link_name} endpoints do not match the spec.")
        if link.length != length or length != 200:
            raise RuntimeError(f"Link {link_name} length is {link.length!r}.")
        if link.number_of_lanes != NUMBER_OF_LANES:
            raise RuntimeError(f"Link {link_name} lane count is not 1.")
        if link.free_flow_speed != FREE_FLOW_SPEED or link.u != FREE_FLOW_SPEED:
            raise RuntimeError(f"Link {link_name} free-flow speed is not 60 km/h.")
        if link.jam_density != JAM_DENSITY:
            raise RuntimeError(f"Link {link_name} jam density is {link.jam_density!r}.")
    if len(INTERNAL_GRID_NODES) != 36 or INTERNAL_GRID_NODE_COUNT != 36:
        raise RuntimeError(
            f"INTERNAL_GRID_NODES has {len(INTERNAL_GRID_NODES)} names "
            f"and INTERNAL_GRID_NODE_COUNT is {INTERNAL_GRID_NODE_COUNT}, expected 36."
        )
    if len(EXTERNAL_OD_NODES) != 24 or EXTERNAL_OD_NODE_COUNT != 24:
        raise RuntimeError(
            f"EXTERNAL_OD_NODES has {len(EXTERNAL_OD_NODES)} names "
            f"and EXTERNAL_OD_NODE_COUNT is {EXTERNAL_OD_NODE_COUNT}, expected 24."
        )
    for node_name in INTERNAL_GRID_NODES:
        node = world.get_node(node_name)
        if node.prohibit_immediate_u_turn is not True:
            raise RuntimeError(
                f"Internal node {node_name} prohibit_immediate_u_turn is "
                f"{node.prohibit_immediate_u_turn!r}, expected True."
            )
    for node_name in EXTERNAL_OD_NODES:
        node = world.get_node(node_name)
        if node.prohibit_immediate_u_turn is not False:
            raise RuntimeError(
                f"External OD node {node_name} prohibit_immediate_u_turn is "
                f"{node.prohibit_immediate_u_turn!r}, expected False."
            )
    if world.DUO_UPDATE_TIME != EXPECTED_DUO_UPDATE_TIME:
        raise RuntimeError(
            f"World.DUO_UPDATE_TIME is {world.DUO_UPDATE_TIME!r}, "
            f"expected {EXPECTED_DUO_UPDATE_TIME}."
        )


def add_vehicles_to_world(world: World, plans: list[dict]) -> None:
    for plan in plans:
        world.addVehicle(
            plan["origin"],
            plan["destination"],
            plan["departure_time"],
            name=plan["name"],
        )


def _state_counts(world: World) -> dict[str, int]:
    counts = {"home": 0, "wait": 0, "run": 0, "end": 0}
    for vehicle in world.VEHICLES.values():
        state_value = vehicle.state
        if state_value not in counts:
            raise RuntimeError(f"Vehicle {vehicle.name} has unexpected state {state_value!r}.")
        counts[state_value] = counts[state_value] + 1
    return counts


def _all_link_vehicle_count(world: World) -> int:
    total = 0
    for link in world.LINKS:
        total = total + len(link.vehicles)
    return total


def verify_fcfs_full_completion(world: World, plans: list[dict]) -> dict:
    """Require full completion before any formal output directory is created."""
    if world.T != EXPECTED_WORLD_T_AFTER_SIM:
        raise RuntimeError(
            f"After exec_simulation, expected World.T=={EXPECTED_WORLD_T_AFTER_SIM}, "
            f"got {world.T!r}."
        )
    if world.DELTAT != 1:
        raise RuntimeError(f"World.DELTAT is {world.DELTAT!r}, expected 1.")
    if len(world.VEHICLES) != NUM_VEHICLES:
        raise RuntimeError(f"World vehicle count is {len(world.VEHICLES)}, expected 3000.")
    if len(plans) != NUM_VEHICLES:
        raise RuntimeError(f"Plan count is {len(plans)}, expected 3000.")

    plan_names = _ordered_vehicle_names(plans)
    world_names = []
    for vehicle_name in world.VEHICLES.keys():
        world_names.append(vehicle_name)
    if sorted(world_names) != sorted(plan_names):
        raise RuntimeError("World vehicle names do not match the vehicle plan.")

    counts = _state_counts(world)
    if counts["home"] != 0 or counts["wait"] != 0 or counts["run"] != 0:
        raise RuntimeError(
            "FCFS completion left non-end vehicles. "
            f"home={counts['home']} wait={counts['wait']} run={counts['run']} end={counts['end']}."
        )
    if counts["end"] != NUM_VEHICLES:
        raise RuntimeError(f"end count is {counts['end']}, expected 3000.")

    link_vehicle_count = _all_link_vehicle_count(world)
    if link_vehicle_count != 0:
        raise RuntimeError(
            "Full completion requires every link, including OD connectors, to have "
            f"0 vehicles. got {link_vehicle_count}."
        )

    for plan in plans:
        vehicle = world.VEHICLES[plan["name"]]
        if type(vehicle.departure_time) is not int:
            raise RuntimeError(
                f"{vehicle.name} departure_time is not a Python int: {vehicle.departure_time!r}."
            )
        if vehicle.departure_time < DEPARTURE_START or vehicle.departure_time > DEPARTURE_END:
            raise RuntimeError(
                f"{vehicle.name} departure timestep {vehicle.departure_time} is outside "
                f"T={DEPARTURE_START}..{DEPARTURE_END}."
            )
        if type(vehicle.arrival_time) is not int:
            raise RuntimeError(
                f"{vehicle.name} arrival_time is not a Python int: {vehicle.arrival_time!r}."
            )
        if vehicle.arrival_time < 0 or vehicle.arrival_time > FINAL_OBSERVATION_TIMESTEP:
            raise RuntimeError(
                f"{vehicle.name} arrival_time {vehicle.arrival_time} is not a valid "
                f"timestep through T={FINAL_OBSERVATION_TIMESTEP}."
            )
        if vehicle.state != "end":
            raise RuntimeError(f"{vehicle.name} state is {vehicle.state!r}, expected 'end'.")

    return {
        "final_world_t": world.T,
        "final_vehicle_state_counts": counts,
        "all_link_vehicle_count": link_vehicle_count,
        "full_trip_completion": True,
        "traffic_clearance_completed": True,
    }


# ---------------------------------------------------------------------------
# 5. Evaluation checks. Identities use integer timesteps, then seconds.
# ---------------------------------------------------------------------------

def build_comparison_metadata(plan_audit: dict, cohort_hashes: dict[str, str]) -> dict:
    metadata = {
        "scenario_name": SCENARIO_NAME,
        "method_name": METHOD_NAME,
        "node_control_method": NODE_CONTROL_METHOD,
        "traffic_seed": RANDOM_SEED,
        "demand_generation_seed": DEMAND_GEN_SEED,
        "true_vot_generation_seed": VOT_SEED,
        "cohort_assignment_seed": NONPARTICIPATION_SEED,
        "vehicle_plan_sha256": plan_audit["vehicle_plan_sha256"],
        "participation_assignment_sha256": cohort_hashes["participation_assignment_sha256"],
        "nonparticipating_name_sha256": cohort_hashes["nonparticipating_name_sha256"],
        "participating_name_sha256": cohort_hashes["participating_name_sha256"],
        "vehicle_count": NUM_VEHICLES,
        "departure_start": DEPARTURE_START,
        "departure_end": DEPARTURE_END,
        "grid_size": GRID_SIZE,
        "link_length_m": INTERNAL_LINK_LENGTH,
        "free_flow_speed_mps": FREE_FLOW_SPEED,
        "validation_scope": VALIDATION_SCOPE,
        "source_fcfs_script": SOURCE_FCFS_SCRIPT,
        "source_route_conditional_validation_script": (
            SOURCE_ROUTE_CONDITIONAL_VALIDATION_SCRIPT
        ),
        "production_source_state_note": PRODUCTION_SOURCE_STATE_NOTE,
        "current_seed_contract_note": CURRENT_SEED_CONTRACT_NOTE,
        "future_compatibility_note": FUTURE_COMPATIBILITY_NOTE,
    }
    for key, value in metadata.items():
        if isinstance(value, (World, Vehicle, Node, Link, Analyzer)):
            raise RuntimeError(f"comparison_metadata[{key!r}] contains a simulation object.")
        if not isinstance(value, (str, int, float, bool)):
            raise RuntimeError(
                f"comparison_metadata[{key!r}] is not a scalar. got {value!r}."
            )
        if isinstance(value, bool):
            continue
        if isinstance(value, float) and math.isfinite(value) is not True:
            raise RuntimeError(f"comparison_metadata[{key!r}] is not finite: {value!r}.")
    return metadata


def _require_close(left: float, right: float, label: str, abs_tol: float) -> None:
    if left == right:
        return
    if math.isclose(float(left), float(right), rel_tol=0.0, abs_tol=abs_tol):
        return
    raise RuntimeError(
        f"{label} mismatch. left={left!r} right={right!r} abs_tol={abs_tol}."
    )


def _empty_cohort_bucket() -> dict:
    return {
        "vehicle_count": 0,
        "od_steps": 0,
        "route_conditional_steps": 0,
        "detour_steps": 0,
        "od_minimum_s": 0.0,
        "route_conditional_minimum_s": 0.0,
        "detour_s": 0.0,
        "weighted_od": 0.0,
        "weighted_route_conditional": 0.0,
        "weighted_detour": 0.0,
    }


def _check_one_vehicle_identity(record) -> None:
    od_steps = record.od_based_waiting_time_timesteps
    route_conditional_steps = record.route_conditional_waiting_time_timesteps
    detour_steps = record.detour_time_timesteps
    if od_steps != route_conditional_steps + detour_steps:
        raise RuntimeError(
            "Vehicle timestep identity failed. "
            f"vehicle={record.vehicle_name!r} "
            f"od_based={od_steps} route_conditional={route_conditional_steps} "
            f"detour={detour_steps}."
        )
    if route_conditional_steps != record.cumulative_waiting_time_timesteps:
        raise RuntimeError(
            "Route-Conditional timesteps do not match cumulative_waiting_time_timesteps. "
            f"vehicle={record.vehicle_name!r} "
            f"route_conditional={route_conditional_steps} "
            f"cumulative={record.cumulative_waiting_time_timesteps}."
        )
    if record.route_conditional_waiting_time_s != record.cumulative_waiting_time_s:
        raise RuntimeError(
            "Route-Conditional seconds do not match cumulative_waiting_time_s. "
            f"vehicle={record.vehicle_name!r}."
        )
    if record.weighted_route_conditional_waiting_time != record.weighted_cumulative_waiting_time:
        raise RuntimeError(
            "Route-Conditional weighted value does not match "
            "weighted_cumulative_waiting_time. "
            f"vehicle={record.vehicle_name!r}."
        )
    if record.route_conditional_minimum_trip_timesteps != record.reference_minimum_trip_timesteps:
        raise RuntimeError(
            "Route-Conditional minimum timesteps do not match the historical field. "
            f"vehicle={record.vehicle_name!r}."
        )
    if record.route_conditional_minimum_trip_time_s != record.minimum_trip_time_s:
        raise RuntimeError(
            "Route-Conditional minimum seconds do not match minimum_trip_time_s. "
            f"vehicle={record.vehicle_name!r}."
        )
    _require_close(
        record.weighted_od_based_waiting_time,
        record.weighted_route_conditional_waiting_time + record.weighted_detour_time,
        f"{record.vehicle_name} weighted identity",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    if od_steps < 0 or route_conditional_steps < 0 or detour_steps < 0:
        raise RuntimeError(
            "A vehicle waiting or detour timestep is negative. "
            f"vehicle={record.vehicle_name!r} od_based={od_steps} "
            f"route_conditional={route_conditional_steps} detour={detour_steps}."
        )


def verify_evaluation_result(result, plans, vot_by_name, cohort_by_name, world) -> dict:
    records = result.vehicle_records
    summary = result.summary
    counters = result.counters
    if world.T != EXPECTED_WORLD_T_AFTER_SIM:
        raise RuntimeError(
            "Evaluation changed or did not keep World.T. "
            f"got {world.T!r}."
        )
    if world.DELTAT != 1:
        raise RuntimeError(f"World.DELTAT is {world.DELTAT!r}, expected 1.")
    if len(records) != NUM_VEHICLES:
        raise RuntimeError(f"Vehicle record count is {len(records)}, expected 3000.")
    if summary.vehicle_count != NUM_VEHICLES:
        raise RuntimeError(f"summary.vehicle_count is {summary.vehicle_count}, expected 3000.")
    if summary.method_name != METHOD_NAME:
        raise RuntimeError(f"summary.method_name is {summary.method_name!r}, expected 'fcfs'.")
    if counters.evaluated_vehicle_count != NUM_VEHICLES:
        raise RuntimeError(
            f"evaluated_vehicle_count is {counters.evaluated_vehicle_count}, expected 3000."
        )

    if counters.reference_replay_run_count != counters.unique_physical_route_count:
        raise RuntimeError(
            "reference_replay_run_count does not match unique physical routes. "
            f"replay={counters.reference_replay_run_count} "
            f"unique={counters.unique_physical_route_count}."
        )
    expected_route_reuse = counters.evaluated_vehicle_count - counters.unique_physical_route_count
    if counters.reference_reuse_count != expected_route_reuse:
        raise RuntimeError(
            "reference_reuse_count does not match vehicles minus unique routes. "
            f"reuse={counters.reference_reuse_count} expected={expected_route_reuse}."
        )
    if len(result.reference_results_by_physical_key) != counters.unique_physical_route_count:
        raise RuntimeError(
            "Route-Conditional reference result count does not match "
            "unique_physical_route_count."
        )

    if counters.od_reference_replay_run_count != counters.unique_od_reference_count:
        raise RuntimeError(
            "od_reference_replay_run_count does not match unique OD references. "
            f"replay={counters.od_reference_replay_run_count} "
            f"unique={counters.unique_od_reference_count}."
        )
    expected_od_reuse = counters.evaluated_vehicle_count - counters.unique_od_reference_count
    if counters.od_reference_reuse_count != expected_od_reuse:
        raise RuntimeError(
            "od_reference_reuse_count does not match vehicles minus unique ODs. "
            f"reuse={counters.od_reference_reuse_count} expected={expected_od_reuse}."
        )
    if len(result.od_reference_results_by_od_key) != counters.unique_od_reference_count:
        raise RuntimeError(
            "OD reference result count does not match unique_od_reference_count."
        )

    if counters.negative_cumulative_waiting_time_count != 0:
        raise RuntimeError("negative_cumulative_waiting_time_count is not 0.")
    if counters.negative_od_based_waiting_time_count != 0:
        raise RuntimeError("negative_od_based_waiting_time_count is not 0.")
    if counters.negative_detour_time_count != 0:
        raise RuntimeError("negative_detour_time_count is not 0.")
    if counters.validation_failure_count != 0:
        raise RuntimeError("validation_failure_count is not 0.")
    if counters.od_reference_validation_failure_count != 0:
        raise RuntimeError("od_reference_validation_failure_count is not 0.")
    if counters.incomplete_vehicle_count != 0:
        raise RuntimeError("incomplete_vehicle_count is not 0.")

    signature_digest = result.network_free_flow_signature_digest
    if not isinstance(signature_digest, str) or signature_digest == "":
        raise RuntimeError(
            f"network_free_flow_signature_digest is empty or not a string: {signature_digest!r}."
        )
    for stored in result.reference_results_by_physical_key.values():
        if stored.validation_passed is not True:
            raise RuntimeError("A Route-Conditional reference result is not validated.")
    for od_key, stored_od in result.od_reference_results_by_od_key.items():
        if stored_od.validation_passed is not True:
            raise RuntimeError(f"OD reference result {od_key!r} is not validated.")
        if stored_od.network_free_flow_signature_digest != signature_digest:
            raise RuntimeError(
                f"OD reference result {od_key!r} digest does not match the evaluation."
            )

    plan_names = _ordered_vehicle_names(plans)
    record_names = []
    total_od_steps = 0
    total_route_conditional_steps = 0
    total_detour_steps = 0
    total_od_minimum_s = 0.0
    total_route_conditional_minimum_s = 0.0
    total_detour_s = 0.0
    total_weighted_od = 0.0
    total_weighted_route_conditional = 0.0
    total_weighted_detour = 0.0
    cohort_buckets = {}
    identity_count = 0
    for record in records:
        record_names.append(record.vehicle_name)
        if record.method_name != METHOD_NAME:
            raise RuntimeError(
                f"{record.vehicle_name} method_name is {record.method_name!r}, expected 'fcfs'."
            )
        if record.method_specific_participation_status is not None:
            raise RuntimeError(
                f"{record.vehicle_name} has method_specific_participation_status "
                f"{record.method_specific_participation_status!r}. FCFS must leave it unset."
            )
        if record.od_reference_signature_digest != signature_digest:
            raise RuntimeError(
                f"{record.vehicle_name} OD signature digest does not match the evaluation."
            )
        if record.true_vot_per_second != vot_by_name[record.vehicle_name]:
            raise RuntimeError(
                f"{record.vehicle_name} true_vot_per_second does not match the ledger."
            )
        if record.evaluation_cohort != cohort_by_name[record.vehicle_name]:
            raise RuntimeError(
                f"{record.vehicle_name} evaluation_cohort does not match the ledger."
            )
        _check_one_vehicle_identity(record)
        identity_count = identity_count + 1
        total_od_steps = total_od_steps + record.od_based_waiting_time_timesteps
        total_route_conditional_steps = (
            total_route_conditional_steps + record.route_conditional_waiting_time_timesteps
        )
        total_detour_steps = total_detour_steps + record.detour_time_timesteps
        total_od_minimum_s = total_od_minimum_s + record.od_minimum_free_flow_trip_time_s
        total_route_conditional_minimum_s = (
            total_route_conditional_minimum_s + record.route_conditional_minimum_trip_time_s
        )
        total_detour_s = total_detour_s + record.detour_time_s
        total_weighted_od = total_weighted_od + record.weighted_od_based_waiting_time
        total_weighted_route_conditional = (
            total_weighted_route_conditional + record.weighted_route_conditional_waiting_time
        )
        total_weighted_detour = total_weighted_detour + record.weighted_detour_time
        bucket = cohort_buckets.get(record.evaluation_cohort)
        if bucket is None:
            bucket = _empty_cohort_bucket()
            cohort_buckets[record.evaluation_cohort] = bucket
        bucket["vehicle_count"] = bucket["vehicle_count"] + 1
        bucket["od_steps"] = bucket["od_steps"] + record.od_based_waiting_time_timesteps
        bucket["route_conditional_steps"] = (
            bucket["route_conditional_steps"] + record.route_conditional_waiting_time_timesteps
        )
        bucket["detour_steps"] = bucket["detour_steps"] + record.detour_time_timesteps
        bucket["od_minimum_s"] = bucket["od_minimum_s"] + record.od_minimum_free_flow_trip_time_s
        bucket["route_conditional_minimum_s"] = (
            bucket["route_conditional_minimum_s"] + record.route_conditional_minimum_trip_time_s
        )
        bucket["detour_s"] = bucket["detour_s"] + record.detour_time_s
        bucket["weighted_od"] = bucket["weighted_od"] + record.weighted_od_based_waiting_time
        bucket["weighted_route_conditional"] = (
            bucket["weighted_route_conditional"] + record.weighted_route_conditional_waiting_time
        )
        bucket["weighted_detour"] = bucket["weighted_detour"] + record.weighted_detour_time
    if record_names != plan_names:
        raise RuntimeError("Vehicle record order does not match the vehicle plan order.")
    if identity_count != NUM_VEHICLES:
        raise RuntimeError(
            f"Vehicle identity check count is {identity_count}, expected 3000."
        )
    if total_od_steps != total_route_conditional_steps + total_detour_steps:
        raise RuntimeError(
            "Overall timestep identity failed. "
            f"od_based={total_od_steps} route_conditional={total_route_conditional_steps} "
            f"detour={total_detour_steps}."
        )

    world_names = []
    for vehicle_name in world.VEHICLES.keys():
        world_names.append(vehicle_name)
    if sorted(world_names) != sorted(plan_names):
        raise RuntimeError("World names and vehicle plan names differ after evaluation.")
    if sorted(vot_by_name.keys()) != sorted(plan_names):
        raise RuntimeError("true VOT ledger names do not match the vehicle plan.")
    if sorted(cohort_by_name.keys()) != sorted(plan_names):
        raise RuntimeError("evaluation cohort ledger names do not match the vehicle plan.")

    # Primary metrics come from the OD-based fields. Route-Conditional uses its properties.
    awt_s = summary.average_waiting_time_s
    awwt = summary.average_weighted_waiting_time
    route_conditional_awt_s = summary.route_conditional_average_waiting_time_s
    route_conditional_awwt = summary.route_conditional_average_weighted_waiting_time
    average_detour_time_s = summary.average_detour_time_s
    average_weighted_detour_time = summary.average_weighted_detour_time

    awt_from_timesteps = total_od_steps / NUM_VEHICLES
    route_conditional_awt_from_timesteps = total_route_conditional_steps / NUM_VEHICLES
    average_detour_from_timesteps = total_detour_steps / NUM_VEHICLES
    _require_close(awt_s, awt_from_timesteps, "AWT versus timestep sum", AUDIT_ABS_TOL)
    _require_close(
        route_conditional_awt_s,
        route_conditional_awt_from_timesteps,
        "Route-Conditional AWT versus timestep sum",
        AUDIT_ABS_TOL,
    )
    _require_close(
        average_detour_time_s,
        average_detour_from_timesteps,
        "average detour versus timestep sum",
        AUDIT_ABS_TOL,
    )
    _require_close(
        awt_s,
        route_conditional_awt_s + average_detour_time_s,
        "overall AWT identity",
        AUDIT_ABS_TOL,
    )
    _require_close(
        awwt,
        route_conditional_awwt + average_weighted_detour_time,
        "overall AWWT identity",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        summary.total_od_based_waiting_time_s,
        float(total_od_steps),
        "total OD-based seconds versus timestep sum",
        AUDIT_ABS_TOL,
    )
    _require_close(
        summary.total_route_conditional_waiting_time_s,
        float(total_route_conditional_steps),
        "total Route-Conditional seconds versus timestep sum",
        AUDIT_ABS_TOL,
    )
    _require_close(
        summary.total_detour_time_s,
        float(total_detour_steps),
        "total detour seconds versus timestep sum",
        AUDIT_ABS_TOL,
    )
    _require_close(
        summary.total_weighted_od_based_waiting_time,
        total_weighted_od,
        "total weighted OD-based versus records",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        summary.total_weighted_route_conditional_waiting_time,
        total_weighted_route_conditional,
        "total weighted Route-Conditional versus records",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        summary.total_weighted_detour_time,
        total_weighted_detour,
        "total weighted detour versus records",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        awwt,
        total_weighted_od / NUM_VEHICLES,
        "AWWT versus record weighted sum",
        WEIGHTED_IDENTITY_ABS_TOL,
    )

    average_od_minimum_s = total_od_minimum_s / NUM_VEHICLES
    average_route_conditional_minimum_s = total_route_conditional_minimum_s / NUM_VEHICLES
    _require_close(
        average_route_conditional_minimum_s - average_od_minimum_s,
        average_detour_time_s,
        "minimum-trip difference versus average detour",
        AUDIT_ABS_TOL,
    )
    if summary.route_conditional_average_waiting_time_s != summary.average_cumulative_waiting_time_s:
        raise RuntimeError(
            "route_conditional_average_waiting_time_s does not match the historical field."
        )
    if (
        summary.route_conditional_average_weighted_waiting_time
        != summary.average_weighted_cumulative_waiting_time
    ):
        raise RuntimeError(
            "route_conditional_average_weighted_waiting_time does not match the historical field."
        )

    found_cohorts = {}
    cohort_vehicle_total = 0
    cohort_od_steps = 0
    cohort_route_conditional_steps = 0
    cohort_detour_steps = 0
    cohort_od_seconds = 0.0
    cohort_route_conditional_seconds = 0.0
    cohort_detour_seconds = 0.0
    cohort_weighted_od = 0.0
    cohort_weighted_route_conditional = 0.0
    cohort_weighted_detour = 0.0
    for cohort in summary.cohort_summaries:
        found_cohorts[cohort.evaluation_cohort] = cohort
        bucket = cohort_buckets.get(cohort.evaluation_cohort)
        if bucket is None:
            raise RuntimeError(f"Cohort {cohort.evaluation_cohort!r} has no vehicle records.")
        if bucket["vehicle_count"] != cohort.vehicle_count:
            raise RuntimeError(
                f"Cohort {cohort.evaluation_cohort!r} vehicle count does not match records."
            )
        if bucket["od_steps"] != bucket["route_conditional_steps"] + bucket["detour_steps"]:
            raise RuntimeError(
                f"Cohort {cohort.evaluation_cohort!r} timestep identity failed. "
                f"od_based={bucket['od_steps']} "
                f"route_conditional={bucket['route_conditional_steps']} "
                f"detour={bucket['detour_steps']}."
            )
        _require_close(
            cohort.average_waiting_time_s,
            cohort.route_conditional_average_waiting_time_s + cohort.average_detour_time_s,
            f"{cohort.evaluation_cohort} AWT identity",
            AUDIT_ABS_TOL,
        )
        _require_close(
            cohort.average_weighted_waiting_time,
            cohort.route_conditional_average_weighted_waiting_time
            + cohort.average_weighted_detour_time,
            f"{cohort.evaluation_cohort} AWWT identity",
            WEIGHTED_IDENTITY_ABS_TOL,
        )
        _require_close(
            cohort.total_od_based_waiting_time_s,
            float(bucket["od_steps"]),
            f"{cohort.evaluation_cohort} OD seconds versus timesteps",
            AUDIT_ABS_TOL,
        )
        _require_close(
            cohort.total_route_conditional_waiting_time_s,
            float(bucket["route_conditional_steps"]),
            f"{cohort.evaluation_cohort} Route-Conditional seconds versus timesteps",
            AUDIT_ABS_TOL,
        )
        _require_close(
            cohort.total_detour_time_s,
            float(bucket["detour_steps"]),
            f"{cohort.evaluation_cohort} detour seconds versus timesteps",
            AUDIT_ABS_TOL,
        )
        _require_close(
            cohort.total_weighted_od_based_waiting_time,
            bucket["weighted_od"],
            f"{cohort.evaluation_cohort} weighted OD versus records",
            WEIGHTED_IDENTITY_ABS_TOL,
        )
        _require_close(
            cohort.average_waiting_time_s,
            cohort.total_od_based_waiting_time_s / cohort.vehicle_count,
            f"{cohort.evaluation_cohort} AWT denominator",
            AUDIT_ABS_TOL,
        )
        _require_close(
            cohort.average_weighted_waiting_time,
            cohort.total_weighted_od_based_waiting_time / cohort.vehicle_count,
            f"{cohort.evaluation_cohort} AWWT denominator",
            WEIGHTED_IDENTITY_ABS_TOL,
        )
        cohort_vehicle_total = cohort_vehicle_total + cohort.vehicle_count
        cohort_od_steps = cohort_od_steps + bucket["od_steps"]
        cohort_route_conditional_steps = (
            cohort_route_conditional_steps + bucket["route_conditional_steps"]
        )
        cohort_detour_steps = cohort_detour_steps + bucket["detour_steps"]
        cohort_od_seconds = cohort_od_seconds + cohort.total_od_based_waiting_time_s
        cohort_route_conditional_seconds = (
            cohort_route_conditional_seconds + cohort.total_route_conditional_waiting_time_s
        )
        cohort_detour_seconds = cohort_detour_seconds + cohort.total_detour_time_s
        cohort_weighted_od = cohort_weighted_od + cohort.total_weighted_od_based_waiting_time
        cohort_weighted_route_conditional = (
            cohort_weighted_route_conditional
            + cohort.total_weighted_route_conditional_waiting_time
        )
        cohort_weighted_detour = (
            cohort_weighted_detour + cohort.total_weighted_detour_time
        )
    if PARTICIPATING_COHORT not in found_cohorts or NONPARTICIPATING_COHORT not in found_cohorts:
        raise RuntimeError(f"Cohort summaries are {list(found_cohorts.keys())!r}.")
    if found_cohorts[PARTICIPATING_COHORT].vehicle_count != PARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            "Participating cohort count is "
            f"{found_cohorts[PARTICIPATING_COHORT].vehicle_count}, expected 2400."
        )
    if found_cohorts[NONPARTICIPATING_COHORT].vehicle_count != NONPARTICIPATING_VEHICLE_COUNT:
        raise RuntimeError(
            "Nonparticipating cohort count is "
            f"{found_cohorts[NONPARTICIPATING_COHORT].vehicle_count}, expected 600."
        )
    if cohort_vehicle_total != NUM_VEHICLES:
        raise RuntimeError("Cohort vehicle counts do not add up to 3000.")
    if cohort_od_steps != total_od_steps:
        raise RuntimeError("Cohort OD timestep sums do not match the overall sum.")
    if cohort_route_conditional_steps != total_route_conditional_steps:
        raise RuntimeError("Cohort Route-Conditional timestep sums do not match the overall sum.")
    if cohort_detour_steps != total_detour_steps:
        raise RuntimeError("Cohort detour timestep sums do not match the overall sum.")
    _require_close(
        cohort_od_seconds,
        summary.total_od_based_waiting_time_s,
        "cohort OD seconds versus overall",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        cohort_route_conditional_seconds,
        summary.total_route_conditional_waiting_time_s,
        "cohort Route-Conditional seconds versus overall",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        cohort_detour_seconds,
        summary.total_detour_time_s,
        "cohort detour seconds versus overall",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        cohort_weighted_od,
        summary.total_weighted_od_based_waiting_time,
        "cohort weighted OD versus overall",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        cohort_weighted_route_conditional,
        summary.total_weighted_route_conditional_waiting_time,
        "cohort weighted Route-Conditional versus overall",
        WEIGHTED_IDENTITY_ABS_TOL,
    )
    _require_close(
        cohort_weighted_detour,
        summary.total_weighted_detour_time,
        "cohort weighted detour versus overall",
        WEIGHTED_IDENTITY_ABS_TOL,
    )

    _reject_simulation_objects(result)
    return {
        "awt_s": awt_s,
        "awwt": awwt,
        "route_conditional_awt_s": route_conditional_awt_s,
        "route_conditional_awwt": route_conditional_awwt,
        "average_detour_time_s": average_detour_time_s,
        "average_weighted_detour_time": average_weighted_detour_time,
        "total_od_based_waiting_time_s": summary.total_od_based_waiting_time_s,
        "total_weighted_od_based_waiting_time": summary.total_weighted_od_based_waiting_time,
        "total_route_conditional_waiting_time_s": summary.total_route_conditional_waiting_time_s,
        "total_weighted_route_conditional_waiting_time": (
            summary.total_weighted_route_conditional_waiting_time
        ),
        "total_detour_time_s": summary.total_detour_time_s,
        "total_weighted_detour_time": summary.total_weighted_detour_time,
        "average_od_minimum_free_flow_trip_time_s": average_od_minimum_s,
        "average_route_conditional_minimum_trip_time_s": average_route_conditional_minimum_s,
        "vehicle_timestep_identity_count": identity_count,
        "overall_identity_passed": True,
        "cohort_identity_passed": True,
        "weighted_identity_passed": True,
        "unique_od_reference_count": counters.unique_od_reference_count,
        "od_reference_replay_run_count": counters.od_reference_replay_run_count,
        "od_reference_reuse_count": counters.od_reference_reuse_count,
        "unique_physical_route_count": counters.unique_physical_route_count,
        "reference_replay_run_count": counters.reference_replay_run_count,
        "reference_reuse_count": counters.reference_reuse_count,
        "network_free_flow_signature_digest": signature_digest,
    }


def _reject_simulation_objects(value, seen=None) -> None:
    if seen is None:
        seen = []
    if id(value) in seen:
        return
    seen.append(id(value))
    if isinstance(value, (World, Vehicle, Node, Link, Analyzer)):
        raise RuntimeError(
            "Evaluation result contains a simulation object "
            f"({type(value).__name__})."
        )
    if isinstance(value, (str, bytes, int, float, bool, type(None))):
        return
    if isinstance(value, dict):
        for key, item in value.items():
            _reject_simulation_objects(key, seen)
            _reject_simulation_objects(item, seen)
        return
    items = getattr(value, "items", None)
    if callable(items):
        for key, item in value.items():
            _reject_simulation_objects(key, seen)
            _reject_simulation_objects(item, seen)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _reject_simulation_objects(item, seen)
        return
    fields = getattr(value, "__dataclass_fields__", None)
    if fields is not None:
        for field_name in fields:
            _reject_simulation_objects(getattr(value, field_name), seen)


# ---------------------------------------------------------------------------
# 6. Formal output. The directory is created only after the checks above pass.
# ---------------------------------------------------------------------------

def _refuse_existing_output_directory() -> None:
    if SCENARIO_NAME == OLD_ROUTE_CONDITIONAL_SCENARIO_NAME:
        raise RuntimeError("The new scenario name matches the old Route-Conditional output.")
    if SCENARIO_NAME == OLD_REFERENCE_VALIDATION_SCENARIO_NAME:
        raise RuntimeError("The new scenario name matches the old reference-validation output.")
    if SCENARIO_NAME == SOURCE_FORMAL_FCFS_SCENARIO_NAME:
        raise RuntimeError(
            "This script must not reuse the formal FCFS scenario name or its output directory."
        )
    if SCENARIO_NAME == EXISTING_PROHIBIT_FCFS_SCENARIO_NAME:
        raise RuntimeError(
            "This script must not reuse the existing 3,000-vehicle prohibit "
            "FCFS scenario name or its output directory."
        )
    if SCENARIO_NAME == PAIRED_600S_FORMAL_AUDIT_SCENARIO_NAME:
        raise RuntimeError(
            "This script must not reuse the paired 3,000-vehicle 600-second "
            "formal-audit scenario name or its output directory."
        )
    if "_prohibit_immediate_u_turn" not in SCENARIO_NAME:
        raise RuntimeError("Scenario name must identify prohibit_immediate_u_turn.")
    if not SCENARIO_NAME.endswith("_duo_update_50s_formal_audit"):
        raise RuntimeError("Scenario name must end with _duo_update_50s_formal_audit.")
    existing_prohibit_output_dir = (
        REPO_ROOT / "research_outputs" / "trial" / EXISTING_PROHIBIT_FCFS_SCENARIO_NAME
    )
    if TRIAL_OUTPUT_DIR.resolve() == existing_prohibit_output_dir.resolve():
        raise RuntimeError(
            "Output directory must differ from the existing 3,000-vehicle "
            "prohibit FCFS output."
        )
    paired_600s_output_dir = (
        REPO_ROOT / "research_outputs" / "trial" / PAIRED_600S_FORMAL_AUDIT_SCENARIO_NAME
    )
    if TRIAL_OUTPUT_DIR.resolve() == paired_600s_output_dir.resolve():
        raise RuntimeError(
            "Output directory must differ from the paired 3,000-vehicle "
            "600-second formal-audit output."
        )
    if TRIAL_OUTPUT_DIR.exists():
        raise RuntimeError(
            f"Output directory already exists: {TRIAL_OUTPUT_DIR}. "
            "This script does not overwrite it."
        )


def _json_number_list(values) -> str:
    numbers = []
    for value in values:
        numbers.append(value)
    return json.dumps(numbers)


def _json_text_list(values) -> str:
    texts = []
    for value in values:
        texts.append(str(value))
    return json.dumps(texts)


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite {path}.")
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def build_vehicle_rows(result) -> list[dict]:
    rows = []
    for record in result.vehicle_records:
        physical_key = record.physical_route_key
        lengths = []
        speeds = []
        for pair in physical_key[1]:
            lengths.append(pair[0])
            speeds.append(pair[1])
        status = record.method_specific_participation_status
        if status is None:
            status_cell = ""
        else:
            status_cell = status
        rows.append(
            {
                "scenario_name": SCENARIO_NAME,
                "method_name": record.method_name,
                "vehicle_name": record.vehicle_name,
                "origin_name": record.origin_name,
                "destination_name": record.destination_name,
                "evaluation_cohort": record.evaluation_cohort,
                "method_specific_participation_status": status_cell,
                "true_vot_per_second": record.true_vot_per_second,
                "actual_departure_timestep": record.actual_departure_timestep,
                "actual_arrival_timestep": record.actual_arrival_timestep,
                "actual_trip_timesteps": record.actual_trip_timesteps,
                "actual_travel_time_s": record.actual_travel_time_s,
                "od_reference_signature_digest": record.od_reference_signature_digest,
                "od_reference_route_audit_identity": _json_text_list(
                    record.od_reference_route_audit_identity
                ),
                "od_reference_departure_timestep": record.od_reference_departure_timestep,
                "od_reference_arrival_timestep": record.od_reference_arrival_timestep,
                "od_minimum_free_flow_trip_timesteps": (
                    record.od_minimum_free_flow_trip_timesteps
                ),
                "od_minimum_free_flow_trip_time_s": record.od_minimum_free_flow_trip_time_s,
                "route_audit_identity": _json_text_list(record.route_audit_identity),
                "reference_departure_timestep": record.reference_departure_timestep,
                "reference_arrival_timestep": record.reference_arrival_timestep,
                "route_conditional_minimum_trip_timesteps": (
                    record.route_conditional_minimum_trip_timesteps
                ),
                "route_conditional_minimum_trip_time_s": (
                    record.route_conditional_minimum_trip_time_s
                ),
                "od_based_waiting_time_timesteps": record.od_based_waiting_time_timesteps,
                "od_based_waiting_time_s": record.od_based_waiting_time_s,
                "weighted_od_based_waiting_time": record.weighted_od_based_waiting_time,
                "route_conditional_waiting_time_timesteps": (
                    record.route_conditional_waiting_time_timesteps
                ),
                "route_conditional_waiting_time_s": record.route_conditional_waiting_time_s,
                "weighted_route_conditional_waiting_time": (
                    record.weighted_route_conditional_waiting_time
                ),
                "detour_time_timesteps": record.detour_time_timesteps,
                "detour_time_s": record.detour_time_s,
                "weighted_detour_time": record.weighted_detour_time,
                "cumulative_waiting_time_timesteps": record.cumulative_waiting_time_timesteps,
                "cumulative_waiting_time_s": record.cumulative_waiting_time_s,
                "weighted_cumulative_waiting_time": record.weighted_cumulative_waiting_time,
                "physical_route_deltat": physical_key[0],
                "physical_route_link_lengths": _json_number_list(lengths),
                "physical_route_link_free_flow_speeds": _json_number_list(speeds),
            }
        )
    return rows


def build_cohort_rows(result) -> list[dict]:
    rows = []
    for cohort in result.summary.cohort_summaries:
        rows.append(
            {
                "scenario_name": SCENARIO_NAME,
                "method_name": result.summary.method_name,
                "evaluation_cohort": cohort.evaluation_cohort,
                "vehicle_count": cohort.vehicle_count,
                "total_od_based_waiting_time_s": cohort.total_od_based_waiting_time_s,
                "average_waiting_time_s": cohort.average_waiting_time_s,
                "total_weighted_od_based_waiting_time": (
                    cohort.total_weighted_od_based_waiting_time
                ),
                "average_weighted_waiting_time": cohort.average_weighted_waiting_time,
                "total_route_conditional_waiting_time_s": (
                    cohort.total_route_conditional_waiting_time_s
                ),
                "route_conditional_average_waiting_time_s": (
                    cohort.route_conditional_average_waiting_time_s
                ),
                "total_weighted_route_conditional_waiting_time": (
                    cohort.total_weighted_route_conditional_waiting_time
                ),
                "route_conditional_average_weighted_waiting_time": (
                    cohort.route_conditional_average_weighted_waiting_time
                ),
                "total_detour_time_s": cohort.total_detour_time_s,
                "average_detour_time_s": cohort.average_detour_time_s,
                "total_weighted_detour_time": cohort.total_weighted_detour_time,
                "average_weighted_detour_time": cohort.average_weighted_detour_time,
                "total_cumulative_waiting_time_s": cohort.total_cumulative_waiting_time_s,
                "average_cumulative_waiting_time_s": cohort.average_cumulative_waiting_time_s,
                "total_weighted_cumulative_waiting_time": (
                    cohort.total_weighted_cumulative_waiting_time
                ),
                "average_weighted_cumulative_waiting_time": (
                    cohort.average_weighted_cumulative_waiting_time
                ),
            }
        )
    return rows


def build_vot_cohort_rows(plans, vot_by_name, cohort_by_name) -> list[dict]:
    rows = []
    for plan in plans:
        vehicle_name = plan["name"]
        rows.append(
            {
                "vehicle_name": vehicle_name,
                "origin": plan["origin"],
                "destination": plan["destination"],
                "departure_timestep": plan["departure_time"],
                "evaluation_cohort": cohort_by_name[vehicle_name],
                "true_vot_per_second": vot_by_name[vehicle_name],
                "traffic_seed": RANDOM_SEED,
                "demand_gen_seed": DEMAND_GEN_SEED,
                "vot_seed": VOT_SEED,
                "cohort_assignment_seed": NONPARTICIPATION_SEED,
            }
        )
    return rows


def _counter_payload(counters) -> dict:
    return {
        "evaluated_vehicle_count": counters.evaluated_vehicle_count,
        "unique_physical_route_count": counters.unique_physical_route_count,
        "reference_replay_run_count": counters.reference_replay_run_count,
        "reference_reuse_count": counters.reference_reuse_count,
        "unique_audit_identity_count": counters.unique_audit_identity_count,
        "duplicate_audit_identity_observation_count": (
            counters.duplicate_audit_identity_observation_count
        ),
        "incomplete_vehicle_count": counters.incomplete_vehicle_count,
        "validation_failure_count": counters.validation_failure_count,
        "negative_cumulative_waiting_time_count": (
            counters.negative_cumulative_waiting_time_count
        ),
        "unique_od_reference_count": counters.unique_od_reference_count,
        "od_reference_replay_run_count": counters.od_reference_replay_run_count,
        "od_reference_reuse_count": counters.od_reference_reuse_count,
        "unique_od_route_audit_identity_count": counters.unique_od_route_audit_identity_count,
        "duplicate_od_route_audit_identity_observation_count": (
            counters.duplicate_od_route_audit_identity_observation_count
        ),
        "od_reference_validation_failure_count": (
            counters.od_reference_validation_failure_count
        ),
        "negative_od_based_waiting_time_count": counters.negative_od_based_waiting_time_count,
        "negative_detour_time_count": counters.negative_detour_time_count,
    }


def build_summary_payload(result, evaluation_facts: dict) -> dict:
    return {
        "scenario_name": SCENARIO_NAME,
        "method_name": result.summary.method_name,
        "validation_scope": VALIDATION_SCOPE,
        "common_seed_rng_rerun": COMMON_SEED_RNG_RERUN,
        "reference_equality_comparison_performed": REFERENCE_EQUALITY_COMPARISON_PERFORMED,
        "later_fcfs_tvt_mp_vot_travel_time_comparison_input": (
            LATER_FCFS_TVT_MP_VOT_TRAVEL_TIME_COMPARISON_INPUT
        ),
        "common_seed_rng_production_active": COMMON_SEED_RNG_PRODUCTION_ACTIVE,
        "run_purpose_note": RUN_PURPOSE_NOTE,
        "clearance_timesteps": FCFS_CLEARANCE_TIMESTEPS,
        "production_source_state_note": PRODUCTION_SOURCE_STATE_NOTE,
        "future_compatibility_note": FUTURE_COMPATIBILITY_NOTE,
        "vehicle_count": result.summary.vehicle_count,
        "AWT_s": evaluation_facts["awt_s"],
        "AWWT": evaluation_facts["awwt"],
        "route_conditional_AWT_s": evaluation_facts["route_conditional_awt_s"],
        "route_conditional_AWWT": evaluation_facts["route_conditional_awwt"],
        "average_detour_time_s": evaluation_facts["average_detour_time_s"],
        "average_weighted_detour_time": evaluation_facts["average_weighted_detour_time"],
        "average_od_minimum_free_flow_trip_time_s": (
            evaluation_facts["average_od_minimum_free_flow_trip_time_s"]
        ),
        "average_route_conditional_minimum_trip_time_s": (
            evaluation_facts["average_route_conditional_minimum_trip_time_s"]
        ),
        "total_od_based_waiting_time_s": evaluation_facts["total_od_based_waiting_time_s"],
        "total_weighted_od_based_waiting_time": (
            evaluation_facts["total_weighted_od_based_waiting_time"]
        ),
        "total_route_conditional_waiting_time_s": (
            evaluation_facts["total_route_conditional_waiting_time_s"]
        ),
        "total_weighted_route_conditional_waiting_time": (
            evaluation_facts["total_weighted_route_conditional_waiting_time"]
        ),
        "total_detour_time_s": evaluation_facts["total_detour_time_s"],
        "total_weighted_detour_time": evaluation_facts["total_weighted_detour_time"],
        "network_free_flow_signature_digest": (
            evaluation_facts["network_free_flow_signature_digest"]
        ),
        "vehicle_timestep_identity_count": evaluation_facts["vehicle_timestep_identity_count"],
        "overall_identity_passed": evaluation_facts["overall_identity_passed"],
        "cohort_identity_passed": evaluation_facts["cohort_identity_passed"],
        "weighted_identity_passed": evaluation_facts["weighted_identity_passed"],
        "cohorts": build_cohort_rows(result),
        "route_conditional_reference_counters": {
            "unique_physical_route_count": evaluation_facts["unique_physical_route_count"],
            "reference_replay_run_count": evaluation_facts["reference_replay_run_count"],
            "reference_reuse_count": evaluation_facts["reference_reuse_count"],
        },
        "od_reference_counters": {
            "unique_od_reference_count": evaluation_facts["unique_od_reference_count"],
            "od_reference_replay_run_count": evaluation_facts["od_reference_replay_run_count"],
            "od_reference_reuse_count": evaluation_facts["od_reference_reuse_count"],
        },
        "counters": _counter_payload(result.counters),
    }


def _write_json(path: Path, payload: dict) -> None:
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite {path}.")
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    path.write_text(text + "\n", encoding="utf-8")


def _sha256_file(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            block = handle.read(1024 * 1024)
            if block == b"":
                break
            hasher.update(block)
    return hasher.hexdigest()


def _manifest_timing_payload(timing: dict) -> dict:
    """Durations fixed before manifest.json write starts.

    manifest_write_seconds, run_summary_write_seconds, and script_total_seconds
    are excluded because they are not known yet.
    """
    return {
        "vehicle_plan_generation_seconds": timing["vehicle_plan_generation_seconds"],
        "true_vot_and_cohort_build_seconds": timing["true_vot_and_cohort_build_seconds"],
        "world_build_seconds": timing["world_build_seconds"],
        "vehicle_add_seconds": timing["vehicle_add_seconds"],
        "finalize_seconds": timing["finalize_seconds"],
        "exec_simulation_seconds": timing["exec_simulation_seconds"],
        "completion_validation_seconds": timing["completion_validation_seconds"],
        "network_wide_waiting_time_evaluation_seconds": (
            timing["network_wide_waiting_time_evaluation_seconds"]
        ),
        "output_build_seconds": timing["output_build_seconds"],
        "output_write_seconds": timing["output_write_seconds"],
        "elapsed_before_manifest_write_seconds": (
            timing["elapsed_before_manifest_write_seconds"]
        ),
    }


def _create_output_directory() -> None:
    if TRIAL_OUTPUT_DIR.exists():
        raise RuntimeError(f"Output directory appeared before creation: {TRIAL_OUTPUT_DIR}.")
    TRIAL_OUTPUT_DIR.mkdir(parents=True)


def build_immediate_u_turn_topology():
    """Build the shared topology table from this runner's ALL_LINK_SPECS."""
    endpoint_rows = []
    for link_name, start_node, end_node, _length, _signal_group in ALL_LINK_SPECS:
        endpoint_rows.append((link_name, start_node, end_node))
    return immediate_u_turn_audit.build_network_topology_table(
        endpoint_rows,
        INTERNAL_GRID_NODES,
    )


def _json_ready_audit_value(value):
    """Convert audit dataclasses and containers for JSON without stringifying booleans/numbers."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, frozenset):
        items = []
        for item in value:
            items.append(_json_ready_audit_value(item))
        items.sort()
        return items
    if isinstance(value, tuple):
        items = []
        for item in value:
            items.append(_json_ready_audit_value(item))
        return items
    if isinstance(value, list):
        items = []
        for item in value:
            items.append(_json_ready_audit_value(item))
        return items
    if isinstance(value, dict):
        ready = {}
        for key, item in value.items():
            ready[str(key)] = _json_ready_audit_value(item)
        return ready
    if is_dataclass(value) and not isinstance(value, type):
        return _json_ready_audit_value(asdict(value))
    raise TypeError(f"Cannot JSON-encode audit value of type {type(value).__name__}.")


def require_zero_internal_immediate_u_turns(audit_result, *, label: str) -> None:
    """Stop when a prohibit-scenario audit still reports internal U-turns."""
    vehicle_count = audit_result.internal_immediate_u_turn_vehicle_count
    event_count = audit_result.internal_immediate_u_turn_event_count
    reverse_pair_count = (
        audit_result.route_audit_identity_internal_reverse_adjacent_pair_count
    )
    if (
        vehicle_count != 0
        or event_count != 0
        or reverse_pair_count != 0
        or audit_result.zero_check_passed is not True
    ):
        raise RuntimeError(
            f"{label} immediate U-turn audit failed zero requirement. "
            f"vehicles={vehicle_count} events={event_count} "
            f"reverse_adjacent_pairs={reverse_pair_count} "
            f"zero_check_passed={audit_result.zero_check_passed!r}."
        )


def run_immediate_u_turn_world_audit(world, *, ordered_names, topology):
    """Audit finished World link objects before the formal output directory exists."""
    world_result = immediate_u_turn_audit.audit_immediate_u_turn_from_real_world(
        world,
        scenario_name=SCENARIO_NAME,
        internal_node_names=INTERNAL_GRID_NODES,
        prohibit_scenario=True,
        topology=topology,
        vehicle_names=ordered_names,
    )
    require_zero_internal_immediate_u_turns(world_result, label="World")
    return world_result


def run_immediate_u_turn_csv_compare_and_combined(world_result, *, topology):
    """
    Audit the written vehicles CSV, compare with World, and build combined result.

    Called only after network_wide_waiting_time_vehicles.csv is written.
    Does not write manifest.json or run_summary.txt.
    """
    csv_path = TRIAL_OUTPUT_DIR / VEHICLES_CSV_NAME
    csv_result = immediate_u_turn_audit.audit_immediate_u_turn_from_waiting_time_vehicles_csv(
        csv_path,
        scenario_name=SCENARIO_NAME,
        topology=topology,
        prohibit_scenario=True,
    )
    require_zero_internal_immediate_u_turns(csv_result, label="CSV")
    if frozenset(csv_result.evaluated_vehicle_names) != frozenset(
        world_result.evaluated_vehicle_names
    ):
        raise RuntimeError(
            "CSV evaluated vehicle name set does not match the World audit set."
        )
    if csv_result.evaluated_vehicle_count != world_result.evaluated_vehicle_count:
        raise RuntimeError(
            "CSV evaluated vehicle count does not match the World audit count."
        )
    comparison = immediate_u_turn_audit.compare_immediate_u_turn_world_and_csv_results(
        world_result,
        csv_result,
    )
    if comparison.world_csv_counts_agree is not True:
        raise RuntimeError(
            "World and CSV immediate U-turn audits disagree. "
            f"world_csv_counts_agree={comparison.world_csv_counts_agree!r}."
        )
    if comparison.zero_check_passed is not True:
        raise RuntimeError(
            "Immediate U-turn zero check failed after World/CSV comparison. "
            f"zero_check_passed={comparison.zero_check_passed!r}."
        )
    combined = immediate_u_turn_audit.build_combined_immediate_u_turn_audit_result(
        comparison
    )
    require_zero_internal_immediate_u_turns(combined, label="Combined")
    return csv_result, comparison, combined


def build_immediate_u_turn_audit_payload(
    world_result,
    csv_result,
    comparison,
    combined,
) -> dict:
    """Serialize World, CSV, comparison, and combined audit results for JSON."""
    comparison_payload = {
        "scenario_name": comparison.scenario_name,
        "vehicle_counts_agree": comparison.vehicle_counts_agree,
        "event_counts_agree": comparison.event_counts_agree,
        "world_csv_counts_agree": comparison.world_csv_counts_agree,
        "zero_check_passed": comparison.zero_check_passed,
        "world_result": _json_ready_audit_value(comparison.world_result),
        "csv_result": _json_ready_audit_value(comparison.csv_result),
    }
    return {
        "scenario_name": SCENARIO_NAME,
        "validation_scope": VALIDATION_SCOPE,
        "immediate_u_turn_audit_json_name": IMMEDIATE_U_TURN_AUDIT_JSON_NAME,
        "world_result": _json_ready_audit_value(world_result),
        "csv_result": _json_ready_audit_value(csv_result),
        "comparison": comparison_payload,
        "combined_result": _json_ready_audit_value(combined),
    }


def _vehicle_field_names() -> list[str]:
    return [
        "scenario_name",
        "method_name",
        "vehicle_name",
        "origin_name",
        "destination_name",
        "evaluation_cohort",
        "method_specific_participation_status",
        "true_vot_per_second",
        "actual_departure_timestep",
        "actual_arrival_timestep",
        "actual_trip_timesteps",
        "actual_travel_time_s",
        "od_reference_signature_digest",
        "od_reference_route_audit_identity",
        "od_reference_departure_timestep",
        "od_reference_arrival_timestep",
        "od_minimum_free_flow_trip_timesteps",
        "od_minimum_free_flow_trip_time_s",
        "route_audit_identity",
        "reference_departure_timestep",
        "reference_arrival_timestep",
        "route_conditional_minimum_trip_timesteps",
        "route_conditional_minimum_trip_time_s",
        "od_based_waiting_time_timesteps",
        "od_based_waiting_time_s",
        "weighted_od_based_waiting_time",
        "route_conditional_waiting_time_timesteps",
        "route_conditional_waiting_time_s",
        "weighted_route_conditional_waiting_time",
        "detour_time_timesteps",
        "detour_time_s",
        "weighted_detour_time",
        "cumulative_waiting_time_timesteps",
        "cumulative_waiting_time_s",
        "weighted_cumulative_waiting_time",
        "physical_route_deltat",
        "physical_route_link_lengths",
        "physical_route_link_free_flow_speeds",
    ]


def _cohort_field_names() -> list[str]:
    return [
        "scenario_name",
        "method_name",
        "evaluation_cohort",
        "vehicle_count",
        "total_od_based_waiting_time_s",
        "average_waiting_time_s",
        "total_weighted_od_based_waiting_time",
        "average_weighted_waiting_time",
        "total_route_conditional_waiting_time_s",
        "route_conditional_average_waiting_time_s",
        "total_weighted_route_conditional_waiting_time",
        "route_conditional_average_weighted_waiting_time",
        "total_detour_time_s",
        "average_detour_time_s",
        "total_weighted_detour_time",
        "average_weighted_detour_time",
        "total_cumulative_waiting_time_s",
        "average_cumulative_waiting_time_s",
        "total_weighted_cumulative_waiting_time",
        "average_weighted_cumulative_waiting_time",
    ]


# ---------------------------------------------------------------------------
# 7. Static validation. No simulation and no production evaluation.
# ---------------------------------------------------------------------------

def _function_node(tree: ast.Module, name: str):
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


def _collect_call_names_in_order(node, found: list[str]) -> None:
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Name):
            found.append(func.id)
        elif isinstance(func, ast.Attribute):
            found.append(func.attr)
    for child in ast.iter_child_nodes(node):
        _collect_call_names_in_order(child, found)


def _assert_explicit_production_import(tree: ast.Module) -> None:
    found = False
    for node in tree.body:
        if isinstance(node, ast.Import):
            for alias in node.names:
                module_name = alias.name
                for part in FORBIDDEN_IMPORT_MODULE_PARTS:
                    if part in module_name:
                        raise RuntimeError(f"This script must not import {module_name}.")
        if not isinstance(node, ast.ImportFrom):
            continue
        module = node.module or ""
        for part in FORBIDDEN_IMPORT_MODULE_PARTS:
            if part in module:
                raise RuntimeError(f"This script must not import {module}.")
        if module == "uxsim":
            for alias in node.names:
                if alias.name == PRODUCTION_ENTRY_POINT:
                    raise RuntimeError(
                        "evaluate_network_wide_waiting_time must not be imported from uxsim."
                    )
        if module == PRODUCTION_MODULE_NAME:
            for alias in node.names:
                if alias.name == PRODUCTION_ENTRY_POINT:
                    found = True
        if "run_fcfs_6x6_grid" in module or "run_tvt_mp_6x6_grid" in module:
            raise RuntimeError(f"This script must not import {module}.")
    if found is not True:
        raise RuntimeError(
            "The script must import evaluate_network_wide_waiting_time from "
            "uxsim.network_wide_waiting_time_evaluation."
        )


def _assert_run_path_order(tree: ast.Module) -> None:
    run_function = _function_node(tree, "_run_fcfs_clearance_1_common_seed_rng")
    if run_function is None:
        raise RuntimeError("_run_fcfs_clearance_1_common_seed_rng is missing.")
    calls = []
    _collect_call_names_in_order(run_function, calls)
    exec_count = 0
    evaluate_count = 0
    mkdir_count = 0
    for name in calls:
        if name == "exec_simulation":
            exec_count = exec_count + 1
        if name == PRODUCTION_ENTRY_POINT:
            evaluate_count = evaluate_count + 1
        if name == "mkdir":
            mkdir_count = mkdir_count + 1
    directory_function = _function_node(tree, "_create_output_directory")
    if directory_function is None:
        raise RuntimeError("_create_output_directory is missing.")
    directory_calls = []
    _collect_call_names_in_order(directory_function, directory_calls)
    if directory_calls.count("mkdir") != 1:
        raise RuntimeError("The formal output directory must be created in one mkdir call.")
    if exec_count != 1:
        raise RuntimeError(f"exec_simulation call count is {exec_count}, expected 1.")
    if evaluate_count != 1:
        raise RuntimeError(
            f"evaluate_network_wide_waiting_time call count is {evaluate_count}, expected 1."
        )
    if mkdir_count != 0:
        raise RuntimeError("The run function must create the output directory through one helper.")
    if calls.index("exec_simulation") > calls.index(PRODUCTION_ENTRY_POINT):
        raise RuntimeError("exec_simulation must run before the production evaluation.")
    if calls.index(PRODUCTION_ENTRY_POINT) > calls.index("_create_output_directory"):
        raise RuntimeError("The formal output directory must be created after evaluation.")
    if calls.index("verify_evaluation_result") > calls.index("_create_output_directory"):
        raise RuntimeError("Result checks must finish before the output directory is created.")
    required_audit_calls = (
        "build_immediate_u_turn_topology",
        "run_immediate_u_turn_world_audit",
        "run_immediate_u_turn_csv_compare_and_combined",
        "build_immediate_u_turn_audit_payload",
    )
    for audit_call_name in required_audit_calls:
        if audit_call_name not in calls:
            raise RuntimeError(f"Run path must call {audit_call_name}.")
    if calls.index("verify_evaluation_result") > calls.index(
        "run_immediate_u_turn_world_audit"
    ):
        raise RuntimeError(
            "World immediate U-turn audit must run after evaluation verification."
        )
    if calls.index("run_immediate_u_turn_world_audit") > calls.index(
        "_create_output_directory"
    ):
        raise RuntimeError(
            "World immediate U-turn audit must finish before the output directory is created."
        )
    if calls.index("_create_output_directory") > calls.index(
        "run_immediate_u_turn_csv_compare_and_combined"
    ):
        raise RuntimeError(
            "CSV immediate U-turn audit must run after the output directory is created."
        )
    if calls.index("run_immediate_u_turn_csv_compare_and_combined") > calls.index(
        "build_immediate_u_turn_audit_payload"
    ):
        raise RuntimeError(
            "Immediate U-turn audit payload must be built after World/CSV comparison."
        )
    write_json_indices = [
        index for index, name in enumerate(calls) if name == "_write_json"
    ]
    if len(write_json_indices) < 3:
        raise RuntimeError(
            "Run path must write summary/plan audit JSON, immediate U-turn audit JSON, "
            "and then manifest.json."
        )
    csv_audit_index = calls.index("run_immediate_u_turn_csv_compare_and_combined")
    audit_json_write_index = write_json_indices[-2]
    manifest_json_index = write_json_indices[-1]
    if csv_audit_index > audit_json_write_index:
        raise RuntimeError(
            "Immediate U-turn audit JSON must be written after CSV audit and comparison."
        )
    if audit_json_write_index > manifest_json_index:
        raise RuntimeError(
            "Immediate U-turn audit JSON must be written before manifest.json."
        )
    evaluate_node = None
    for node in ast.walk(run_function):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id == PRODUCTION_ENTRY_POINT:
            evaluate_node = node
    if evaluate_node is None:
        raise RuntimeError("The production call was not found in the run function.")
    keyword_names = []
    for keyword in evaluate_node.keywords:
        keyword_names.append(keyword.arg)
    if "method_specific_participation_status_by_vehicle_name" in keyword_names:
        raise RuntimeError(
            "FCFS evaluation must not pass method_specific_participation_status."
        )
    if "method_name" not in keyword_names:
        raise RuntimeError("The production call must pass method_name.")


def _assert_no_other_method_control(tree: ast.Module) -> None:
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
            continue
        if node.func.attr != "set_order_control_for_nodes":
            continue
        for keyword in node.keywords:
            if keyword.arg != "order_control_type":
                continue
            if not isinstance(keyword.value, ast.Constant) or keyword.value.value != "fcfs":
                raise RuntimeError("The only order_control_type in this script must be fcfs.")


def _assert_world_route_settings_unchanged(tree: ast.Module) -> None:
    builder = _function_node(tree, "build_world_and_network")
    if builder is None:
        raise RuntimeError("build_world_and_network is missing.")
    forbidden_keywords = {
        "hard_deterministic_mode",
        "duo_update_weight",
        "duo_noise",
        "route_choice_update_gradual",
        "instantaneous_TT_timestep_interval",
    }
    saw_duo_update_time = False
    prohibit_true_count = 0
    for node in ast.walk(builder):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id == "World":
            for keyword in node.keywords:
                if keyword.arg == "duo_update_time":
                    if (
                        not isinstance(keyword.value, ast.Name)
                        or keyword.value.id != "DUO_UPDATE_TIME_SECONDS"
                    ):
                        raise RuntimeError(
                            "World duo_update_time must reference DUO_UPDATE_TIME_SECONDS."
                        )
                    saw_duo_update_time = True
                    continue
                if keyword.arg in forbidden_keywords:
                    raise RuntimeError(
                        "build_world_and_network must not set "
                        f"{keyword.arg}. Only duo_update_time may differ "
                        "from the UXsim default."
                    )
        if isinstance(func, ast.Attribute) and func.attr == "addNode":
            for keyword in node.keywords:
                if keyword.arg != "prohibit_immediate_u_turn":
                    continue
                if (
                    isinstance(keyword.value, ast.Constant)
                    and keyword.value.value is True
                ):
                    prohibit_true_count = prohibit_true_count + 1
    if saw_duo_update_time is not True:
        raise RuntimeError("World must set duo_update_time=DUO_UPDATE_TIME_SECONDS.")
    if prohibit_true_count != 1:
        raise RuntimeError(
            "build_world_and_network must set prohibit_immediate_u_turn=True "
            "in exactly one addNode call site (the internal grid loop)."
        )
    verify_network = _function_node(tree, "verify_network_runtime")
    if verify_network is None:
        raise RuntimeError("verify_network_runtime is missing.")
    verify_source = ast.get_source_segment(
        SCRIPT_PATH.read_text(encoding="utf-8"),
        verify_network,
    )
    if verify_source is None:
        raise RuntimeError("Could not read verify_network_runtime source.")
    if "prohibit_immediate_u_turn is not True" not in verify_source:
        raise RuntimeError(
            "verify_network_runtime must require internal nodes "
            "prohibit_immediate_u_turn is True."
        )
    if "prohibit_immediate_u_turn is not False" not in verify_source:
        raise RuntimeError(
            "verify_network_runtime must require external OD nodes "
            "prohibit_immediate_u_turn is False."
        )
    if "world.DUO_UPDATE_TIME != EXPECTED_DUO_UPDATE_TIME" not in verify_source:
        raise RuntimeError(
            "verify_network_runtime must require World.DUO_UPDATE_TIME "
            "equals EXPECTED_DUO_UPDATE_TIME."
        )
    if "DUO_UPDATE_TIME" not in verify_source:
        raise RuntimeError("verify_network_runtime must check World.DUO_UPDATE_TIME.")


def _assert_metric_fields_are_separate(tree: ast.Module) -> None:
    verify_function = _function_node(tree, "verify_evaluation_result")
    if verify_function is None:
        raise RuntimeError("verify_evaluation_result is missing.")
    source = ast.get_source_segment(SCRIPT_PATH.read_text(encoding="utf-8"), verify_function)
    if source is None:
        raise RuntimeError("Could not read verify_evaluation_result source.")
    required_lines = (
        "awt_s = summary.average_waiting_time_s",
        "awwt = summary.average_weighted_waiting_time",
        "route_conditional_awt_s = summary.route_conditional_average_waiting_time_s",
        "route_conditional_awwt = summary.route_conditional_average_weighted_waiting_time",
        "average_detour_time_s = summary.average_detour_time_s",
        "average_weighted_detour_time = summary.average_weighted_detour_time",
        "od_based_waiting_time_timesteps",
        "route_conditional_waiting_time_timesteps",
        "detour_time_timesteps",
    )
    for line in required_lines:
        if line not in source:
            raise RuntimeError(f"verify_evaluation_result is missing {line!r}.")
    if "awt_s = summary.average_cumulative_waiting_time_s" in source:
        raise RuntimeError("AWT must not be read from average_cumulative_waiting_time_s.")
    if "awwt = summary.average_weighted_cumulative_waiting_time" in source:
        raise RuntimeError(
            "AWWT must not be read from average_weighted_cumulative_waiting_time."
        )


def _assert_timing_recording_contract(tree: ast.Module) -> None:
    payload_function = _function_node(tree, "_manifest_timing_payload")
    if payload_function is None:
        raise RuntimeError("_manifest_timing_payload is missing.")
    payload_source = ast.get_source_segment(
        SCRIPT_PATH.read_text(encoding="utf-8"),
        payload_function,
    )
    if payload_source is None:
        raise RuntimeError("Could not read _manifest_timing_payload source.")
    for forbidden_key in (
        "manifest_write_seconds",
        "run_summary_write_seconds",
        "script_total_seconds",
    ):
        if f'"{forbidden_key}"' in payload_source:
            raise RuntimeError(
                f"_manifest_timing_payload must not include {forbidden_key!r}."
            )

    run_function = _function_node(tree, "_run_fcfs_clearance_1_common_seed_rng")
    if run_function is None:
        raise RuntimeError("_run_fcfs_clearance_1_common_seed_rng is missing.")
    calls = []
    _collect_call_names_in_order(run_function, calls)
    if "_manifest_timing_payload" not in calls:
        raise RuntimeError("Run path must build a manifest timing payload.")
    payload_index = calls.index("_manifest_timing_payload")
    write_json_indices = [index for index, name in enumerate(calls) if name == "_write_json"]
    if len(write_json_indices) < 3:
        raise RuntimeError(
            "Run path must write summary/plan audit JSON, immediate U-turn audit JSON, "
            "and then manifest.json."
        )
    first_data_json_index = write_json_indices[0]
    audit_json_index = write_json_indices[-2]
    manifest_json_index = write_json_indices[-1]
    if "run_immediate_u_turn_csv_compare_and_combined" not in calls:
        raise RuntimeError("Run path must finish CSV U-turn audit before manifest write.")
    csv_audit_index = calls.index("run_immediate_u_turn_csv_compare_and_combined")
    if csv_audit_index > audit_json_index:
        raise RuntimeError(
            "Immediate U-turn audit JSON must be written after CSV audit completes."
        )
    if audit_json_index > payload_index:
        raise RuntimeError(
            "Manifest timing payload must be built after immediate U-turn audit JSON."
        )
    if payload_index <= first_data_json_index:
        raise RuntimeError(
            "Manifest timing payload must be built after formal data files are written."
        )
    if payload_index >= manifest_json_index:
        raise RuntimeError(
            "Manifest timing payload must be built before manifest.json is written."
        )
    sha256_indices = [index for index, name in enumerate(calls) if name == "_sha256_file"]
    if len(sha256_indices) < 2:
        raise RuntimeError(
            "Run path must hash formal data files and then hash manifest.json once."
        )
    if sha256_indices[-1] <= manifest_json_index:
        raise RuntimeError("Manifest hash must be computed after manifest.json is written.")
    run_source = ast.get_source_segment(
        SCRIPT_PATH.read_text(encoding="utf-8"),
        run_function,
    )
    if run_source is None:
        raise RuntimeError("Could not read run function source.")
    manifest_pos = run_source.find("_write_json(TRIAL_OUTPUT_DIR / MANIFEST_JSON_NAME")
    summary_pos = run_source.find("summary_path.write_text")
    if manifest_pos < 0 or summary_pos < 0 or manifest_pos > summary_pos:
        raise RuntimeError(
            "manifest.json must be written before run_summary.txt is written."
        )
    if "timing_seconds\", _timing_dict(timing)" in run_source:
        raise RuntimeError("manifest.json must not copy the full internal timing dict.")


def _literal_command_strings(node: ast.expr) -> list[str] | None:
    """Return command string parts when the AST node is a literal argv or shell string."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, (ast.List, ast.Tuple)):
        parts: list[str] = []
        for elt in node.elts:
            if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                parts.append(elt.value)
            else:
                return None
        return parts
    return None


def _literal_argv_invokes_forbidden_git(parts: list[str]) -> bool:
    if not parts:
        return False
    tokens = parts[0].split() if len(parts) == 1 else list(parts)
    for index, token in enumerate(tokens):
        if token != "git" and not token.endswith("/git"):
            continue
        if index + 1 >= len(tokens):
            continue
        if tokens[index + 1] in {"add", "commit", "push"}:
            return True
    return False


def _assert_no_git_command_execution(tree: ast.Module) -> None:
    """Reject subprocess/os.system calls whose literal argv runs git add, commit, or push."""
    subprocess_exec_methods = frozenset({"run", "call", "check_call", "check_output"})
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if not isinstance(func, ast.Attribute) or not isinstance(func.value, ast.Name):
            continue
        module_name = func.value.id
        method_name = func.attr
        if module_name == "os" and method_name == "system":
            if not node.args:
                continue
            literal = _literal_command_strings(node.args[0])
            if literal is not None and _literal_argv_invokes_forbidden_git(literal):
                raise RuntimeError(
                    "This validation script must not execute Git commands via os.system."
                )
            continue
        if module_name != "subprocess" or method_name not in subprocess_exec_methods:
            continue
        if not node.args:
            continue
        literal = _literal_command_strings(node.args[0])
        if literal is not None and _literal_argv_invokes_forbidden_git(literal):
            raise RuntimeError(
                "This validation script must not execute Git commands via subprocess."
            )


def validate_static_contract() -> None:
    if NUM_VEHICLES != 3000:
        raise RuntimeError("NUM_VEHICLES must be 3000.")
    if DEPARTURE_START != 0 or DEPARTURE_END != 999:
        raise RuntimeError("Departure window must be T=0..999.")
    if RANDOM_SEED != 0:
        raise RuntimeError("traffic seed must be 0.")
    if DEMAND_GEN_SEED != 42:
        raise RuntimeError("demand seed must be 42.")
    if VOT_SEED != 1:
        raise RuntimeError("VOT seed must be 1.")
    if NONPARTICIPATION_SEED != 3:
        raise RuntimeError("cohort seed must be 3.")
    if FCFS_CLEARANCE_TIMESTEPS != 1:
        raise RuntimeError("FCFS clearance must be 1 timestep.")
    if "clearance_1_common_seed_rng" not in SCENARIO_NAME:
        raise RuntimeError("Scenario name must identify the common-seed clearance=1 rerun.")
    if SCENARIO_NAME != (
        SOURCE_FORMAL_FCFS_SCENARIO_NAME
        + "_prohibit_immediate_u_turn_duo_update_50s_formal_audit"
    ):
        raise RuntimeError(
            "Scenario name must be the formal FCFS name plus "
            "_prohibit_immediate_u_turn_duo_update_50s_formal_audit."
        )
    if SCENARIO_NAME == EXISTING_PROHIBIT_FCFS_SCENARIO_NAME:
        raise RuntimeError(
            "Scenario name must differ from the existing 3,000-vehicle prohibit runner."
        )
    if SCENARIO_NAME == PAIRED_600S_FORMAL_AUDIT_SCENARIO_NAME:
        raise RuntimeError(
            "Scenario name must differ from the paired 3,000-vehicle "
            "600-second formal-audit runner."
        )
    if not SCENARIO_NAME.endswith("_duo_update_50s_formal_audit"):
        raise RuntimeError("Scenario name must end with _duo_update_50s_formal_audit.")
    if TRIAL_OUTPUT_DIR.name != SCENARIO_NAME:
        raise RuntimeError("Output directory name must equal SCENARIO_NAME.")
    existing_prohibit_output_dir = (
        REPO_ROOT / "research_outputs" / "trial" / EXISTING_PROHIBIT_FCFS_SCENARIO_NAME
    )
    if TRIAL_OUTPUT_DIR.resolve() == existing_prohibit_output_dir.resolve():
        raise RuntimeError(
            "Output directory must differ from the existing 3,000-vehicle prohibit output."
        )
    paired_600s_output_dir = (
        REPO_ROOT / "research_outputs" / "trial" / PAIRED_600S_FORMAL_AUDIT_SCENARIO_NAME
    )
    if TRIAL_OUTPUT_DIR.resolve() == paired_600s_output_dir.resolve():
        raise RuntimeError(
            "Output directory must differ from the paired 3,000-vehicle "
            "600-second formal-audit output."
        )
    if IMMEDIATE_U_TURN_AUDIT_JSON_NAME != "immediate_u_turn_audit.json":
        raise RuntimeError("Immediate U-turn audit JSON name is fixed.")
    if IMMEDIATE_U_TURN_AUDIT_JSON_NAME not in DATA_FILE_NAMES:
        raise RuntimeError("Immediate U-turn audit JSON must be in DATA_FILE_NAMES.")
    if DUO_UPDATE_TIME_SECONDS != 50:
        raise RuntimeError("DUO_UPDATE_TIME_SECONDS must be 50.")
    if EXPECTED_DUO_UPDATE_TIME != 50:
        raise RuntimeError("EXPECTED_DUO_UPDATE_TIME must be 50.")
    if CHANGED_MAJOR_EXPERIMENTAL_CONDITIONS != ["duo_update_time_seconds"]:
        raise RuntimeError(
            "Changed major conditions must be duo_update_time_seconds only."
        )
    if PARTICIPATING_VEHICLE_COUNT != 2400:
        raise RuntimeError("Participating count must be 2400.")
    if NONPARTICIPATING_VEHICLE_COUNT != 600:
        raise RuntimeError("Nonparticipating count must be 600.")
    if PARTICIPATING_VEHICLE_COUNT + NONPARTICIPATING_VEHICLE_COUNT != NUM_VEHICLES:
        raise RuntimeError("Cohort counts must equal NUM_VEHICLES.")
    if "awt_awwt_od_reference" in SCENARIO_NAME:
        raise RuntimeError("Scenario name must not reuse the old reference-validation name.")
    if SCENARIO_NAME == OLD_REFERENCE_VALIDATION_SCENARIO_NAME:
        raise RuntimeError("Scenario name must differ from the old reference-validation name.")
    if SCENARIO_NAME == OLD_ROUTE_CONDITIONAL_SCENARIO_NAME:
        raise RuntimeError("Scenario name must differ from the old Route-Conditional name.")
    if COMMON_SEED_RNG_RERUN is not True:
        raise RuntimeError("This script must be marked as a common-seed RNG rerun.")
    if REFERENCE_EQUALITY_COMPARISON_PERFORMED is not False:
        raise RuntimeError("This script must not perform saved-result equality comparison.")
    if LATER_FCFS_TVT_MP_VOT_TRAVEL_TIME_COMPARISON_INPUT is not True:
        raise RuntimeError("This run must be marked as later FCFS versus TVT-MP input.")
    if COMMON_SEED_RNG_PRODUCTION_ACTIVE is not True:
        raise RuntimeError("Common-seed RNG production must be recorded as active.")
    if TRIAL_OUTPUT_DIR.exists():
        raise RuntimeError(f"Output directory already exists: {TRIAL_OUTPUT_DIR}.")
    if METHOD_NAME != "fcfs":
        raise RuntimeError("method_name must be fcfs.")
    if EXPECTED_VEHICLE_PLAN_SHA256 != (
        "0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9"
    ):
        raise RuntimeError("Vehicle plan hash constant changed.")
    if EXPECTED_PARTICIPATION_ASSIGNMENT_SHA256 != (
        "240948f02de649c69963f54ae6be0cfc387295517a0c01ea5c0a616cf1fe727c"
    ):
        raise RuntimeError("Participation assignment hash constant changed.")
    if EXPECTED_NONPARTICIPATING_NAME_SHA256 != (
        "d03652284a7e07af117c0c60b77b627a52d2185c4cd316a7506710f0680d2529"
    ):
        raise RuntimeError("Nonparticipating name hash constant changed.")
    if EXPECTED_PARTICIPATING_NAME_SHA256 != (
        "79866a40a53f065634d7766b6c944a3083e19cad5558f0b1c4a1306bbabb9481"
    ):
        raise RuntimeError("Participating name hash constant changed.")
    if TMAX != 5000 or EXPECTED_WORLD_T_AFTER_SIM != 5000:
        raise RuntimeError("TMAX and World.T after simulation must be 5000.")
    if INTERNAL_LINK_LENGTH != 200 or OD_CONNECTOR_LENGTH != 200:
        raise RuntimeError("Every link length must be 200 m.")
    if FREE_FLOW_SPEED_KMH != 60:
        raise RuntimeError("Free-flow speed must be 60 km/h.")
    if SCENARIO_NAME == OLD_ROUTE_CONDITIONAL_SCENARIO_NAME:
        raise RuntimeError("Output scenario name collides with the old Route-Conditional run.")
    if AUDIT_ABS_TOL != 1e-9:
        raise RuntimeError("Audit absolute tolerance must be 1e-9.")
    source_text = SCRIPT_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source_text)
    _assert_no_git_command_execution(tree)
    _assert_explicit_production_import(tree)
    _assert_run_path_order(tree)
    _assert_no_other_method_control(tree)
    _assert_world_route_settings_unchanged(tree)
    _assert_metric_fields_are_separate(tree)
    _assert_timing_recording_contract(tree)
    validator = _function_node(tree, "validate_static_contract")
    if validator is None:
        raise RuntimeError("validate_static_contract is missing.")
    validator_calls = []
    _collect_call_names_in_order(validator, validator_calls)
    if "exec_simulation" in validator_calls or PRODUCTION_ENTRY_POINT in validator_calls:
        raise RuntimeError("Static validation must not simulate or evaluate.")
    if "_run_fcfs_clearance_1_common_seed_rng" in validator_calls:
        raise RuntimeError("Static validation must not start the trial.")


# ---------------------------------------------------------------------------
# 8. Run
# ---------------------------------------------------------------------------

def _run_fcfs_clearance_1_common_seed_rng() -> int:
    script_start = time.perf_counter()
    timing = {
        "vehicle_plan_generation_seconds": 0.0,
        "true_vot_and_cohort_build_seconds": 0.0,
        "world_build_seconds": 0.0,
        "vehicle_add_seconds": 0.0,
        "finalize_seconds": 0.0,
        "exec_simulation_seconds": 0.0,
        "completion_validation_seconds": 0.0,
        "network_wide_waiting_time_evaluation_seconds": 0.0,
        "output_build_seconds": 0.0,
        "output_write_seconds": 0.0,
        "elapsed_before_manifest_write_seconds": 0.0,
        "elapsed_before_run_summary_write_seconds": 0.0,
        "manifest_write_seconds": 0.0,
        "run_summary_write_seconds": 0.0,
        "script_total_seconds": 0.0,
    }
    exec_simulation_call_count = 0
    evaluation_call_count = 0

    _refuse_existing_output_directory()

    started = time.perf_counter()
    plans = generate_vehicle_plans()
    plan_audit = verify_vehicle_plans(plans)
    timing["vehicle_plan_generation_seconds"] = time.perf_counter() - started

    started = time.perf_counter()
    ordered_names = _ordered_vehicle_names(plans)
    vot_values = generate_true_vot_per_second(len(plans))
    nonparticipating_names = select_nonparticipating_names(ordered_names)
    participating_names = _participating_names(ordered_names, nonparticipating_names)
    cohort_hashes = verify_cohort_hashes(plans, nonparticipating_names, participating_names)
    vot_by_name, cohort_by_name = build_vot_and_cohort_ledgers(
        plans,
        vot_values,
        nonparticipating_names,
    )
    comparison_metadata = build_comparison_metadata(plan_audit, cohort_hashes)
    timing["true_vot_and_cohort_build_seconds"] = time.perf_counter() - started

    started = time.perf_counter()
    world = build_world_and_network()
    if not hasattr(world, "_common_seed_rng_internal_entropy"):
        raise RuntimeError("Common-seed internal entropy is missing.")
    if not hasattr(world, "normal_merge_rng"):
        raise RuntimeError("normal_merge_rng is missing.")
    verify_network_runtime(world)
    timing["world_build_seconds"] = time.perf_counter() - started

    started = time.perf_counter()
    add_vehicles_to_world(world, plans)
    timing["vehicle_add_seconds"] = time.perf_counter() - started

    started = time.perf_counter()
    world.finalize_scenario()
    timing["finalize_seconds"] = time.perf_counter() - started
    if world.TSIZE != TMAX:
        raise RuntimeError(f"World.TSIZE is {world.TSIZE!r}, expected {TMAX}.")

    started = time.perf_counter()
    world.exec_simulation()
    exec_simulation_call_count = exec_simulation_call_count + 1
    timing["exec_simulation_seconds"] = time.perf_counter() - started
    if exec_simulation_call_count != 1:
        raise RuntimeError(
            f"exec_simulation ran {exec_simulation_call_count} times, expected 1."
        )

    started = time.perf_counter()
    completion = verify_fcfs_full_completion(world, plans)
    timing["completion_validation_seconds"] = time.perf_counter() - started

    started = time.perf_counter()
    result = evaluate_network_wide_waiting_time(
        real_world=world,
        method_name=METHOD_NAME,
        evaluated_vehicle_names=ordered_names,
        true_vot_per_second_by_vehicle_name=vot_by_name,
        evaluation_cohort_by_vehicle_name=cohort_by_name,
        vehicle_plan_digest=plan_audit["vehicle_plan_sha256"],
        comparison_metadata=comparison_metadata,
    )
    evaluation_call_count = evaluation_call_count + 1
    timing["network_wide_waiting_time_evaluation_seconds"] = time.perf_counter() - started
    if evaluation_call_count != 1:
        raise RuntimeError(
            f"network-wide evaluation ran {evaluation_call_count} times, expected 1."
        )

    evaluation_facts = verify_evaluation_result(
        result,
        plans,
        vot_by_name,
        cohort_by_name,
        world,
    )

    topology = build_immediate_u_turn_topology()
    world_u_turn_audit = run_immediate_u_turn_world_audit(
        world,
        ordered_names=ordered_names,
        topology=topology,
    )

    started = time.perf_counter()
    vehicle_rows = build_vehicle_rows(result)
    cohort_rows = build_cohort_rows(result)
    vot_rows = build_vot_cohort_rows(plans, vot_by_name, cohort_by_name)
    summary_payload = build_summary_payload(result, evaluation_facts)
    plan_payload = {
        "scenario_name": SCENARIO_NAME,
        "validation_scope": VALIDATION_SCOPE,
        "future_compatibility_note": FUTURE_COMPATIBILITY_NOTE,
        "vehicle_plan_sha256": plan_audit["vehicle_plan_sha256"],
        "participation_assignment_sha256": cohort_hashes["participation_assignment_sha256"],
        "nonparticipating_name_sha256": cohort_hashes["nonparticipating_name_sha256"],
        "participating_name_sha256": cohort_hashes["participating_name_sha256"],
        "participating_vehicle_count": PARTICIPATING_VEHICLE_COUNT,
        "nonparticipating_vehicle_count": NONPARTICIPATING_VEHICLE_COUNT,
        "traffic_seed": RANDOM_SEED,
        "demand_gen_seed": DEMAND_GEN_SEED,
        "vot_seed": VOT_SEED,
        "cohort_assignment_seed": NONPARTICIPATION_SEED,
        "first_departure": plan_audit["first_departure"],
        "last_departure": plan_audit["last_departure"],
    }
    timing["output_build_seconds"] = time.perf_counter() - started

    _create_output_directory()

    started = time.perf_counter()
    vot_fields = [
        "vehicle_name",
        "origin",
        "destination",
        "departure_timestep",
        "evaluation_cohort",
        "true_vot_per_second",
        "traffic_seed",
        "demand_gen_seed",
        "vot_seed",
        "cohort_assignment_seed",
    ]
    _write_csv(TRIAL_OUTPUT_DIR / VEHICLES_CSV_NAME, _vehicle_field_names(), vehicle_rows)
    _write_csv(TRIAL_OUTPUT_DIR / COHORTS_CSV_NAME, _cohort_field_names(), cohort_rows)
    _write_json(TRIAL_OUTPUT_DIR / SUMMARY_JSON_NAME, summary_payload)
    _write_csv(TRIAL_OUTPUT_DIR / VOT_COHORT_CSV_NAME, vot_fields, vot_rows)
    _write_json(TRIAL_OUTPUT_DIR / PLAN_AUDIT_JSON_NAME, plan_payload)
    timing["output_write_seconds"] = time.perf_counter() - started

    csv_u_turn_audit, u_turn_comparison, combined_u_turn_audit = (
        run_immediate_u_turn_csv_compare_and_combined(
            world_u_turn_audit,
            topology=topology,
        )
    )
    audit_payload = build_immediate_u_turn_audit_payload(
        world_u_turn_audit,
        csv_u_turn_audit,
        u_turn_comparison,
        combined_u_turn_audit,
    )
    _write_json(TRIAL_OUTPUT_DIR / IMMEDIATE_U_TURN_AUDIT_JSON_NAME, audit_payload)

    file_hashes = {}
    for file_name in DATA_FILE_NAMES:
        file_hashes[file_name] = _sha256_file(TRIAL_OUTPUT_DIR / file_name)

    timing["elapsed_before_manifest_write_seconds"] = time.perf_counter() - script_start
    manifest_timing = _manifest_timing_payload(timing)
    manifest = {
        "scenario_name": SCENARIO_NAME,
        "validation_scope": VALIDATION_SCOPE,
        "common_seed_rng_rerun": COMMON_SEED_RNG_RERUN,
        "reference_equality_comparison_performed": REFERENCE_EQUALITY_COMPARISON_PERFORMED,
        "later_fcfs_tvt_mp_vot_travel_time_comparison_input": (
            LATER_FCFS_TVT_MP_VOT_TRAVEL_TIME_COMPARISON_INPUT
        ),
        "common_seed_rng_production_active": COMMON_SEED_RNG_PRODUCTION_ACTIVE,
        "run_purpose_note": RUN_PURPOSE_NOTE,
        "clearance_timesteps": FCFS_CLEARANCE_TIMESTEPS,
        "method_name": METHOD_NAME,
        "node_control_method": NODE_CONTROL_METHOD,
        "production_module_name": PRODUCTION_MODULE_NAME,
        "production_entry_point": PRODUCTION_ENTRY_POINT,
        "production_source_state_note": PRODUCTION_SOURCE_STATE_NOTE,
        "future_compatibility_note": FUTURE_COMPATIBILITY_NOTE,
        "source_fcfs_script": SOURCE_FCFS_SCRIPT,
        "source_route_conditional_validation_script": (
            SOURCE_ROUTE_CONDITIONAL_VALIDATION_SCRIPT
        ),
        "source_existing_prohibit_fcfs_script": SOURCE_EXISTING_PROHIBIT_FCFS_SCRIPT,
        "source_paired_600s_formal_audit_script": SOURCE_PAIRED_600S_FORMAL_AUDIT_SCRIPT,
        "source_audit_reference_fcfs_script": SOURCE_AUDIT_REFERENCE_FCFS_SCRIPT,
        "source_duo_50s_reference_fcfs_script": SOURCE_DUO_50S_REFERENCE_FCFS_SCRIPT,
        "changed_major_experimental_conditions": list(
            CHANGED_MAJOR_EXPERIMENTAL_CONDITIONS
        ),
        "duo_update_time_seconds": DUO_UPDATE_TIME_SECONDS,
        "NUM_VEHICLES": NUM_VEHICLES,
        "departure_start": DEPARTURE_START,
        "departure_end": DEPARTURE_END,
        "traffic_seed": RANDOM_SEED,
        "demand_gen_seed": DEMAND_GEN_SEED,
        "VOT_SEED": VOT_SEED,
        "NONPARTICIPATION_SEED": NONPARTICIPATION_SEED,
        "vehicle_plan_sha256": plan_audit["vehicle_plan_sha256"],
        "participation_assignment_sha256": cohort_hashes["participation_assignment_sha256"],
        "nonparticipating_name_sha256": cohort_hashes["nonparticipating_name_sha256"],
        "participating_name_sha256": cohort_hashes["participating_name_sha256"],
        "participating_vehicle_count": PARTICIPATING_VEHICLE_COUNT,
        "nonparticipating_vehicle_count": NONPARTICIPATING_VEHICLE_COUNT,
        "final_world_t": completion["final_world_t"],
        "final_vehicle_state_counts": completion["final_vehicle_state_counts"],
        "full_trip_completion": completion["full_trip_completion"],
        "traffic_clearance_completed": completion["traffic_clearance_completed"],
        "network_wide_waiting_time_evaluation_completed": True,
        "AWT_s": evaluation_facts["awt_s"],
        "AWWT": evaluation_facts["awwt"],
        "route_conditional_AWT_s": evaluation_facts["route_conditional_awt_s"],
        "route_conditional_AWWT": evaluation_facts["route_conditional_awwt"],
        "average_detour_time_s": evaluation_facts["average_detour_time_s"],
        "average_weighted_detour_time": evaluation_facts["average_weighted_detour_time"],
        "average_od_minimum_free_flow_trip_time_s": (
            evaluation_facts["average_od_minimum_free_flow_trip_time_s"]
        ),
        "average_actual_route_free_flow_trip_time_s": (
            evaluation_facts["average_route_conditional_minimum_trip_time_s"]
        ),
        "vehicle_timestep_identity_count": evaluation_facts["vehicle_timestep_identity_count"],
        "overall_identity_passed": evaluation_facts["overall_identity_passed"],
        "cohort_identity_passed": evaluation_facts["cohort_identity_passed"],
        "weighted_identity_passed": evaluation_facts["weighted_identity_passed"],
        "network_free_flow_signature_digest": (
            evaluation_facts["network_free_flow_signature_digest"]
        ),
        "od_reference_counters": summary_payload["od_reference_counters"],
        "route_conditional_reference_counters": (
            summary_payload["route_conditional_reference_counters"]
        ),
        "counter_summary": summary_payload["counters"],
        "immediate_u_turn_audit_json_name": IMMEDIATE_U_TURN_AUDIT_JSON_NAME,
        "immediate_u_turn_audit_sha256": file_hashes[IMMEDIATE_U_TURN_AUDIT_JSON_NAME],
        "internal_immediate_u_turn_vehicle_count": (
            combined_u_turn_audit.internal_immediate_u_turn_vehicle_count
        ),
        "internal_immediate_u_turn_event_count": (
            combined_u_turn_audit.internal_immediate_u_turn_event_count
        ),
        "route_audit_identity_internal_reverse_adjacent_pair_count": (
            combined_u_turn_audit.route_audit_identity_internal_reverse_adjacent_pair_count
        ),
        "zero_check_passed": combined_u_turn_audit.zero_check_passed,
        "world_csv_counts_agree": combined_u_turn_audit.world_csv_counts_agree,
        "timing_seconds": manifest_timing,
        "formal_output_file_names": [
            VEHICLES_CSV_NAME,
            COHORTS_CSV_NAME,
            SUMMARY_JSON_NAME,
            VOT_COHORT_CSV_NAME,
            PLAN_AUDIT_JSON_NAME,
            IMMEDIATE_U_TURN_AUDIT_JSON_NAME,
            MANIFEST_JSON_NAME,
            RUN_SUMMARY_TXT_NAME,
        ],
        "formal_output_sha256": file_hashes,
    }
    started = time.perf_counter()
    _write_json(TRIAL_OUTPUT_DIR / MANIFEST_JSON_NAME, manifest)
    timing["manifest_write_seconds"] = time.perf_counter() - started
    manifest_sha256 = _sha256_file(TRIAL_OUTPUT_DIR / MANIFEST_JSON_NAME)

    timing["elapsed_before_run_summary_write_seconds"] = time.perf_counter() - script_start
    summary_lines = [
        "FCFS 3000-vehicle clearance=1 common-seed RNG prohibit run "
        "with formal audit and duo_update_time=50 s",
        "Immediate U-turn prohibited on 36 internal nodes; 24 external OD nodes remain False.",
        "prohibit_immediate_u_turn: internal 36 True, external 24 False",
        "changed major experimental conditions versus the paired 600-second "
        "formal-audit runner: duo_update_time_seconds=50 only",
        f"duo_update_time_seconds: {DUO_UPDATE_TIME_SECONDS}",
        RUN_PURPOSE_NOTE,
        f"validation_scope: {VALIDATION_SCOPE}",
        f"clearance timesteps: {FCFS_CLEARANCE_TIMESTEPS}",
        "saved-result equality comparison performed: False",
        "later FCFS versus TVT-MP VOT comparison input: True",
        "common-seed RNG production active: True",
        "Vehicle plan hash matched",
        "cohort hashes matched",
        f"AWT: {evaluation_facts['awt_s']}",
        f"AWWT: {evaluation_facts['awwt']}",
        f"Route-Conditional AWT: {evaluation_facts['route_conditional_awt_s']}",
        f"Route-Conditional AWWT: {evaluation_facts['route_conditional_awwt']}",
        f"average detour time: {evaluation_facts['average_detour_time_s']}",
        f"average weighted detour time: {evaluation_facts['average_weighted_detour_time']}",
        "average OD minimum free-flow trip time: "
        f"{evaluation_facts['average_od_minimum_free_flow_trip_time_s']}",
        "average actual-route free-flow trip time: "
        f"{evaluation_facts['average_route_conditional_minimum_trip_time_s']}",
        "AWT identity passed",
        "AWWT identity passed",
        "OD unique/replay/reuse: "
        f"{evaluation_facts['unique_od_reference_count']}/"
        f"{evaluation_facts['od_reference_replay_run_count']}/"
        f"{evaluation_facts['od_reference_reuse_count']}",
        "actual-route unique/replay/reuse: "
        f"{evaluation_facts['unique_physical_route_count']}/"
        f"{evaluation_facts['reference_replay_run_count']}/"
        f"{evaluation_facts['reference_reuse_count']}",
        "immediate U-turn World audit: zero internal U-turns",
        "immediate U-turn CSV audit: zero internal U-turns",
        "immediate U-turn World/CSV counts agree: True",
        "immediate U-turn zero_check_passed: True",
        f"immediate U-turn audit json: {IMMEDIATE_U_TURN_AUDIT_JSON_NAME}",
        f"immediate U-turn audit sha256: {file_hashes[IMMEDIATE_U_TURN_AUDIT_JSON_NAME]}",
        f"internal_immediate_u_turn_vehicle_count: "
        f"{combined_u_turn_audit.internal_immediate_u_turn_vehicle_count}",
        f"internal_immediate_u_turn_event_count: "
        f"{combined_u_turn_audit.internal_immediate_u_turn_event_count}",
        "route_audit_identity_internal_reverse_adjacent_pair_count: "
        f"{combined_u_turn_audit.route_audit_identity_internal_reverse_adjacent_pair_count}",
        f"FCFS simulation seconds: {timing['exec_simulation_seconds']}",
        "production evaluation seconds: "
        f"{timing['network_wide_waiting_time_evaluation_seconds']}",
        f"output build seconds: {timing['output_build_seconds']}",
        f"output write seconds: {timing['output_write_seconds']}",
        f"manifest write seconds: {timing['manifest_write_seconds']}",
        "elapsed before run summary write seconds: "
        f"{timing['elapsed_before_run_summary_write_seconds']}",
        f"manifest sha256: {manifest_sha256}",
        "formal output success",
        f"output directory: {TRIAL_OUTPUT_DIR}",
    ]
    started = time.perf_counter()
    summary_path = TRIAL_OUTPUT_DIR / RUN_SUMMARY_TXT_NAME
    if summary_path.exists():
        raise FileExistsError(f"Refusing to overwrite {summary_path}.")
    summary_path.write_text("\n".join(summary_lines) + "\n", encoding="utf-8")
    timing["run_summary_write_seconds"] = time.perf_counter() - started
    timing["script_total_seconds"] = time.perf_counter() - script_start

    print(
        "FCFS 3000-vehicle clearance=1 common-seed RNG prohibit run "
        "with formal audit and duo_update_time=50 s completed"
    )
    print(RUN_PURPOSE_NOTE)
    print("saved-result equality comparison performed: False")
    print("immediate U-turn World/CSV audit passed: zero internal U-turns")
    print("Vehicle plan hash matched")
    print("cohort hashes matched")
    print("AWT:", evaluation_facts["awt_s"])
    print("AWWT:", evaluation_facts["awwt"])
    print("Route-Conditional AWT:", evaluation_facts["route_conditional_awt_s"])
    print("Route-Conditional AWWT:", evaluation_facts["route_conditional_awwt"])
    print("average detour time:", evaluation_facts["average_detour_time_s"])
    print("average weighted detour time:", evaluation_facts["average_weighted_detour_time"])
    print(
        "average OD minimum free-flow trip time:",
        evaluation_facts["average_od_minimum_free_flow_trip_time_s"],
    )
    print(
        "average actual-route free-flow trip time:",
        evaluation_facts["average_route_conditional_minimum_trip_time_s"],
    )
    print("AWT identity passed")
    print("AWWT identity passed")
    print(
        "OD unique/replay/reuse:",
        evaluation_facts["unique_od_reference_count"],
        evaluation_facts["od_reference_replay_run_count"],
        evaluation_facts["od_reference_reuse_count"],
    )
    print(
        "actual-route unique/replay/reuse:",
        evaluation_facts["unique_physical_route_count"],
        evaluation_facts["reference_replay_run_count"],
        evaluation_facts["reference_reuse_count"],
    )
    print("FCFS simulation seconds:", timing["exec_simulation_seconds"])
    print(
        "production evaluation seconds:",
        timing["network_wide_waiting_time_evaluation_seconds"],
    )
    print("script total seconds:", timing["script_total_seconds"])
    print("formal output success")
    print("output directory:", TRIAL_OUTPUT_DIR)
    return 0


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    if argv == ["--static-validate-only"]:
        validate_static_contract()
        print("static validation passed")
        return 0
    if len(argv) != 0:
        raise RuntimeError(f"Unknown arguments: {argv!r}.")
    return _run_fcfs_clearance_1_common_seed_rng()


if __name__ == "__main__":
    raise SystemExit(main())
