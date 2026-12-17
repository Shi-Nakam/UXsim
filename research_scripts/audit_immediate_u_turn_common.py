"""
Immediate U-turn audit shared by 2,000 / 3,000 vehicle scenarios.

This module does not write files and does not change production. Callers pass
network link endpoints and the internal-node name set. Scenario names and DUO
update intervals are not hard-coded here.

Two audit modes share one topology definition of an immediate U-turn:

1. Real World: Vehicle.traveled_route().links (Link objects)
2. Saved CSV: network_wide_waiting_time_vehicles.csv route_audit_identity

Node.is_immediate_u_turn returns False when prohibit_immediate_u_turn is False,
even if the move is a geometric U-turn. Historical counts therefore use the
topology helper below. Prohibit scenarios also check agreement with
Node.is_immediate_u_turn.

Formal metrics (NOTES_6 section 13.2 / NOTES_5 section 32.40.5):

- internal_immediate_u_turn_vehicle_count
- internal_immediate_u_turn_event_count
- route_audit_identity_internal_reverse_adjacent_pair_count
"""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path


# ---------------------------------------------------------------------------
# Network tables passed by the caller
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class LinkEndpointRecord:
    """One directed link. Names only; no World objects are stored."""

    link_name: str
    start_node_name: str
    end_node_name: str


@dataclass(frozen=True)
class NetworkTopologyTable:
    """
    Link-name lookup built from caller-supplied endpoint rows.

    Duplicate link names are rejected when the table is built.
    """

    link_by_name: dict
    internal_node_names: frozenset


def build_network_topology_table(
    link_endpoint_rows,
    internal_node_names,
) -> NetworkTopologyTable:
    """
    Build a topology table from explicit link endpoint rows.

    link_endpoint_rows:
        Iterable of LinkEndpointRecord, or of
        (link_name, start_node_name, end_node_name) triples.
    internal_node_names:
        Iterable of node name strings (for a 6x6 grid, the 36 g_* nodes).
    """
    if internal_node_names is None:
        raise ValueError("internal_node_names must not be None.")

    internal_set = frozenset(internal_node_names)
    if len(internal_set) == 0:
        raise ValueError("internal_node_names must not be empty.")

    link_by_name = {}
    row_index = 0
    for raw_row in link_endpoint_rows:
        row_index = row_index + 1
        link_name, start_name, end_name = _normalize_endpoint_row(raw_row, row_index)
        if link_name in link_by_name:
            previous = link_by_name[link_name]
            raise ValueError(
                "Duplicate link definition for "
                f"{link_name!r}. previous=({previous.start_node_name!r}, "
                f"{previous.end_node_name!r}) new=({start_name!r}, {end_name!r})."
            )
        link_by_name[link_name] = LinkEndpointRecord(
            link_name=link_name,
            start_node_name=start_name,
            end_node_name=end_name,
        )

    if len(link_by_name) == 0:
        raise ValueError("link_endpoint_rows produced an empty link table.")

    return NetworkTopologyTable(
        link_by_name=link_by_name,
        internal_node_names=internal_set,
    )


def _normalize_endpoint_row(raw_row, row_index: int) -> tuple:
    if isinstance(raw_row, LinkEndpointRecord):
        link_name = raw_row.link_name
        start_name = raw_row.start_node_name
        end_name = raw_row.end_node_name
    elif isinstance(raw_row, (tuple, list)) and len(raw_row) >= 3:
        link_name = raw_row[0]
        start_name = raw_row[1]
        end_name = raw_row[2]
    else:
        raise ValueError(
            f"link_endpoint_rows row {row_index} must be a LinkEndpointRecord "
            "or a (link_name, start_node_name, end_node_name) sequence."
        )

    if not isinstance(link_name, str) or link_name == "":
        raise ValueError(f"link_endpoint_rows row {row_index}: link_name is invalid.")
    if not isinstance(start_name, str) or start_name == "":
        raise ValueError(
            f"link_endpoint_rows row {row_index}: start_node_name is invalid."
        )
    if not isinstance(end_name, str) or end_name == "":
        raise ValueError(
            f"link_endpoint_rows row {row_index}: end_node_name is invalid."
        )
    return link_name, start_name, end_name


# ---------------------------------------------------------------------------
# Topology immediate U-turn (independent of prohibit_immediate_u_turn)
# ---------------------------------------------------------------------------

def is_topology_immediate_u_turn_by_endpoints(
    inlink_start_node_name: str,
    inlink_end_node_name: str,
    outlink_start_node_name: str,
    outlink_end_node_name: str,
    internal_node_names: frozenset,
) -> bool:
    """
    Return True when the adjacent directed links form an immediate U-turn
    at an internal node.

    Matches the geometric part of Node.is_immediate_u_turn:
    - inlink ends at the passage node
    - outlink starts at the passage node
    - outlink ends at the inlink start node
    - inlink is not a self-loop on the passage node
    - the passage node is in the internal set

    Does not read prohibit_immediate_u_turn.
    """
    if inlink_end_node_name != outlink_start_node_name:
        return False
    passage_node_name = inlink_end_node_name
    if passage_node_name not in internal_node_names:
        return False
    if inlink_start_node_name == passage_node_name:
        # Self-loop on the passage node is outside the prohibition definition.
        return False
    if outlink_end_node_name != inlink_start_node_name:
        return False
    return True


def is_topology_immediate_u_turn_link_objects(
    inlink,
    outlink,
    internal_node_names: frozenset,
) -> bool:
    """Same topology test using live Link objects and Node.name."""
    if inlink is None or outlink is None:
        raise ValueError("inlink and outlink must not be None.")
    if inlink.end_node is not outlink.start_node:
        return False
    passage_node = inlink.end_node
    passage_name = passage_node.name
    if passage_name not in internal_node_names:
        return False
    if inlink.start_node is passage_node:
        return False
    if outlink.end_node is not inlink.start_node:
        return False
    return True


# ---------------------------------------------------------------------------
# Audit result objects
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ImmediateUTurnEventRecord:
    """One internal immediate U-turn adjacent pair."""

    vehicle_name: str
    pair_index: int
    passage_node_name: str
    inlink_name: str
    outlink_name: str


@dataclass(frozen=True)
class ImmediateUTurnAuditResult:
    """
    Result of one audit pass (real World, saved CSV, or a comparison).

    audit_mode:
        "real_world", "saved_csv", or "combined"

    zero_check_passed:
        True: prohibit zero-count requirement passed.
        False: prohibit zero-count requirement failed.
        None: prohibit zero-count requirement not applied.
    """

    scenario_name: str
    audit_mode: str
    evaluated_vehicle_count: int
    evaluated_vehicle_names: tuple[str, ...]
    internal_node_count: int
    internal_node_names: frozenset[str]
    prohibit_scenario: bool
    internal_immediate_u_turn_vehicle_count: int
    internal_immediate_u_turn_event_count: int
    route_audit_identity_internal_reverse_adjacent_pair_count: int
    zero_requirement_applied: bool
    zero_check_passed: bool | None
    world_csv_counts_agree: bool | None
    event_records: tuple


@dataclass(frozen=True)
class ImmediateUTurnComparisonResult:
    """Agreement check between a real-World audit and a CSV audit."""

    scenario_name: str
    world_result: ImmediateUTurnAuditResult
    csv_result: ImmediateUTurnAuditResult
    vehicle_counts_agree: bool
    event_counts_agree: bool
    world_csv_counts_agree: bool
    zero_check_passed: bool | None


# ---------------------------------------------------------------------------
# Shared counting on a name sequence
# ---------------------------------------------------------------------------

def count_internal_immediate_u_turns_on_link_name_sequence(
    vehicle_name: str,
    link_names,
    topology: NetworkTopologyTable,
) -> tuple:
    """
    Count internal immediate U-turns on one ordered link-name sequence.

    Returns (event_count, event_records).
    Raises ValueError on unknown names or discontinuous adjacent links.
    """
    names = list(link_names)
    if len(names) == 0:
        raise ValueError(
            f"Vehicle {vehicle_name!r}: link name sequence is empty."
        )

    events = []
    previous_record = None
    pair_index = 0
    for name in names:
        if not isinstance(name, str) or name == "":
            raise ValueError(
                f"Vehicle {vehicle_name!r}: link name {name!r} is invalid."
            )
        if name not in topology.link_by_name:
            raise ValueError(
                f"Vehicle {vehicle_name!r}: unknown link name {name!r}."
            )
        record = topology.link_by_name[name]
        if previous_record is not None:
            if previous_record.end_node_name != record.start_node_name:
                raise ValueError(
                    f"Vehicle {vehicle_name!r}: discontinuous link pair "
                    f"{previous_record.link_name!r} "
                    f"(ends at {previous_record.end_node_name!r}) → "
                    f"{record.link_name!r} "
                    f"(starts at {record.start_node_name!r})."
                )
            if is_topology_immediate_u_turn_by_endpoints(
                previous_record.start_node_name,
                previous_record.end_node_name,
                record.start_node_name,
                record.end_node_name,
                topology.internal_node_names,
            ):
                events.append(
                    ImmediateUTurnEventRecord(
                        vehicle_name=vehicle_name,
                        pair_index=pair_index,
                        passage_node_name=previous_record.end_node_name,
                        inlink_name=previous_record.link_name,
                        outlink_name=record.link_name,
                    )
                )
            pair_index = pair_index + 1
        previous_record = record

    return len(events), tuple(events)


def _event_record_identity(event: ImmediateUTurnEventRecord) -> tuple:
    """One U-turn event for multiset comparison (order-independent)."""
    return (
        event.vehicle_name,
        event.pair_index,
        event.passage_node_name,
        event.inlink_name,
        event.outlink_name,
    )


def _event_identity_multiset(events) -> dict:
    """
    Count identical events. Same vehicle at different pair_index stays distinct.
    """
    counts = {}
    for event in events:
        key = _event_record_identity(event)
        counts[key] = counts.get(key, 0) + 1
    return counts


def _event_identity_multisets_agree(left_events, right_events) -> bool:
    return _event_identity_multiset(left_events) == _event_identity_multiset(
        right_events
    )


def _zero_check_passed_for_prohibit_flag(
    *,
    prohibit_scenario: bool,
    vehicle_count: int,
    event_count: int,
    reverse_adjacent_pair_count: int,
) -> bool | None:
    if not prohibit_scenario:
        return None
    if (
        vehicle_count == 0
        and event_count == 0
        and reverse_adjacent_pair_count == 0
    ):
        return True
    return False


def _finalize_counts(
    *,
    scenario_name: str,
    audit_mode: str,
    evaluated_vehicle_names: tuple[str, ...],
    topology: NetworkTopologyTable,
    prohibit_scenario: bool,
    vehicle_event_counts: dict,
    all_events: list,
    reverse_adjacent_pair_count: int,
) -> ImmediateUTurnAuditResult:
    vehicle_count = 0
    for _name, event_count in vehicle_event_counts.items():
        if event_count > 0:
            vehicle_count = vehicle_count + 1

    event_count = len(all_events)
    evaluated_count = len(evaluated_vehicle_names)
    if evaluated_count != len(vehicle_event_counts):
        raise ValueError(
            "evaluated_vehicle_names length does not match vehicle_event_counts."
        )
    for name in evaluated_vehicle_names:
        if name not in vehicle_event_counts:
            raise ValueError(
                f"evaluated_vehicle_names contains {name!r} missing from "
                "vehicle_event_counts."
            )

    zero_requirement_applied = bool(prohibit_scenario)
    zero_check_passed = _zero_check_passed_for_prohibit_flag(
        prohibit_scenario=prohibit_scenario,
        vehicle_count=vehicle_count,
        event_count=event_count,
        reverse_adjacent_pair_count=reverse_adjacent_pair_count,
    )

    return ImmediateUTurnAuditResult(
        scenario_name=scenario_name,
        audit_mode=audit_mode,
        evaluated_vehicle_count=evaluated_count,
        evaluated_vehicle_names=evaluated_vehicle_names,
        internal_node_count=len(topology.internal_node_names),
        internal_node_names=topology.internal_node_names,
        prohibit_scenario=prohibit_scenario,
        internal_immediate_u_turn_vehicle_count=vehicle_count,
        internal_immediate_u_turn_event_count=event_count,
        route_audit_identity_internal_reverse_adjacent_pair_count=(
            reverse_adjacent_pair_count
        ),
        zero_requirement_applied=zero_requirement_applied,
        zero_check_passed=zero_check_passed,
        world_csv_counts_agree=None,
        event_records=tuple(all_events),
    )


# ---------------------------------------------------------------------------
# Real-World audit
# ---------------------------------------------------------------------------

def audit_immediate_u_turn_from_real_world(
    world,
    *,
    scenario_name: str,
    internal_node_names,
    prohibit_scenario: bool,
    vehicle_names=None,
    topology: NetworkTopologyTable | None = None,
    link_endpoint_rows=None,
) -> ImmediateUTurnAuditResult:
    """
    Audit successful link entries on a finished real World.

    Uses Vehicle.traveled_route().links. Counts use topology. When
    prohibit_scenario is True, each topology hit at an internal node must also
    satisfy Node.is_immediate_u_turn(inlink, outlink) is True, and every
    adjacent pair that is not a topology U-turn must have
    is_immediate_u_turn False.

    Pass either topology=... or link_endpoint_rows=... . When topology is
    omitted, link_endpoint_rows are required for the CSV-comparable name table
    used in event records; object checks still use live Link/Node identity.
    """
    if world is None:
        raise ValueError("world must not be None.")
    if not isinstance(scenario_name, str) or scenario_name == "":
        raise ValueError("scenario_name must be a non-empty string.")

    if topology is None:
        if link_endpoint_rows is None:
            raise ValueError(
                "Pass topology=... or link_endpoint_rows=... for name tables."
            )
        topology = build_network_topology_table(
            link_endpoint_rows,
            internal_node_names,
        )
    else:
        if set(internal_node_names) != set(topology.internal_node_names):
            raise ValueError(
                "internal_node_names do not match topology.internal_node_names."
            )

    if vehicle_names is None:
        ordered_names = list(world.VEHICLES.keys())
    else:
        ordered_names = list(vehicle_names)

    vehicle_event_counts = {}
    all_events = []

    for vehicle_name in ordered_names:
        if vehicle_name not in world.VEHICLES:
            raise ValueError(
                f"Vehicle {vehicle_name!r} is not in world.VEHICLES."
            )
        vehicle = world.VEHICLES[vehicle_name]
        if vehicle.state != "end":
            raise ValueError(
                f"Vehicle {vehicle_name!r} is not finished. "
                f"state={vehicle.state!r}."
            )

        route, _timestamps = vehicle.traveled_route(
            include_arrival_time=False,
            include_departure_time=False,
        )
        route_links = list(route.links)
        if len(route_links) == 0:
            raise ValueError(
                f"Vehicle {vehicle_name!r}: traveled_route().links is empty."
            )

        events_for_vehicle = _audit_world_route_links(
            vehicle_name=vehicle_name,
            route_links=route_links,
            topology=topology,
            prohibit_scenario=prohibit_scenario,
        )
        vehicle_event_counts[vehicle_name] = len(events_for_vehicle)
        for event in events_for_vehicle:
            all_events.append(event)

    # Real-World event count is the formal event metric. The reverse-adjacent
    # pair field stores the same number so callers can read one schema.
    event_total = len(all_events)
    return _finalize_counts(
        scenario_name=scenario_name,
        audit_mode="real_world",
        evaluated_vehicle_names=tuple(ordered_names),
        topology=topology,
        prohibit_scenario=prohibit_scenario,
        vehicle_event_counts=vehicle_event_counts,
        all_events=all_events,
        reverse_adjacent_pair_count=event_total,
    )


def _audit_world_route_links(
    *,
    vehicle_name: str,
    route_links: list,
    topology: NetworkTopologyTable,
    prohibit_scenario: bool,
) -> list:
    events = []
    pair_index = 0
    index = 0
    while index + 1 < len(route_links):
        inlink = route_links[index]
        outlink = route_links[index + 1]
        if inlink is None or outlink is None:
            raise ValueError(
                f"Vehicle {vehicle_name!r}: route contains a None link "
                f"at pair_index={pair_index}."
            )
        if inlink.end_node is not outlink.start_node:
            raise ValueError(
                f"Vehicle {vehicle_name!r}: discontinuous Link objects "
                f"{getattr(inlink, 'name', inlink)!r} → "
                f"{getattr(outlink, 'name', outlink)!r}."
            )

        topology_hit = is_topology_immediate_u_turn_link_objects(
            inlink,
            outlink,
            topology.internal_node_names,
        )
        passage_node = inlink.end_node

        if prohibit_scenario:
            api_hit = passage_node.is_immediate_u_turn(inlink, outlink)
            if topology_hit and api_hit is not True:
                raise ValueError(
                    f"Vehicle {vehicle_name!r}: topology U-turn at node "
                    f"{passage_node.name!r} ({inlink.name!r} → {outlink.name!r}) "
                    "but Node.is_immediate_u_turn returned "
                    f"{api_hit!r}."
                )
            if (not topology_hit) and api_hit is True:
                raise ValueError(
                    f"Vehicle {vehicle_name!r}: Node.is_immediate_u_turn is True "
                    f"at node {passage_node.name!r} "
                    f"({inlink.name!r} → {outlink.name!r}) but topology "
                    "immediate U-turn is False."
                )
            if topology_hit and passage_node.prohibit_immediate_u_turn is not True:
                raise ValueError(
                    f"Vehicle {vehicle_name!r}: topology U-turn at node "
                    f"{passage_node.name!r} but "
                    "prohibit_immediate_u_turn is "
                    f"{passage_node.prohibit_immediate_u_turn!r}."
                )

        if topology_hit:
            if inlink.name not in topology.link_by_name:
                raise ValueError(
                    f"Vehicle {vehicle_name!r}: inlink name {inlink.name!r} "
                    "is missing from the topology table."
                )
            if outlink.name not in topology.link_by_name:
                raise ValueError(
                    f"Vehicle {vehicle_name!r}: outlink name {outlink.name!r} "
                    "is missing from the topology table."
                )
            events.append(
                ImmediateUTurnEventRecord(
                    vehicle_name=vehicle_name,
                    pair_index=pair_index,
                    passage_node_name=passage_node.name,
                    inlink_name=inlink.name,
                    outlink_name=outlink.name,
                )
            )

        pair_index = pair_index + 1
        index = index + 1

    return events


# ---------------------------------------------------------------------------
# Saved CSV audit
# ---------------------------------------------------------------------------

def parse_route_audit_identity_cell(cell: str, *, vehicle_name: str) -> list:
    """Parse one route_audit_identity CSV cell into a list of link-name strings."""
    if cell is None:
        raise ValueError(
            f"Vehicle {vehicle_name!r}: route_audit_identity cell is None."
        )
    if not isinstance(cell, str):
        raise ValueError(
            f"Vehicle {vehicle_name!r}: route_audit_identity must be a string. "
            f"got type {type(cell).__name__}."
        )
    if cell.strip() == "":
        raise ValueError(
            f"Vehicle {vehicle_name!r}: route_audit_identity cell is empty."
        )

    try:
        parsed = json.loads(cell)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Vehicle {vehicle_name!r}: route_audit_identity is not valid JSON. "
            f"detail={error}."
        ) from error

    if not isinstance(parsed, list):
        raise ValueError(
            f"Vehicle {vehicle_name!r}: route_audit_identity JSON must be a list. "
            f"got {type(parsed).__name__}."
        )
    if len(parsed) == 0:
        raise ValueError(
            f"Vehicle {vehicle_name!r}: route_audit_identity list is empty."
        )

    names = []
    item_index = 0
    for item in parsed:
        if not isinstance(item, str) or item == "":
            raise ValueError(
                f"Vehicle {vehicle_name!r}: route_audit_identity item "
                f"{item_index} is not a non-empty string: {item!r}."
            )
        names.append(item)
        item_index = item_index + 1
    return names


def audit_immediate_u_turn_from_waiting_time_vehicles_csv(
    csv_path,
    *,
    scenario_name: str,
    topology: NetworkTopologyTable,
    prohibit_scenario: bool,
    vehicle_name_column: str = "vehicle_name",
    route_audit_identity_column: str = "route_audit_identity",
) -> ImmediateUTurnAuditResult:
    """
    Audit route_audit_identity rows in network_wide_waiting_time_vehicles.csv.

    Does not write files. Unknown link names and discontinuous sequences stop
    the audit with ValueError. Legitimate re-visits of the same link name are
    allowed.
    """
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(f"Waiting-time vehicles CSV not found: {path}")

    vehicle_event_counts = {}
    all_events = []
    evaluated_vehicle_names_list = []

    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"CSV has no header: {path}")
        if vehicle_name_column not in reader.fieldnames:
            raise ValueError(
                f"CSV {path} is missing column {vehicle_name_column!r}."
            )
        if route_audit_identity_column not in reader.fieldnames:
            raise ValueError(
                f"CSV {path} is missing column {route_audit_identity_column!r}."
            )

        row_number = 1
        for row in reader:
            row_number = row_number + 1
            vehicle_name = row[vehicle_name_column]
            if vehicle_name is None or str(vehicle_name) == "":
                raise ValueError(
                    f"{path} row {row_number}: blank {vehicle_name_column}."
                )
            vehicle_name = str(vehicle_name)
            if vehicle_name in vehicle_event_counts:
                raise ValueError(
                    f"{path}: duplicate vehicle_name {vehicle_name!r}."
                )

            link_names = parse_route_audit_identity_cell(
                row[route_audit_identity_column],
                vehicle_name=vehicle_name,
            )
            event_count, events = count_internal_immediate_u_turns_on_link_name_sequence(
                vehicle_name,
                link_names,
                topology,
            )
            vehicle_event_counts[vehicle_name] = event_count
            for event in events:
                all_events.append(event)
            evaluated_vehicle_names_list.append(vehicle_name)

    if len(evaluated_vehicle_names_list) == 0:
        raise ValueError(f"CSV has no data rows: {path}")

    pair_total = len(all_events)
    result = _finalize_counts(
        scenario_name=scenario_name,
        audit_mode="saved_csv",
        evaluated_vehicle_names=tuple(evaluated_vehicle_names_list),
        topology=topology,
        prohibit_scenario=prohibit_scenario,
        vehicle_event_counts=vehicle_event_counts,
        all_events=all_events,
        reverse_adjacent_pair_count=pair_total,
    )
    return result


# ---------------------------------------------------------------------------
# Compare World and CSV results
# ---------------------------------------------------------------------------

def _comparison_zero_check_passed(
    world_result: ImmediateUTurnAuditResult,
    csv_result: ImmediateUTurnAuditResult,
) -> bool | None:
    """Prohibit zero requirement only. Does not use world_csv_counts_agree."""
    if not world_result.prohibit_scenario:
        return None
    if (
        world_result.zero_check_passed is True
        and csv_result.zero_check_passed is True
    ):
        return True
    return False


def compare_immediate_u_turn_world_and_csv_results(
    world_result: ImmediateUTurnAuditResult,
    csv_result: ImmediateUTurnAuditResult,
) -> ImmediateUTurnComparisonResult:
    """
    Compare World and CSV audit results.

    Data errors stop with ValueError. World/CSV mismatch is reported in
    world_csv_counts_agree. Prohibit zero requirement is separate in
    zero_check_passed.
    """
    if world_result.audit_mode != "real_world":
        raise ValueError(
            "world_result.audit_mode must be 'real_world'. "
            f"got {world_result.audit_mode!r}."
        )
    if csv_result.audit_mode != "saved_csv":
        raise ValueError(
            "csv_result.audit_mode must be 'saved_csv'. "
            f"got {csv_result.audit_mode!r}."
        )
    if world_result.scenario_name != csv_result.scenario_name:
        raise ValueError(
            "scenario_name mismatch: "
            f"world={world_result.scenario_name!r} "
            f"csv={csv_result.scenario_name!r}."
        )
    if world_result.prohibit_scenario != csv_result.prohibit_scenario:
        raise ValueError(
            "prohibit_scenario mismatch: "
            f"world={world_result.prohibit_scenario!r} "
            f"csv={csv_result.prohibit_scenario!r}."
        )

    vehicle_counts_agree = (
        world_result.internal_immediate_u_turn_vehicle_count
        == csv_result.internal_immediate_u_turn_vehicle_count
    )
    event_counts_agree = (
        world_result.internal_immediate_u_turn_event_count
        == csv_result.internal_immediate_u_turn_event_count
        == world_result.route_audit_identity_internal_reverse_adjacent_pair_count
        == csv_result.route_audit_identity_internal_reverse_adjacent_pair_count
    )

    evaluated_vehicle_count_agree = (
        world_result.evaluated_vehicle_count
        == csv_result.evaluated_vehicle_count
    )
    evaluated_vehicle_names_agree = (
        frozenset(world_result.evaluated_vehicle_names)
        == frozenset(csv_result.evaluated_vehicle_names)
    )
    internal_node_count_agree = (
        world_result.internal_node_count == csv_result.internal_node_count
    )
    internal_node_names_agree = (
        world_result.internal_node_names == csv_result.internal_node_names
    )
    reverse_pair_counts_agree = (
        world_result.route_audit_identity_internal_reverse_adjacent_pair_count
        == csv_result.route_audit_identity_internal_reverse_adjacent_pair_count
    )
    event_records_agree = _event_identity_multisets_agree(
        world_result.event_records,
        csv_result.event_records,
    )

    world_csv_counts_agree = (
        evaluated_vehicle_count_agree
        and evaluated_vehicle_names_agree
        and internal_node_count_agree
        and internal_node_names_agree
        and vehicle_counts_agree
        and event_counts_agree
        and reverse_pair_counts_agree
        and event_records_agree
    )

    zero_check_passed = _comparison_zero_check_passed(world_result, csv_result)

    return ImmediateUTurnComparisonResult(
        scenario_name=world_result.scenario_name,
        world_result=world_result,
        csv_result=csv_result,
        vehicle_counts_agree=vehicle_counts_agree,
        event_counts_agree=event_counts_agree,
        world_csv_counts_agree=world_csv_counts_agree,
        zero_check_passed=zero_check_passed,
    )


def build_combined_immediate_u_turn_audit_result(
    comparison: ImmediateUTurnComparisonResult,
) -> ImmediateUTurnAuditResult:
    """
    Build one combined result after World and CSV audits agree.

    Raises ValueError when counts disagree.
    """
    if comparison.world_csv_counts_agree is not True:
        world = comparison.world_result
        csv_result = comparison.csv_result
        raise ValueError(
            "World and CSV immediate U-turn counts disagree. "
            f"world vehicles={world.internal_immediate_u_turn_vehicle_count} "
            f"events={world.internal_immediate_u_turn_event_count}; "
            f"csv vehicles={csv_result.internal_immediate_u_turn_vehicle_count} "
            "pairs="
            f"{csv_result.route_audit_identity_internal_reverse_adjacent_pair_count}."
        )

    world = comparison.world_result
    csv_result = comparison.csv_result
    prohibit_scenario = world.prohibit_scenario

    return ImmediateUTurnAuditResult(
        scenario_name=comparison.scenario_name,
        audit_mode="combined",
        evaluated_vehicle_count=world.evaluated_vehicle_count,
        evaluated_vehicle_names=world.evaluated_vehicle_names,
        internal_node_count=world.internal_node_count,
        internal_node_names=world.internal_node_names,
        prohibit_scenario=prohibit_scenario,
        internal_immediate_u_turn_vehicle_count=(
            world.internal_immediate_u_turn_vehicle_count
        ),
        internal_immediate_u_turn_event_count=(
            world.internal_immediate_u_turn_event_count
        ),
        route_audit_identity_internal_reverse_adjacent_pair_count=(
            csv_result.route_audit_identity_internal_reverse_adjacent_pair_count
        ),
        zero_requirement_applied=prohibit_scenario,
        zero_check_passed=comparison.zero_check_passed,
        world_csv_counts_agree=True,
        event_records=world.event_records,
    )
