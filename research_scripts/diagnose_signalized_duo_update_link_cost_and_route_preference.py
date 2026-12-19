"""Diagnostic trial: signalized UXsim link cost and route preference.

This script measures whether a red signal's temporary speed drop is stored
as a high instantaneous travel time at a DUO update, and whether the route
preference at the monitored nodes changes at that same update.

It does not change UXsim, the formal runners, or their output directories.
Run one DUO interval at a time:

    python research_scripts/diagnose_signalized_duo_update_link_cost_and_route_preference.py --duo-update-time 600
    python research_scripts/diagnose_signalized_duo_update_link_cost_and_route_preference.py --duo-update-time 50

The network, demand, signals, seeds, and route-choice settings come from the
formal 2,000-vehicle signalized runner with immediate U-turn prohibition.
DUO 600 seconds leaves ``duo_update_time`` unset, matching that runner.
DUO 50 seconds passes ``duo_update_time=50`` only.

Measurement follows the real ``World.exec_simulation`` order:

1. ``Link.update`` computes ``traveltime_instant`` from the vehicle speeds
   written at the previous timestep. The signal phase is still the phase
   from before this timestep's ``signal_control``.
2. ``Node.generate`` and ``Node.update`` advance the signal.
3. ``Node.transfer`` and the vehicle updates run.
4. On a DUO timestep only, the simulation calls ``route_search_all`` once
   and then ``homogeneous_DUO_update`` once.

The cost-time signal phase and the DUO-time signal phase are different
fields. This script does not treat them as the same value.

After the simulation finishes, the script compares every vehicle's
departure timestep, arrival timestep, travel time, and traveled link
order with the formal runner CSV. The comparison reads the diagnostic
World history. It does not copy formal values into that history.

New runs write to a parity-check scenario directory, so the earlier
diagnostic directories are left unchanged.

``g_5_5`` is a grid-edge node. Its incoming links include a boundary
connector, so it is a low-revisit comparison node, not a strict control
for ``g_3_4``, ``g_3_3``, and ``g_4_1``.
"""

from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from uxsim import World
from uxsim.uxsim import Link
from uxsim.uxsim import RouteChoice

import run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn as formal_runner


DUO_UPDATE_TIME_CHOICES = (600, 50)
HIGH_REVISIT_NODE_NAMES = ("g_3_4", "g_3_3", "g_4_1")
EDGE_COMPARISON_NODE_NAME = "g_5_5"
MONITORED_NODE_NAMES = HIGH_REVISIT_NODE_NAMES + (EDGE_COMPARISON_NODE_NAME,)

# Same absolute tolerance the formal runner uses for travel-time seconds.
PARITY_TRAVEL_TIME_ABS_TOL = 1e-6
FORMAL_VEHICLES_CSV_NAME = "network_wide_waiting_time_vehicles.csv"
PARITY_SUMMARY_JSON_NAME = "parity_check_summary.json"
PARITY_MISMATCH_CSV_NAME = "parity_check_mismatches.csv"
PARITY_MISMATCH_FIELD_NAMES = [
    "vehicle_name",
    "item",
    "diagnostic_value",
    "formal_value",
]

LINK_STATE_FIELD_NAMES = [
    "duo_update_time_seconds",
    "signal_setting",
    "traffic_seed",
    "scenario_name",
    "reference_formal_scenario_name",
    "timestep",
    "link_name",
    "start_node",
    "end_node",
    "node_role",
    "vehicle_count",
    "mean_vehicle_speed_m_per_s",
    "free_flow_travel_time_s",
    "traveltime_instant_s",
    "cost_ratio_to_free_flow",
    "mean_vehicle_speed_is_zero",
    "signal_phase_at_cost_calculation",
    "movement_allowed_at_cost_calculation",
    "signal_phase_at_duo_update",
    "signal_group",
    "is_duo_update_timestep",
]

LINK_COST_FIELD_NAMES = [
    "duo_update_time_seconds",
    "signal_setting",
    "traffic_seed",
    "scenario_name",
    "reference_formal_scenario_name",
    "update_timestep",
    "link_name",
    "start_node",
    "end_node",
    "node_role",
    "traveltime_instant_before_noise_s",
    "used_route_search_cost_s",
    "used_route_search_cost_status",
    "parallel_link_count_same_node_pair",
    "free_flow_travel_time_s",
    "instant_cost_ratio_to_free_flow",
    "used_cost_ratio_to_free_flow",
    "signal_phase_at_cost_calculation",
    "signal_phase_at_duo_update",
    "route_search_matches_duo_interval",
]

ROUTE_PREFERENCE_FIELD_NAMES = [
    "duo_update_time_seconds",
    "signal_setting",
    "traffic_seed",
    "scenario_name",
    "reference_formal_scenario_name",
    "timestep",
    "node_name",
    "node_role",
    "destination_name",
    "inlink_name",
    "outlink_name",
    "preference_before",
    "preference_after",
    "preference_change",
    "choice_probability_before",
    "choice_probability_after",
    "recommended_by_new_shortest_path",
    "recommended_next_node_name",
    "legal_outlink_count",
]

ORIGINAL_ROUTE_SEARCH_ALL = RouteChoice.route_search_all
ORIGINAL_HOMOGENEOUS_DUO_UPDATE = RouteChoice.homogeneous_DUO_update


def _text(value) -> str:
    if value is None:
        return ""
    if type(value) is float:
        return repr(value)
    return str(value)


def _yes_no(value: bool) -> str:
    if value:
        return "yes"
    return "no"


def _node_role(node_name: str) -> str:
    if node_name == EDGE_COMPARISON_NODE_NAME:
        return "edge_low_revisit_not_strict_control"
    if node_name in HIGH_REVISIT_NODE_NAMES:
        return "high_revisit"
    raise RuntimeError(f"Node {node_name} is not a monitored node.")


def _signal_setting_text() -> str:
    parts = []
    for value in formal_runner.SIGNAL_SETTING:
        parts.append(str(value))
    return ",".join(parts)


def _movement_allowed(link, signal_phase) -> bool:
    """Same passage rule as ``Node.transfer``: phase in signal_group, or a one-phase node."""
    if len(link.end_node.signal) <= 1:
        return True
    return signal_phase in link.signal_group


def _signal_group_text(link) -> str:
    parts = []
    for group in link.signal_group:
        parts.append(str(group))
    return ",".join(parts)


def _free_flow_travel_time(link):
    if link.u == 0:
        return None
    return link.length / link.u


def _ratio(numerator, denominator):
    if numerator is None or denominator is None:
        return None
    if denominator == 0:
        return None
    return numerator / denominator


def _mean_vehicle_speed(link):
    """Average ``vehicle.v``. Do not call ``Link.speed``; that property writes a cache."""
    vehicle_count = 0
    speed_sum = 0.0
    for vehicle in link.vehicles:
        vehicle_count = vehicle_count + 1
        speed_sum = speed_sum + float(vehicle.v)
    if vehicle_count == 0:
        return 0, None
    return vehicle_count, speed_sum / vehicle_count


def _choice_probabilities(legal_outlinks, preference_row) -> dict[str, float] | None:
    """Probabilities used by the categorical route choice. One candidate has probability 1.

    This does not draw a random number. A non-finite or negative weight cannot
    be turned into a probability, so the caller records the probability as
    not obtained.
    """
    candidate_count = len(legal_outlinks)
    if candidate_count == 0:
        return {}
    if candidate_count == 1:
        only_link = legal_outlinks[0]
        return {only_link.name: 1.0}

    weights = []
    for outlink in legal_outlinks:
        weight = float(preference_row[outlink.id])
        if math.isfinite(weight) is not True or weight < 0.0:
            return None
        weights.append(weight)

    total_weight = 0.0
    for weight in weights:
        total_weight = total_weight + weight

    probabilities = {}
    if total_weight > 0.0:
        for outlink, weight in zip(legal_outlinks, weights):
            probabilities[outlink.name] = weight / total_weight
        return probabilities

    equal_probability = 1.0 / candidate_count
    for outlink in legal_outlinks:
        probabilities[outlink.name] = equal_probability
    return probabilities


def _legal_outlinks(node, inlink):
    """Outgoing links that immediate U-turn prohibition does not remove."""
    legal_outlinks = []
    for outlink in node.outlinks.values():
        if node.is_immediate_u_turn(inlink, outlink):
            continue
        legal_outlinks.append(outlink)
    return legal_outlinks


class DiagnosticRecorder:
    """Reads selected state after the simulation's own updates and writes three CSVs."""

    def __init__(
        self,
        world: World,
        plans: list[dict],
        output_directory: Path,
        duo_update_time_seconds: int,
        scenario_name: str,
        reference_formal_scenario_name: str,
    ):
        self.world = world
        self.output_directory = output_directory
        self.duo_update_time_seconds = duo_update_time_seconds
        self.scenario_name = scenario_name
        self.reference_formal_scenario_name = reference_formal_scenario_name
        self.signal_setting_text = _signal_setting_text()
        self.traffic_seed = formal_runner.TRAFFIC_SEED
        self.observation_error = None

        self.monitored_nodes = []
        for node_name in MONITORED_NODE_NAMES:
            node = world.get_node(node_name)
            self.monitored_nodes.append(node)

        self.monitored_links = []
        monitored_node_names = set(MONITORED_NODE_NAMES)
        for link in world.LINKS:
            if link.end_node.name in monitored_node_names:
                self.monitored_links.append(link)
        if len(self.monitored_links) == 0:
            raise RuntimeError("No incoming link was found for the monitored nodes.")

        self.links_by_name = {}
        for link in self.monitored_links:
            self.links_by_name[link.name] = link

        self.parallel_link_counts = {}
        for link in world.LINKS:
            pair = (link.start_node.id, link.end_node.id)
            current_count = self.parallel_link_counts.get(pair, 0)
            self.parallel_link_counts[pair] = current_count + 1

        self.node_name_by_id = {}
        for node in world.NODES:
            self.node_name_by_id[node.id] = node.name

        destination_names = []
        seen_destinations = set()
        for plan in plans:
            destination_name = plan["destination"]
            if destination_name in seen_destinations:
                continue
            seen_destinations.add(destination_name)
            destination_names.append(destination_name)
        destination_names.sort()
        self.destination_nodes = []
        for destination_name in destination_names:
            self.destination_nodes.append(world.get_node(destination_name))

        self.pending_timestep = None
        self.pending_link_rows = []

        self.link_state_file = open(
            output_directory / "link_state_timeseries.csv",
            "w",
            newline="",
            encoding="utf-8",
        )
        self.link_cost_file = open(
            output_directory / "duo_update_link_cost.csv",
            "w",
            newline="",
            encoding="utf-8",
        )
        self.route_preference_file = open(
            output_directory / "duo_update_route_preference.csv",
            "w",
            newline="",
            encoding="utf-8",
        )
        self.link_state_writer = csv.DictWriter(
            self.link_state_file,
            fieldnames=LINK_STATE_FIELD_NAMES,
            lineterminator="\n",
        )
        self.link_cost_writer = csv.DictWriter(
            self.link_cost_file,
            fieldnames=LINK_COST_FIELD_NAMES,
            lineterminator="\n",
        )
        self.route_preference_writer = csv.DictWriter(
            self.route_preference_file,
            fieldnames=ROUTE_PREFERENCE_FIELD_NAMES,
            lineterminator="\n",
        )
        self.link_state_writer.writeheader()
        self.link_cost_writer.writeheader()
        self.route_preference_writer.writeheader()

    def note_observation_error(self, error: Exception) -> None:
        if self.observation_error is None:
            self.observation_error = error

    def _identity(self) -> dict:
        return {
            "duo_update_time_seconds": str(self.duo_update_time_seconds),
            "signal_setting": self.signal_setting_text,
            "traffic_seed": str(self.traffic_seed),
            "scenario_name": self.scenario_name,
            "reference_formal_scenario_name": self.reference_formal_scenario_name,
        }

    def after_link_update(self, link) -> None:
        """Called after the real ``Link.update`` has already returned."""
        timestep = link.W.T
        if self.pending_timestep is not None and timestep != self.pending_timestep:
            self._flush_pending_link_rows()
        self.pending_timestep = timestep

        if link.name not in self.links_by_name:
            return

        vehicle_count, mean_speed = _mean_vehicle_speed(link)
        free_flow_travel_time = _free_flow_travel_time(link)
        if len(link.traveltime_instant) == 0:
            traveltime_instant = None
        else:
            traveltime_instant = float(link.traveltime_instant[-1])
        # Link.update has returned, and Node.update has not run yet.
        # This phase is the one that governed the speeds used for traveltime_instant.
        cost_time_phase = link.end_node.signal_phase
        is_duo_update = link.W.T % link.W.DELTAT_ROUTE == 0

        row = self._identity()
        row["timestep"] = str(timestep)
        row["link_name"] = link.name
        row["start_node"] = link.start_node.name
        row["end_node"] = link.end_node.name
        row["node_role"] = _node_role(link.end_node.name)
        row["vehicle_count"] = str(vehicle_count)
        row["mean_vehicle_speed_m_per_s"] = _text(mean_speed)
        row["free_flow_travel_time_s"] = _text(free_flow_travel_time)
        row["traveltime_instant_s"] = _text(traveltime_instant)
        row["cost_ratio_to_free_flow"] = _text(
            _ratio(traveltime_instant, free_flow_travel_time)
        )
        if mean_speed is None:
            row["mean_vehicle_speed_is_zero"] = "no"
        else:
            row["mean_vehicle_speed_is_zero"] = _yes_no(mean_speed == 0.0)
        row["signal_phase_at_cost_calculation"] = str(cost_time_phase)
        row["movement_allowed_at_cost_calculation"] = _yes_no(
            _movement_allowed(link, cost_time_phase)
        )
        row["signal_phase_at_duo_update"] = ""
        row["signal_group"] = _signal_group_text(link)
        row["is_duo_update_timestep"] = _yes_no(is_duo_update)
        self.pending_link_rows.append(row)

    def after_route_search_all(self, route_choice) -> None:
        """Called after the real ``route_search_all`` has already returned."""
        world = route_choice.W
        matches_duo_interval = world.T % world.DELTAT_ROUTE == 0
        if self.pending_timestep != world.T:
            self.note_observation_error(
                RuntimeError(
                    "Link rows for this timestep were not waiting when "
                    "route_search_all returned. "
                    f"pending timestep={self.pending_timestep!r}, World.T={world.T!r}."
                )
            )
        # Node.update has already advanced the signal during this timestep.
        phase_by_link_name = {}
        for link in self.monitored_links:
            phase_by_link_name[link.name] = link.end_node.signal_phase

        if self.pending_timestep == world.T:
            for row in self.pending_link_rows:
                phase = phase_by_link_name[row["link_name"]]
                row["signal_phase_at_duo_update"] = str(phase)

        for link in self.monitored_links:
            self._write_link_cost_row(
                route_choice,
                link,
                phase_by_link_name[link.name],
                matches_duo_interval,
            )
        self._flush_pending_link_rows()

    def _write_link_cost_row(self, route_choice, link, duo_time_phase, matches_duo_interval) -> None:
        start_id = link.start_node.id
        end_id = link.end_node.id
        pair = (start_id, end_id)
        parallel_count = self.parallel_link_counts.get(pair, 0)
        free_flow_travel_time = _free_flow_travel_time(link)
        if len(link.traveltime_instant) == 0:
            traveltime_instant = None
        else:
            traveltime_instant = float(link.traveltime_instant[-1])

        used_cost = None
        if parallel_count != 1:
            status = "not_obtained_parallel_links_between_same_nodes"
        elif route_choice.W.ADJ_MAT[start_id, end_id] == 0:
            status = "not_obtained_node_pair_absent_from_adjacency"
        else:
            used_cost = float(route_choice.adj_mat_time[start_id, end_id])
            status = "obtained_from_adj_mat_time_after_route_search_all"

        cost_time_phase = ""
        if self.pending_timestep == route_choice.W.T:
            for row in self.pending_link_rows:
                if row["link_name"] == link.name:
                    cost_time_phase = row["signal_phase_at_cost_calculation"]
                    break

        cost_row = self._identity()
        cost_row["update_timestep"] = str(route_choice.W.T)
        cost_row["link_name"] = link.name
        cost_row["start_node"] = link.start_node.name
        cost_row["end_node"] = link.end_node.name
        cost_row["node_role"] = _node_role(link.end_node.name)
        cost_row["traveltime_instant_before_noise_s"] = _text(traveltime_instant)
        cost_row["used_route_search_cost_s"] = _text(used_cost)
        cost_row["used_route_search_cost_status"] = status
        cost_row["parallel_link_count_same_node_pair"] = str(parallel_count)
        cost_row["free_flow_travel_time_s"] = _text(free_flow_travel_time)
        cost_row["instant_cost_ratio_to_free_flow"] = _text(
            _ratio(traveltime_instant, free_flow_travel_time)
        )
        cost_row["used_cost_ratio_to_free_flow"] = _text(
            _ratio(used_cost, free_flow_travel_time)
        )
        cost_row["signal_phase_at_cost_calculation"] = cost_time_phase
        cost_row["signal_phase_at_duo_update"] = str(duo_time_phase)
        cost_row["route_search_matches_duo_interval"] = _yes_no(matches_duo_interval)
        self.link_cost_writer.writerow(cost_row)

    def after_homogeneous_duo_update(self, preference_before, preference_after, next_after) -> None:
        """Record copied preferences. ``preference_before`` was copied before the real update."""
        timestep = self.world.T
        for node in self.monitored_nodes:
            inlinks = []
            for inlink in node.inlinks.values():
                inlinks.append(inlink)
            for inlink in inlinks:
                legal_outlinks = _legal_outlinks(node, inlink)
                for destination in self.destination_nodes:
                    before_row = preference_before[destination.id]
                    after_row = preference_after[destination.id]
                    before_probabilities = _choice_probabilities(legal_outlinks, before_row)
                    after_probabilities = _choice_probabilities(legal_outlinks, after_row)
                    next_node_id = int(next_after[node.id, destination.id])
                    next_node_name = self.node_name_by_id.get(next_node_id, "")
                    self._write_preference_rows(
                        timestep,
                        node,
                        inlink,
                        destination,
                        legal_outlinks,
                        before_row,
                        after_row,
                        before_probabilities,
                        after_probabilities,
                        next_node_id,
                        next_node_name,
                    )

    def _write_preference_rows(
        self,
        timestep,
        node,
        inlink,
        destination,
        legal_outlinks,
        before_row,
        after_row,
        before_probabilities,
        after_probabilities,
        next_node_id,
        next_node_name,
    ) -> None:
        if len(legal_outlinks) == 0:
            row = self._preference_identity(timestep, node, inlink, destination, "", 0)
            row["preference_before"] = ""
            row["preference_after"] = ""
            row["preference_change"] = ""
            row["choice_probability_before"] = ""
            row["choice_probability_after"] = ""
            row["recommended_by_new_shortest_path"] = "no"
            row["recommended_next_node_name"] = next_node_name
            self.route_preference_writer.writerow(row)
            return

        for outlink in legal_outlinks:
            preference_before = float(before_row[outlink.id])
            preference_after = float(after_row[outlink.id])
            row = self._preference_identity(
                timestep,
                node,
                inlink,
                destination,
                outlink.name,
                len(legal_outlinks),
            )
            row["preference_before"] = _text(preference_before)
            row["preference_after"] = _text(preference_after)
            row["preference_change"] = _text(preference_after - preference_before)
            if before_probabilities is None:
                row["choice_probability_before"] = ""
            else:
                row["choice_probability_before"] = _text(before_probabilities[outlink.name])
            if after_probabilities is None:
                row["choice_probability_after"] = ""
            else:
                row["choice_probability_after"] = _text(after_probabilities[outlink.name])
            recommended = outlink.end_node.id == next_node_id
            row["recommended_by_new_shortest_path"] = _yes_no(recommended)
            row["recommended_next_node_name"] = next_node_name
            self.route_preference_writer.writerow(row)

    def _preference_identity(self, timestep, node, inlink, destination, outlink_name, legal_count) -> dict:
        row = self._identity()
        row["timestep"] = str(timestep)
        row["node_name"] = node.name
        row["node_role"] = _node_role(node.name)
        row["destination_name"] = destination.name
        row["inlink_name"] = inlink.name
        row["outlink_name"] = outlink_name
        row["legal_outlink_count"] = str(legal_count)
        return row

    def _flush_pending_link_rows(self) -> None:
        for row in self.pending_link_rows:
            self.link_state_writer.writerow(row)
        self.pending_link_rows = []
        self.pending_timestep = None

    def close(self) -> None:
        self._flush_pending_link_rows()
        self.link_state_file.flush()
        self.link_cost_file.flush()
        self.route_preference_file.flush()
        self.link_state_file.close()
        self.link_cost_file.close()
        self.route_preference_file.close()


def _require_formal_conditions() -> None:
    if formal_runner.TRAFFIC_SEED != 0:
        raise RuntimeError(f"TRAFFIC_SEED is {formal_runner.TRAFFIC_SEED}, expected 0.")
    if formal_runner.DEMAND_GEN_SEED != 42:
        raise RuntimeError(
            f"DEMAND_GEN_SEED is {formal_runner.DEMAND_GEN_SEED}, expected 42."
        )
    if formal_runner.VOT_SEED != 1:
        raise RuntimeError(f"VOT_SEED is {formal_runner.VOT_SEED}, expected 1.")
    if formal_runner.COHORT_SEED != 3:
        raise RuntimeError(f"COHORT_SEED is {formal_runner.COHORT_SEED}, expected 3.")
    if formal_runner.NUM_VEHICLES != 2000:
        raise RuntimeError(f"NUM_VEHICLES is {formal_runner.NUM_VEHICLES}, expected 2000.")
    if formal_runner.SIGNAL_SETTING != (59, 0, 59, 0):
        raise RuntimeError(f"SIGNAL_SETTING is {formal_runner.SIGNAL_SETTING!r}.")
    if formal_runner.DELTAN != 1 or formal_runner.REACTION_TIME != 1:
        raise RuntimeError("DELTAN and REACTION_TIME must both be 1.")


def _previous_diagnostic_scenario_name(duo_update_time_seconds: int) -> str:
    """Directory name used by the diagnostic run that already finished."""
    return (
        formal_runner.SCENARIO_NAME
        + "_diagnose_link_cost_route_preference_duo_"
        + str(duo_update_time_seconds)
        + "s"
    )


def _scenario_name(duo_update_time_seconds: int) -> str:
    scenario_name = (
        formal_runner.SCENARIO_NAME
        + "_diagnose_link_cost_route_preference_parity_duo_"
        + str(duo_update_time_seconds)
        + "s"
    )
    previous_name = _previous_diagnostic_scenario_name(duo_update_time_seconds)
    if scenario_name == previous_name:
        raise RuntimeError(
            "The parity-check scenario name must differ from the earlier diagnostic name."
        )
    return scenario_name


def _reference_formal_scenario_name(duo_update_time_seconds: int) -> str:
    if duo_update_time_seconds == 600:
        return formal_runner.SCENARIO_NAME
    if duo_update_time_seconds == 50:
        return formal_runner.SCENARIO_NAME + "_duo_update_50s"
    raise RuntimeError(f"DUO update time {duo_update_time_seconds} is not supported.")


def _output_directory(scenario_name: str) -> Path:
    output_directory = (
        REPO_ROOT
        / "research_outputs"
        / "diagnostic"
        / scenario_name
    )
    if output_directory.exists():
        raise SystemExit(
            "Diagnostic output directory already exists. "
            "This script does not overwrite it: "
            + str(output_directory)
        )
    return output_directory


def build_diagnostic_world(duo_update_time_seconds: int, scenario_name: str) -> World:
    """Build the formal signalized network.

    DUO 600 does not pass ``duo_update_time``, so World keeps its default.
    DUO 50 passes only that argument.
    """
    world_arguments = {
        "name": scenario_name,
        "deltan": formal_runner.DELTAN,
        "reaction_time": formal_runner.REACTION_TIME,
        "tmax": formal_runner.SAFE_LAST_TIMESTEP_CAP,
        "random_seed": formal_runner.TRAFFIC_SEED,
        "print_mode": 1,
        "save_mode": 0,
        "show_mode": 0,
        "show_progress": 1,
        "show_progress_deltat": 600,
    }
    if duo_update_time_seconds == 50:
        world_arguments["duo_update_time"] = 50
    elif duo_update_time_seconds != 600:
        raise RuntimeError(f"DUO update time {duo_update_time_seconds} is not supported.")

    world = World(**world_arguments)
    spacing = 1.0
    for row in range(formal_runner.GRID_SIZE):
        for column in range(formal_runner.GRID_SIZE):
            offset = formal_runner.signal_offset_for_intersection(row, column)
            world.addNode(
                formal_runner._grid_node_name(row, column),
                column * spacing,
                -row * spacing,
                signal=list(formal_runner.SIGNAL_SETTING),
                signal_offset=offset,
                prohibit_immediate_u_turn=True,
            )
    for column in range(formal_runner.GRID_SIZE):
        world.addNode(
            f"top_{column}",
            column * spacing,
            spacing,
        )
        world.addNode(
            f"bottom_{column}",
            column * spacing,
            -formal_runner.GRID_SIZE * spacing,
        )
    for row in range(formal_runner.GRID_SIZE):
        world.addNode(f"left_{row}", -spacing, -row * spacing)
        world.addNode(
            f"right_{row}",
            formal_runner.GRID_SIZE * spacing,
            -row * spacing,
        )

    for link_name, start_node, end_node, length, signal_group in formal_runner.ALL_LINK_SPECS:
        world.addLink(
            link_name,
            start_node,
            end_node,
            length=length,
            free_flow_speed=formal_runner.FREE_FLOW_SPEED,
            jam_density=formal_runner.JAM_DENSITY,
            number_of_lanes=formal_runner.NUMBER_OF_LANES,
            merge_priority=formal_runner.MERGE_PRIORITY,
            signal_group=signal_group,
        )
    return world


def _require_ids_match_list_positions(world: World) -> None:
    """Route search indexes matrices by node.id and link.id, which follow list order."""
    for index, node in enumerate(world.NODES):
        if node.id != index:
            raise RuntimeError(
                f"Node {node.name} id is {node.id}, list position is {index}."
            )
    for index, link in enumerate(world.LINKS):
        if link.id != index:
            raise RuntimeError(
                f"Link {link.name} id is {link.id}, list position is {index}."
            )


def _require_world_route_settings(world: World, duo_update_time_seconds: int) -> None:
    if world.DELTAT != 1:
        raise RuntimeError(f"DELTAT is {world.DELTAT!r}, expected 1.")
    if world.DUO_UPDATE_TIME != duo_update_time_seconds:
        raise RuntimeError(
            f"DUO_UPDATE_TIME is {world.DUO_UPDATE_TIME!r}, "
            f"expected {duo_update_time_seconds}."
        )
    if world.DELTAT_ROUTE != duo_update_time_seconds:
        raise RuntimeError(
            f"DELTAT_ROUTE is {world.DELTAT_ROUTE!r}, "
            f"expected {duo_update_time_seconds}."
        )
    if world.DUO_UPDATE_WEIGHT != 0.5:
        raise RuntimeError(f"DUO_UPDATE_WEIGHT is {world.DUO_UPDATE_WEIGHT!r}, expected 0.5.")
    if world.DUO_NOISE != 0.01:
        raise RuntimeError(f"DUO_NOISE is {world.DUO_NOISE!r}, expected 0.01.")
    if world.route_choice_principle != "homogeneous_DUO":
        raise RuntimeError(
            f"route_choice_principle is {world.route_choice_principle!r}."
        )
    if world.route_choice_update_gradual is not False:
        raise RuntimeError("route_choice_update_gradual must stay False.")
    if world.instantaneous_TT_timestep_interval != 5:
        raise RuntimeError(
            "instantaneous_TT_timestep_interval is "
            f"{world.instantaneous_TT_timestep_interval!r}, expected 5."
        )
    if world.random_seed != 0:
        raise RuntimeError(f"random_seed is {world.random_seed!r}, expected 0.")
    if not hasattr(world, "_common_seed_rng_internal_entropy"):
        raise RuntimeError("Common-seed internal entropy is missing.")
    if not hasattr(world, "normal_merge_rng"):
        raise RuntimeError("normal_merge_rng is missing.")


def _attach_link_observers(world: World, recorder: DiagnosticRecorder) -> None:
    for link in world.LINKS:
        def observed_update(link=link):
            Link.update(link)
            try:
                recorder.after_link_update(link)
            except Exception as error:
                recorder.note_observation_error(error)

        link.update = observed_update


def _attach_route_choice_observers(recorder: DiagnosticRecorder) -> None:
    if getattr(RouteChoice.route_search_all, "_diagnostic_observer", False):
        raise RuntimeError("route_search_all observer is already installed.")
    if getattr(RouteChoice.homogeneous_DUO_update, "_diagnostic_observer", False):
        raise RuntimeError("homogeneous_DUO_update observer is already installed.")

    def observed_route_search_all(self, infty=np.inf, noise=0):
        ORIGINAL_ROUTE_SEARCH_ALL(self, infty=infty, noise=noise)
        try:
            recorder.after_route_search_all(self)
        except Exception as error:
            recorder.note_observation_error(error)

    def observed_homogeneous_duo_update(self):
        preference_before = None
        try:
            preference_before = np.array(self.route_pref, copy=True)
        except Exception as error:
            recorder.note_observation_error(error)
        ORIGINAL_HOMOGENEOUS_DUO_UPDATE(self)
        if preference_before is None:
            return
        try:
            preference_after = np.array(self.route_pref, copy=True)
            next_after = np.array(self.next, copy=True)
            recorder.after_homogeneous_duo_update(
                preference_before,
                preference_after,
                next_after,
            )
        except Exception as error:
            recorder.note_observation_error(error)

    observed_route_search_all._diagnostic_observer = True
    observed_homogeneous_duo_update._diagnostic_observer = True
    RouteChoice.route_search_all = observed_route_search_all
    RouteChoice.homogeneous_DUO_update = observed_homogeneous_duo_update


def _restore_route_choice_methods() -> None:
    RouteChoice.route_search_all = ORIGINAL_ROUTE_SEARCH_ALL
    RouteChoice.homogeneous_DUO_update = ORIGINAL_HOMOGENEOUS_DUO_UPDATE


def _formal_vehicles_csv_path(reference_formal_scenario_name: str) -> Path:
    return (
        REPO_ROOT
        / "research_outputs"
        / "trial"
        / reference_formal_scenario_name
        / FORMAL_VEHICLES_CSV_NAME
    )


def _require_formal_vehicles_csv(reference_formal_scenario_name: str) -> Path:
    csv_path = _formal_vehicles_csv_path(reference_formal_scenario_name)
    if csv_path.is_file() is not True:
        raise RuntimeError(
            "Formal vehicle CSV is missing. The parity check reads it and does not create it: "
            + str(csv_path)
        )
    return csv_path


def _parse_csv_timestep(text: str, vehicle_name: str, field_name: str) -> int:
    try:
        value = int(text)
    except ValueError as error:
        raise RuntimeError(
            f"Formal CSV {field_name} for {vehicle_name} is not an integer: {text!r}."
        ) from error
    if str(value) != text:
        raise RuntimeError(
            f"Formal CSV {field_name} for {vehicle_name} is not a plain integer: {text!r}."
        )
    return value


def _travel_times_match(diagnostic_value: float, formal_value: float) -> bool:
    if diagnostic_value == formal_value:
        return True
    return math.isclose(
        diagnostic_value,
        formal_value,
        rel_tol=0.0,
        abs_tol=PARITY_TRAVEL_TIME_ABS_TOL,
    )


def _read_formal_vehicle_rows(csv_path: Path, expected_scenario_name: str) -> dict:
    """Read the formal CSV. This function does not open the file for writing."""
    rows_by_name = {}
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        required_fields = [
            "scenario_name",
            "vehicle_name",
            "actual_departure_timestep",
            "actual_arrival_timestep",
            "actual_travel_time_s",
            "route_audit_identity",
        ]
        if reader.fieldnames is None:
            raise RuntimeError(f"Formal vehicle CSV has no header: {csv_path}")
        for field_name in required_fields:
            if field_name not in reader.fieldnames:
                raise RuntimeError(
                    f"Formal vehicle CSV is missing column {field_name}: {csv_path}"
                )
        for row in reader:
            vehicle_name = row["vehicle_name"]
            if vehicle_name in rows_by_name:
                raise RuntimeError(
                    f"Formal vehicle CSV repeats vehicle name {vehicle_name}."
                )
            if row["scenario_name"] != expected_scenario_name:
                raise RuntimeError(
                    "Formal vehicle CSV scenario_name does not match the reference scenario. "
                    f"vehicle={vehicle_name} csv={row['scenario_name']!r} "
                    f"expected={expected_scenario_name!r}."
                )
            route_value = json.loads(row["route_audit_identity"])
            if type(route_value) is not list:
                raise RuntimeError(
                    f"Formal route_audit_identity for {vehicle_name} is not a list."
                )
            route_names = []
            for link_name in route_value:
                if type(link_name) is not str:
                    raise RuntimeError(
                        f"Formal route_audit_identity for {vehicle_name} contains a non-string."
                    )
                route_names.append(link_name)
            rows_by_name[vehicle_name] = {
                "actual_departure_timestep": _parse_csv_timestep(
                    row["actual_departure_timestep"],
                    vehicle_name,
                    "actual_departure_timestep",
                ),
                "actual_arrival_timestep": _parse_csv_timestep(
                    row["actual_arrival_timestep"],
                    vehicle_name,
                    "actual_arrival_timestep",
                ),
                "actual_travel_time_s": float(row["actual_travel_time_s"]),
                "route_audit_identity": route_names,
            }
    return rows_by_name


def _diagnostic_vehicle_history(vehicle, deltat: float) -> dict:
    """Read one finished vehicle from the diagnostic World.

    Departure and arrival are the same timestep fields the formal evaluator
    stores. Travel time is the timestep difference times DELTAT. The link
    order comes from traveled_route with the same flags the formal evaluator
    uses.
    """
    if type(vehicle.departure_time) is not int or vehicle.departure_time < 0:
        raise RuntimeError(
            f"Diagnostic vehicle {vehicle.name} departure_time is {vehicle.departure_time!r}."
        )
    if type(vehicle.arrival_time) is not int or vehicle.arrival_time < 0:
        raise RuntimeError(
            f"Diagnostic vehicle {vehicle.name} arrival_time is {vehicle.arrival_time!r}."
        )
    trip_timesteps = vehicle.arrival_time - vehicle.departure_time
    travel_time_s = trip_timesteps * deltat
    route, _timestamps = vehicle.traveled_route(
        include_arrival_time=False,
        include_departure_time=False,
    )
    route_names = []
    for link in route.links:
        route_names.append(str(link.name))
    return {
        "actual_departure_timestep": vehicle.departure_time,
        "actual_arrival_timestep": vehicle.arrival_time,
        "actual_travel_time_s": travel_time_s,
        "vehicle_travel_time_s": float(vehicle.travel_time),
        "route_audit_identity": route_names,
    }


def _append_mismatch(mismatches: list, vehicle_name: str, item: str, diagnostic_value, formal_value) -> None:
    mismatches.append(
        {
            "vehicle_name": vehicle_name,
            "item": item,
            "diagnostic_value": diagnostic_value,
            "formal_value": formal_value,
        }
    )


def _write_parity_outputs(output_directory: Path, summary: dict, mismatches: list) -> None:
    summary_path = output_directory / PARITY_SUMMARY_JSON_NAME
    mismatch_path = output_directory / PARITY_MISMATCH_CSV_NAME
    if summary_path.exists():
        raise RuntimeError(f"Refusing to overwrite {summary_path}.")
    if mismatch_path.exists():
        raise RuntimeError(f"Refusing to overwrite {mismatch_path}.")
    summary_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    with mismatch_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=PARITY_MISMATCH_FIELD_NAMES,
            lineterminator="\n",
        )
        writer.writeheader()
        for mismatch in mismatches:
            writer.writerow(
                {
                    "vehicle_name": mismatch["vehicle_name"],
                    "item": mismatch["item"],
                    "diagnostic_value": json.dumps(
                        mismatch["diagnostic_value"],
                        ensure_ascii=False,
                    ),
                    "formal_value": json.dumps(
                        mismatch["formal_value"],
                        ensure_ascii=False,
                    ),
                }
            )


def run_parity_check(
    world: World,
    output_directory: Path,
    reference_formal_scenario_name: str,
    duo_update_time_seconds: int,
    scenario_name: str,
) -> bool:
    """Compare diagnostic World history with the formal vehicle CSV.

    Called only after the simulation has finished. Formal values are read
    for comparison. They are not written back onto the vehicles.
    """
    csv_path = _require_formal_vehicles_csv(reference_formal_scenario_name)
    formal_rows = _read_formal_vehicle_rows(csv_path, reference_formal_scenario_name)

    diagnostic_names = []
    for vehicle_name in world.VEHICLES:
        diagnostic_names.append(vehicle_name)
    diagnostic_names.sort()

    formal_names = []
    for vehicle_name in formal_rows:
        formal_names.append(vehicle_name)
    formal_names.sort()

    mismatches = []
    diagnostic_name_set = set(diagnostic_names)
    formal_name_set = set(formal_names)
    if diagnostic_name_set != formal_name_set:
        only_diagnostic = []
        for vehicle_name in diagnostic_names:
            if vehicle_name not in formal_name_set:
                only_diagnostic.append(vehicle_name)
        only_formal = []
        for vehicle_name in formal_names:
            if vehicle_name not in diagnostic_name_set:
                only_formal.append(vehicle_name)
        _append_mismatch(
            mismatches,
            "",
            "vehicle_name_set",
            only_diagnostic,
            only_formal,
        )

    route_match_count = 0
    departure_match_count = 0
    arrival_match_count = 0
    travel_time_match_count = 0
    mismatched_vehicle_names = set()

    shared_names = []
    for vehicle_name in diagnostic_names:
        if vehicle_name in formal_name_set:
            shared_names.append(vehicle_name)

    deltat = float(world.DELTAT)
    for vehicle_name in shared_names:
        vehicle = world.VEHICLES[vehicle_name]
        formal_row = formal_rows[vehicle_name]
        try:
            diagnostic_row = _diagnostic_vehicle_history(vehicle, deltat)
        except Exception as error:
            mismatched_vehicle_names.add(vehicle_name)
            _append_mismatch(
                mismatches,
                vehicle_name,
                "diagnostic_history",
                str(error),
                None,
            )
            continue

        if diagnostic_row["route_audit_identity"] == formal_row["route_audit_identity"]:
            route_match_count = route_match_count + 1
        else:
            mismatched_vehicle_names.add(vehicle_name)
            _append_mismatch(
                mismatches,
                vehicle_name,
                "route_audit_identity",
                diagnostic_row["route_audit_identity"],
                formal_row["route_audit_identity"],
            )

        if diagnostic_row["actual_departure_timestep"] == formal_row["actual_departure_timestep"]:
            departure_match_count = departure_match_count + 1
        else:
            mismatched_vehicle_names.add(vehicle_name)
            _append_mismatch(
                mismatches,
                vehicle_name,
                "actual_departure_timestep",
                diagnostic_row["actual_departure_timestep"],
                formal_row["actual_departure_timestep"],
            )

        if diagnostic_row["actual_arrival_timestep"] == formal_row["actual_arrival_timestep"]:
            arrival_match_count = arrival_match_count + 1
        else:
            mismatched_vehicle_names.add(vehicle_name)
            _append_mismatch(
                mismatches,
                vehicle_name,
                "actual_arrival_timestep",
                diagnostic_row["actual_arrival_timestep"],
                formal_row["actual_arrival_timestep"],
            )

        travel_time_matches_formal = _travel_times_match(
            float(diagnostic_row["actual_travel_time_s"]),
            float(formal_row["actual_travel_time_s"]),
        )
        vehicle_travel_time_matches_history = _travel_times_match(
            float(diagnostic_row["vehicle_travel_time_s"]),
            float(diagnostic_row["actual_travel_time_s"]),
        )
        if travel_time_matches_formal and vehicle_travel_time_matches_history:
            travel_time_match_count = travel_time_match_count + 1
        else:
            mismatched_vehicle_names.add(vehicle_name)
            _append_mismatch(
                mismatches,
                vehicle_name,
                "actual_travel_time_s",
                {
                    "from_timesteps": diagnostic_row["actual_travel_time_s"],
                    "vehicle_travel_time": diagnostic_row["vehicle_travel_time_s"],
                },
                formal_row["actual_travel_time_s"],
            )

    for vehicle_name in diagnostic_names:
        if vehicle_name not in formal_name_set:
            mismatched_vehicle_names.add(vehicle_name)
    for vehicle_name in formal_names:
        if vehicle_name not in diagnostic_name_set:
            mismatched_vehicle_names.add(vehicle_name)

    evaluated_vehicle_count = len(diagnostic_names)
    mismatch_vehicle_count = len(mismatched_vehicle_names)
    parity_passed = (
        evaluated_vehicle_count == formal_runner.NUM_VEHICLES
        and len(formal_names) == formal_runner.NUM_VEHICLES
        and diagnostic_name_set == formal_name_set
        and route_match_count == formal_runner.NUM_VEHICLES
        and departure_match_count == formal_runner.NUM_VEHICLES
        and arrival_match_count == formal_runner.NUM_VEHICLES
        and travel_time_match_count == formal_runner.NUM_VEHICLES
        and mismatch_vehicle_count == 0
    )
    if parity_passed:
        parity_result = "PASS"
    else:
        parity_result = "FAIL"

    summary = {
        "duo_update_time_seconds": duo_update_time_seconds,
        "scenario_name": scenario_name,
        "reference_formal_scenario_name": reference_formal_scenario_name,
        "formal_vehicles_csv": str(csv_path),
        "evaluated_vehicle_count": evaluated_vehicle_count,
        "formal_csv_vehicle_count": len(formal_names),
        "route_match_count": route_match_count,
        "departure_match_count": departure_match_count,
        "arrival_match_count": arrival_match_count,
        "travel_time_match_count": travel_time_match_count,
        "mismatch_vehicle_count": mismatch_vehicle_count,
        "travel_time_abs_tol": PARITY_TRAVEL_TIME_ABS_TOL,
        "parity_check": parity_result,
        "mismatches": mismatches,
    }
    _write_parity_outputs(output_directory, summary, mismatches)

    print("evaluated vehicle count: " + str(evaluated_vehicle_count))
    print("route match count: " + str(route_match_count))
    print("departure match count: " + str(departure_match_count))
    print("arrival match count: " + str(arrival_match_count))
    print("travel time match count: " + str(travel_time_match_count))
    print("mismatch vehicle count: " + str(mismatch_vehicle_count))
    if mismatch_vehicle_count != 0 or len(mismatches) != 0:
        for mismatch in mismatches:
            print(
                "mismatch: "
                + str(mismatch["vehicle_name"])
                + " "
                + str(mismatch["item"])
            )
    print("PARITY CHECK: " + parity_result)
    return parity_passed


def _parse_duo_update_time(argv: list[str]) -> int:
    if argv is None:
        argv = []
    if len(argv) != 2 or argv[0] != "--duo-update-time":
        raise SystemExit(
            "Pass one condition: --duo-update-time 600 or --duo-update-time 50. "
            "This script does not run both conditions together."
        )
    text = argv[1]
    if text == "600":
        return 600
    if text == "50":
        return 50
    raise SystemExit(
        f"DUO update time {text!r} is not supported. Use 600 or 50."
    )


def run_diagnostic(duo_update_time_seconds: int) -> tuple[Path, bool]:
    _require_formal_conditions()
    scenario_name = _scenario_name(duo_update_time_seconds)
    reference_name = _reference_formal_scenario_name(duo_update_time_seconds)
    output_directory = _output_directory(scenario_name)
    _require_formal_vehicles_csv(reference_name)

    plans = formal_runner.generate_vehicle_plans()
    formal_runner.verify_vehicle_plans(plans)
    ordered_names = formal_runner._ordered_vehicle_names(plans)
    nonparticipating_names = formal_runner.select_nonparticipating_names(ordered_names)
    participating_names = formal_runner._participating_names(
        ordered_names,
        nonparticipating_names,
    )
    formal_runner.verify_cohort_hashes(plans, nonparticipating_names, participating_names)
    vot_values = formal_runner.generate_true_vot_per_second(len(plans))
    formal_runner.build_vot_and_cohort_ledgers(
        plans,
        vot_values,
        nonparticipating_names,
    )

    world = build_diagnostic_world(duo_update_time_seconds, scenario_name)
    _require_world_route_settings(world, duo_update_time_seconds)
    formal_runner.verify_signal_and_network(world)
    _require_ids_match_list_positions(world)
    formal_runner.add_vehicles_to_world(world, plans)
    world.finalize_scenario()
    if world.TSIZE != formal_runner.SAFE_LAST_TIMESTEP_CAP:
        raise RuntimeError(
            f"World.TSIZE is {world.TSIZE}, "
            f"expected {formal_runner.SAFE_LAST_TIMESTEP_CAP}."
        )

    output_directory.mkdir(parents=True)
    recorder = DiagnosticRecorder(
        world,
        plans,
        output_directory,
        duo_update_time_seconds,
        scenario_name,
        reference_name,
    )
    _attach_link_observers(world, recorder)
    _attach_route_choice_observers(recorder)
    try:
        formal_runner.run_until_full_completion(world)
    finally:
        try:
            recorder.close()
        finally:
            _restore_route_choice_methods()
    if recorder.observation_error is not None:
        raise recorder.observation_error
    parity_passed = run_parity_check(
        world,
        output_directory,
        reference_name,
        duo_update_time_seconds,
        scenario_name,
    )
    return output_directory, parity_passed


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    duo_update_time_seconds = _parse_duo_update_time(argv)
    output_directory, parity_passed = run_diagnostic(duo_update_time_seconds)
    print("Diagnostic CSVs written to " + str(output_directory))
    if parity_passed:
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
