"""
Tests for research_scripts/audit_immediate_u_turn_common.py.

Synthetic U-turn routes in some cases are audit inputs only. They are not
claims about production allowing prohibited transfers.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pytest

from uxsim import World
from uxsim.uxsim import Link

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "research_scripts"))

import audit_immediate_u_turn_common as audit  # noqa: E402


SCENARIO = "test_immediate_u_turn_audit"
INTERNAL_B = frozenset({"B"})


def _link_kwargs():
    return {
        "length": 100.0,
        "free_flow_speed": 20.0,
        "jam_density": 0.2,
        "number_of_lanes": 1,
    }


def _abc_topology_rows():
    return [
        ("A_to_B", "A", "B"),
        ("B_to_A", "B", "A"),
        ("B_to_A_alt", "B", "A"),
        ("B_to_C", "B", "C"),
        ("B_loop", "B", "B"),
    ]


def _topology():
    return audit.build_network_topology_table(_abc_topology_rows(), INTERNAL_B)


def _new_world(name):
    return World(
        name=name,
        deltan=1,
        tmax=80,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )


def _build_abc_world(*, prohibit_b: bool):
    world = _new_world("abc_audit")
    world.addNode("A", 0.0, 0.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=prohibit_b)
    world.addNode("C", 2.0, 0.0)
    kwargs = _link_kwargs()
    links = {
        "a_to_b": world.addLink("A_to_B", "A", "B", **kwargs),
        "b_to_a": world.addLink("B_to_A", "B", "A", **kwargs),
        "b_to_a_alt": world.addLink("B_to_A_alt", "B", "A", **kwargs),
        "b_to_c": world.addLink("B_to_C", "B", "C", **kwargs),
        "b_loop": world.addLink("B_loop", "B", "B", **kwargs),
    }
    return world, links


def _write_vehicles_csv(path: Path, rows: list[dict]) -> None:
    fieldnames = ["vehicle_name", "route_audit_identity"]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def _set_synthetic_finished_route(vehicle, link_in: Link, link_out: Link) -> None:
    """
    End-state vehicle whose traveled_route is link_in then link_out.

    This is an audit-input fixture, not a production traffic outcome.
    """
    vehicle.state = "end"
    vehicle.link = None
    vehicle.link_old = link_out
    vehicle.log_t_link = [
        [0, "home"],
        [0, link_in],
        [1, link_out],
        [2, "end"],
    ]


def _make_audit_result_for_compare(
    *,
    audit_mode: str,
    evaluated_vehicle_names: tuple[str, ...],
    internal_node_names: frozenset[str],
    prohibit_scenario: bool,
    event_records: tuple[audit.ImmediateUTurnEventRecord, ...] = (),
) -> audit.ImmediateUTurnAuditResult:
    """Constructed result for World/CSV compare mismatch tests only."""
    u_turn_vehicles = len({event.vehicle_name for event in event_records})
    event_count = len(event_records)
    zero_check = audit._zero_check_passed_for_prohibit_flag(
        prohibit_scenario=prohibit_scenario,
        vehicle_count=u_turn_vehicles,
        event_count=event_count,
        reverse_adjacent_pair_count=event_count,
    )
    return audit.ImmediateUTurnAuditResult(
        scenario_name=SCENARIO,
        audit_mode=audit_mode,
        evaluated_vehicle_count=len(evaluated_vehicle_names),
        evaluated_vehicle_names=evaluated_vehicle_names,
        internal_node_count=len(internal_node_names),
        internal_node_names=internal_node_names,
        prohibit_scenario=prohibit_scenario,
        internal_immediate_u_turn_vehicle_count=u_turn_vehicles,
        internal_immediate_u_turn_event_count=event_count,
        route_audit_identity_internal_reverse_adjacent_pair_count=event_count,
        zero_requirement_applied=bool(prohibit_scenario),
        zero_check_passed=zero_check,
        world_csv_counts_agree=None,
        event_records=event_records,
    )


def _audit_csv(tmp_path: Path, link_names: list[str], *, prohibit: bool) -> audit.ImmediateUTurnAuditResult:
    csv_path = tmp_path / "vehicles.csv"
    _write_vehicles_csv(
        csv_path,
        [
            {
                "vehicle_name": "veh_csv",
                "route_audit_identity": json.dumps(link_names),
            }
        ],
    )
    return audit.audit_immediate_u_turn_from_waiting_time_vehicles_csv(
        csv_path,
        scenario_name=SCENARIO,
        topology=_topology(),
        prohibit_scenario=prohibit,
    )


# ---------------------------------------------------------------------------
# 1 Prohibit scenario, zero U-turns (normal World + CSV path)
# ---------------------------------------------------------------------------

def test_prohibit_scenario_zero_u_turn_world_csv_and_combined(tmp_path):
    world, links = _build_abc_world(prohibit_b=True)
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_legal",
        route_pref={links["b_to_a"]: 0.1, links["b_to_c"]: 100.0},
    )
    world.exec_simulation()
    assert vehicle.state == "end"

    topology = _topology()
    world_result = audit.audit_immediate_u_turn_from_real_world(
        world,
        scenario_name=SCENARIO,
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
        topology=topology,
        vehicle_names=["veh_legal"],
    )
    assert world_result.internal_immediate_u_turn_vehicle_count == 0
    assert world_result.internal_immediate_u_turn_event_count == 0
    assert world_result.route_audit_identity_internal_reverse_adjacent_pair_count == 0
    assert world_result.zero_requirement_applied is True
    assert world_result.zero_check_passed is True

    csv_path = tmp_path / "vehicles.csv"
    route, _timestamps = vehicle.traveled_route(
        include_arrival_time=False,
        include_departure_time=False,
    )
    route_names = [link.name for link in route.links]
    _write_vehicles_csv(
        csv_path,
        [
            {
                "vehicle_name": "veh_legal",
                "route_audit_identity": json.dumps(route_names),
            }
        ],
    )
    csv_result = audit.audit_immediate_u_turn_from_waiting_time_vehicles_csv(
        csv_path,
        scenario_name=SCENARIO,
        topology=topology,
        prohibit_scenario=True,
    )
    assert csv_result.zero_check_passed is True

    comparison = audit.compare_immediate_u_turn_world_and_csv_results(
        world_result,
        csv_result,
    )
    assert comparison.world_csv_counts_agree is True
    assert comparison.zero_check_passed is True

    combined = audit.build_combined_immediate_u_turn_audit_result(comparison)
    assert combined.audit_mode == "combined"
    assert combined.world_csv_counts_agree is True
    assert combined.zero_check_passed is True


# ---------------------------------------------------------------------------
# 2 Prohibit scenario, U-turn detected (synthetic audit input)
# ---------------------------------------------------------------------------

def test_prohibit_scenario_detects_u_turn_world_and_csv(tmp_path):
    world, links = _build_abc_world(prohibit_b=True)
    vehicle = world.addVehicle("A", "C", 0, name="veh_uturn")
    _set_synthetic_finished_route(vehicle, links["a_to_b"], links["b_to_a"])

    world_result = audit.audit_immediate_u_turn_from_real_world(
        world,
        scenario_name=SCENARIO,
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
        topology=_topology(),
        vehicle_names=["veh_uturn"],
    )
    assert world_result.internal_immediate_u_turn_vehicle_count == 1
    assert world_result.internal_immediate_u_turn_event_count == 1
    assert world_result.route_audit_identity_internal_reverse_adjacent_pair_count == 1
    assert world_result.zero_check_passed is False

    csv_result = _audit_csv(tmp_path, ["A_to_B", "B_to_A"], prohibit=True)
    assert csv_result.internal_immediate_u_turn_vehicle_count == 1
    assert csv_result.internal_immediate_u_turn_event_count == 1
    assert csv_result.route_audit_identity_internal_reverse_adjacent_pair_count == 1
    assert csv_result.zero_check_passed is False


# ---------------------------------------------------------------------------
# 3 Non-prohibit scenario (counts must not be forced to zero)
# ---------------------------------------------------------------------------

def test_non_prohibit_scenario_counts_u_turn_world_and_csv(tmp_path):
    world, links = _build_abc_world(prohibit_b=False)
    vehicle = world.addVehicle("A", "A", 0, name="veh_uturn_open")
    _set_synthetic_finished_route(vehicle, links["a_to_b"], links["b_to_a"])

    world_result = audit.audit_immediate_u_turn_from_real_world(
        world,
        scenario_name=SCENARIO,
        internal_node_names=INTERNAL_B,
        prohibit_scenario=False,
        topology=_topology(),
        vehicle_names=["veh_uturn_open"],
    )
    assert world_result.internal_immediate_u_turn_vehicle_count == 1
    assert world_result.internal_immediate_u_turn_event_count == 1
    assert world_result.zero_requirement_applied is False
    assert world_result.zero_check_passed is None

    csv_result = _audit_csv(tmp_path, ["A_to_B", "B_to_A"], prohibit=False)
    assert csv_result.internal_immediate_u_turn_vehicle_count == 1
    assert csv_result.internal_immediate_u_turn_event_count == 1
    assert csv_result.zero_requirement_applied is False
    assert csv_result.zero_check_passed is None


# ---------------------------------------------------------------------------
# 4–6 World/CSV compare mismatches (constructed results)
# ---------------------------------------------------------------------------

def test_compare_rejects_same_count_different_vehicle_name_sets():
    world_result = _make_audit_result_for_compare(
        audit_mode="real_world",
        evaluated_vehicle_names=("veh_world",),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=False,
    )
    csv_result = _make_audit_result_for_compare(
        audit_mode="saved_csv",
        evaluated_vehicle_names=("veh_csv",),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=False,
    )
    comparison = audit.compare_immediate_u_turn_world_and_csv_results(
        world_result,
        csv_result,
    )
    assert comparison.world_csv_counts_agree is False
    assert comparison.zero_check_passed is None

    with pytest.raises(ValueError, match="disagree"):
        audit.build_combined_immediate_u_turn_audit_result(comparison)


def test_compare_rejects_same_internal_node_count_different_node_sets():
    world_result = _make_audit_result_for_compare(
        audit_mode="real_world",
        evaluated_vehicle_names=("veh",),
        internal_node_names=frozenset({"B"}),
        prohibit_scenario=False,
    )
    csv_result = _make_audit_result_for_compare(
        audit_mode="saved_csv",
        evaluated_vehicle_names=("veh",),
        internal_node_names=frozenset({"B_alias"}),
        prohibit_scenario=False,
    )
    comparison = audit.compare_immediate_u_turn_world_and_csv_results(
        world_result,
        csv_result,
    )
    assert world_result.internal_node_count == csv_result.internal_node_count == 1
    assert comparison.world_csv_counts_agree is False


def test_compare_rejects_matching_totals_different_event_multiset():
    shared = audit.ImmediateUTurnEventRecord(
        vehicle_name="veh",
        pair_index=0,
        passage_node_name="B",
        inlink_name="A_to_B",
        outlink_name="B_to_A",
    )
    alt_out = audit.ImmediateUTurnEventRecord(
        vehicle_name="veh",
        pair_index=0,
        passage_node_name="B",
        inlink_name="A_to_B",
        outlink_name="B_to_A_alt",
    )
    world_result = _make_audit_result_for_compare(
        audit_mode="real_world",
        evaluated_vehicle_names=("veh",),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=False,
        event_records=(shared,),
    )
    csv_result = _make_audit_result_for_compare(
        audit_mode="saved_csv",
        evaluated_vehicle_names=("veh",),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=False,
        event_records=(alt_out,),
    )
    comparison = audit.compare_immediate_u_turn_world_and_csv_results(
        world_result,
        csv_result,
    )
    assert world_result.internal_immediate_u_turn_vehicle_count == 1
    assert csv_result.internal_immediate_u_turn_vehicle_count == 1
    assert world_result.internal_immediate_u_turn_event_count == 1
    assert comparison.world_csv_counts_agree is False


def test_compare_rejects_different_evaluated_vehicle_counts():
    world_result = _make_audit_result_for_compare(
        audit_mode="real_world",
        evaluated_vehicle_names=("veh_alpha", "veh_beta"),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
    )
    csv_result = _make_audit_result_for_compare(
        audit_mode="saved_csv",
        evaluated_vehicle_names=("veh_alpha",),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
    )
    assert world_result.evaluated_vehicle_count == 2
    assert csv_result.evaluated_vehicle_count == 1
    assert world_result.internal_immediate_u_turn_vehicle_count == 0
    assert csv_result.internal_immediate_u_turn_vehicle_count == 0
    assert world_result.internal_immediate_u_turn_event_count == 0
    assert csv_result.internal_immediate_u_turn_event_count == 0

    comparison = audit.compare_immediate_u_turn_world_and_csv_results(
        world_result,
        csv_result,
    )
    assert comparison.world_csv_counts_agree is False

    with pytest.raises(ValueError, match="disagree"):
        audit.build_combined_immediate_u_turn_audit_result(comparison)


def test_compare_keeps_zero_check_separate_from_world_csv_mismatch():
    world_result = _make_audit_result_for_compare(
        audit_mode="real_world",
        evaluated_vehicle_names=("veh_world_a", "veh_world_b"),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
    )
    csv_result = _make_audit_result_for_compare(
        audit_mode="saved_csv",
        evaluated_vehicle_names=("veh_csv_a", "veh_csv_b"),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
    )
    assert world_result.evaluated_vehicle_count == csv_result.evaluated_vehicle_count == 2
    assert world_result.internal_node_names == csv_result.internal_node_names == INTERNAL_B
    assert world_result.internal_immediate_u_turn_vehicle_count == 0
    assert csv_result.internal_immediate_u_turn_vehicle_count == 0
    assert world_result.internal_immediate_u_turn_event_count == 0
    assert csv_result.internal_immediate_u_turn_event_count == 0
    assert world_result.zero_check_passed is True
    assert csv_result.zero_check_passed is True

    comparison = audit.compare_immediate_u_turn_world_and_csv_results(
        world_result,
        csv_result,
    )
    assert comparison.zero_check_passed is True
    assert comparison.world_csv_counts_agree is False

    with pytest.raises(ValueError, match="disagree"):
        audit.build_combined_immediate_u_turn_audit_result(comparison)


# ---------------------------------------------------------------------------
# 7 prohibit_scenario mismatch stops compare
# ---------------------------------------------------------------------------

def test_compare_raises_when_prohibit_scenario_differs():
    world_result = _make_audit_result_for_compare(
        audit_mode="real_world",
        evaluated_vehicle_names=("veh",),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
    )
    csv_result = _make_audit_result_for_compare(
        audit_mode="saved_csv",
        evaluated_vehicle_names=("veh",),
        internal_node_names=INTERNAL_B,
        prohibit_scenario=False,
    )
    with pytest.raises(ValueError, match="prohibit_scenario mismatch"):
        audit.compare_immediate_u_turn_world_and_csv_results(
            world_result,
            csv_result,
        )


# ---------------------------------------------------------------------------
# 8 Self-loop is not an immediate U-turn
# ---------------------------------------------------------------------------

def test_self_loop_is_not_counted_as_immediate_u_turn(tmp_path):
    world, links = _build_abc_world(prohibit_b=True)
    vehicle = world.addVehicle("A", "C", 0, name="veh_loop")
    _set_synthetic_finished_route(vehicle, links["a_to_b"], links["b_loop"])

    world_result = audit.audit_immediate_u_turn_from_real_world(
        world,
        scenario_name=SCENARIO,
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
        topology=_topology(),
        vehicle_names=["veh_loop"],
    )
    assert world_result.internal_immediate_u_turn_event_count == 0

    csv_result = _audit_csv(tmp_path, ["A_to_B", "B_loop"], prohibit=True)
    assert csv_result.internal_immediate_u_turn_event_count == 0


# ---------------------------------------------------------------------------
# 9 Parallel reverse links (topology by endpoints, not name pattern)
# ---------------------------------------------------------------------------

def test_parallel_reverse_links_both_detected_as_u_turn(tmp_path):
    topology = _topology()
    for outlink_name in ("B_to_A", "B_to_A_alt"):
        event_count, events = (
            audit.count_internal_immediate_u_turns_on_link_name_sequence(
                "veh",
                ["A_to_B", outlink_name],
                topology,
            )
        )
        assert event_count == 1
        assert len(events) == 1
        assert events[0].outlink_name == outlink_name

    primary_dir = tmp_path / "primary"
    alt_dir = tmp_path / "alt"
    primary_dir.mkdir()
    alt_dir.mkdir()
    csv_primary = _audit_csv(primary_dir, ["A_to_B", "B_to_A"], prohibit=False)
    csv_alt = _audit_csv(alt_dir, ["A_to_B", "B_to_A_alt"], prohibit=False)
    assert csv_primary.internal_immediate_u_turn_event_count == 1
    assert csv_alt.internal_immediate_u_turn_event_count == 1


# ---------------------------------------------------------------------------
# 10 CSV / topology input errors (existing ValueError contracts)
# ---------------------------------------------------------------------------

def test_csv_audit_unknown_link_raises(tmp_path):
    with pytest.raises(ValueError, match="unknown link name"):
        _audit_csv(tmp_path, ["A_to_B", "NO_SUCH_LINK"], prohibit=False)


def test_topology_duplicate_link_definition_raises():
    rows = [
        ("A_to_B", "A", "B"),
        ("A_to_B", "A", "B"),
    ]
    with pytest.raises(ValueError, match="Duplicate link definition"):
        audit.build_network_topology_table(rows, INTERNAL_B)


def test_csv_audit_discontinuous_link_sequence_raises(tmp_path):
    with pytest.raises(ValueError, match="discontinuous link pair"):
        _audit_csv(tmp_path, ["A_to_B", "A_to_B"], prohibit=False)


def test_parse_route_audit_identity_invalid_json_raises():
    with pytest.raises(ValueError, match="not valid JSON"):
        audit.parse_route_audit_identity_cell("{not json", vehicle_name="veh")


def test_csv_audit_duplicate_vehicle_name_raises(tmp_path):
    csv_path = tmp_path / "dup_veh.csv"
    _write_vehicles_csv(
        csv_path,
        [
            {
                "vehicle_name": "dup",
                "route_audit_identity": json.dumps(["A_to_B", "B_to_C"]),
            },
            {
                "vehicle_name": "dup",
                "route_audit_identity": json.dumps(["A_to_B", "B_to_C"]),
            },
        ],
    )
    with pytest.raises(ValueError, match="duplicate vehicle_name"):
        audit.audit_immediate_u_turn_from_waiting_time_vehicles_csv(
            csv_path,
            scenario_name=SCENARIO,
            topology=_topology(),
            prohibit_scenario=False,
        )