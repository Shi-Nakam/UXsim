"""
Small-scale checks for the 2,000-vehicle FCFS prohibit runner audit output path.

Uses runner helper functions with TRIAL_OUTPUT_DIR redirected to tmp_path.
Does not run the full 2,000-vehicle simulation or the inline formal manifest
builder inside _run_fcfs_clearance_1_common_seed_rng.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from uxsim import World
from uxsim.uxsim import Link

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "research_scripts"))

import audit_immediate_u_turn_common as audit  # noqa: E402
import run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn as runner  # noqa: E402


INTERNAL_B = frozenset({"B"})


def _link_kwargs():
    return {
        "length": 100.0,
        "free_flow_speed": 20.0,
        "jam_density": 0.2,
        "number_of_lanes": 1,
    }


def _abc_topology():
    rows = [
        ("A_to_B", "A", "B"),
        ("B_to_A", "B", "A"),
        ("B_to_C", "B", "C"),
    ]
    return audit.build_network_topology_table(rows, INTERNAL_B)


def _build_abc_world():
    world = World(
        name="fcfs_2000_audit_output_abc",
        deltan=1,
        tmax=80,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    world.addNode("A", 0.0, 0.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    kwargs = _link_kwargs()
    links = {
        "a_to_b": world.addLink("A_to_B", "A", "B", **kwargs),
        "b_to_a": world.addLink("B_to_A", "B", "A", **kwargs),
        "b_to_c": world.addLink("B_to_C", "B", "C", **kwargs),
    }
    return world, links


def _set_synthetic_finished_route(vehicle, link_in: Link, link_out: Link) -> None:
    """Audit-input fixture only. Not a production traffic claim."""
    vehicle.state = "end"
    vehicle.link = None
    vehicle.link_old = link_out
    vehicle.log_t_link = [
        [0, "home"],
        [0, link_in],
        [1, link_out],
        [2, "end"],
    ]


def _audit_world(world, vehicle_names, topology):
    return audit.audit_immediate_u_turn_from_real_world(
        world,
        scenario_name=runner.SCENARIO_NAME,
        internal_node_names=INTERNAL_B,
        prohibit_scenario=True,
        topology=topology,
        vehicle_names=vehicle_names,
    )


def _write_vehicles_csv(output_dir: Path, rows: list[dict]) -> Path:
    path = output_dir / runner.VEHICLES_CSV_NAME
    runner._write_csv(
        path,
        ["vehicle_name", "route_audit_identity"],
        rows,
    )
    return path


def _manifest_audit_fields(combined, audit_sha256: str) -> dict:
    """
    Audit-related values that the runner records on manifest.json.

    This is not a copy of the full inline manifest builder.
    """
    return {
        "immediate_u_turn_audit_json_name": runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME,
        "immediate_u_turn_audit_sha256": audit_sha256,
        "internal_immediate_u_turn_vehicle_count": (
            combined.internal_immediate_u_turn_vehicle_count
        ),
        "internal_immediate_u_turn_event_count": (
            combined.internal_immediate_u_turn_event_count
        ),
        "route_audit_identity_internal_reverse_adjacent_pair_count": (
            combined.route_audit_identity_internal_reverse_adjacent_pair_count
        ),
        "zero_check_passed": combined.zero_check_passed,
        "world_csv_counts_agree": combined.world_csv_counts_agree,
    }


@pytest.fixture
def trial_output_dir(tmp_path, monkeypatch):
    """Redirect the runner formal output path to a temporary directory."""
    monkeypatch.setattr(runner, "TRIAL_OUTPUT_DIR", tmp_path)
    return tmp_path


# ---------------------------------------------------------------------------
# Happy path: audit JSON, SHA-256, manifest audit fields
# ---------------------------------------------------------------------------

def test_audit_json_sha_and_manifest_audit_fields(trial_output_dir):
    world, links = _build_abc_world()
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_legal",
        route_pref={links["b_to_a"]: 0.1, links["b_to_c"]: 100.0},
    )
    world.exec_simulation()
    assert vehicle.state == "end"

    topology = _abc_topology()
    world_result = _audit_world(world, ["veh_legal"], topology)
    runner.require_zero_internal_immediate_u_turns(world_result, label="World")

    route, _timestamps = vehicle.traveled_route(
        include_arrival_time=False,
        include_departure_time=False,
    )
    route_names = [link.name for link in route.links]
    _write_vehicles_csv(
        trial_output_dir,
        [
            {
                "vehicle_name": "veh_legal",
                "route_audit_identity": json.dumps(route_names),
            }
        ],
    )

    csv_result, comparison, combined = (
        runner.run_immediate_u_turn_csv_compare_and_combined(
            world_result,
            topology=topology,
        )
    )
    assert comparison.world_csv_counts_agree is True
    assert comparison.zero_check_passed is True
    assert combined.internal_immediate_u_turn_vehicle_count == 0
    assert combined.internal_immediate_u_turn_event_count == 0
    assert combined.route_audit_identity_internal_reverse_adjacent_pair_count == 0
    assert combined.zero_check_passed is True
    assert combined.world_csv_counts_agree is True

    payload = runner.build_immediate_u_turn_audit_payload(
        world_result,
        csv_result,
        comparison,
        combined,
    )
    audit_path = trial_output_dir / runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME
    runner._write_json(audit_path, payload)
    digest = runner._sha256_file(audit_path)

    loaded = json.loads(audit_path.read_text(encoding="utf-8"))
    assert loaded["scenario_name"] == runner.SCENARIO_NAME
    assert loaded["immediate_u_turn_audit_json_name"] == (
        runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME
    )
    assert loaded["combined_result"]["zero_check_passed"] is True
    assert loaded["combined_result"]["world_csv_counts_agree"] is True
    assert loaded["combined_result"]["internal_immediate_u_turn_vehicle_count"] == 0
    assert loaded["combined_result"]["internal_immediate_u_turn_event_count"] == 0
    assert (
        loaded["combined_result"][
            "route_audit_identity_internal_reverse_adjacent_pair_count"
        ]
        == 0
    )
    assert digest == runner._sha256_file(audit_path)

    manifest_fields = _manifest_audit_fields(combined, digest)
    assert manifest_fields["immediate_u_turn_audit_json_name"] == (
        runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME
    )
    assert manifest_fields["immediate_u_turn_audit_sha256"] == digest
    assert manifest_fields["internal_immediate_u_turn_vehicle_count"] == 0
    assert manifest_fields["internal_immediate_u_turn_event_count"] == 0
    assert (
        manifest_fields["route_audit_identity_internal_reverse_adjacent_pair_count"]
        == 0
    )
    assert manifest_fields["zero_check_passed"] is True
    assert manifest_fields["world_csv_counts_agree"] is True

    assert not (trial_output_dir / runner.MANIFEST_JSON_NAME).exists()
    assert not (trial_output_dir / runner.RUN_SUMMARY_TXT_NAME).exists()


# ---------------------------------------------------------------------------
# Failure cases
# ---------------------------------------------------------------------------

def test_world_u_turn_stops_before_output_directory(tmp_path, monkeypatch):
    monkeypatch.setattr(runner, "TRIAL_OUTPUT_DIR", tmp_path)
    assert not tmp_path.exists() or not any(tmp_path.iterdir())

    world, links = _build_abc_world()
    vehicle = world.addVehicle("A", "C", 0, name="veh_uturn")
    _set_synthetic_finished_route(vehicle, links["a_to_b"], links["b_to_a"])

    world_result = _audit_world(world, ["veh_uturn"], _abc_topology())
    with pytest.raises(RuntimeError, match="World immediate U-turn audit failed"):
        runner.require_zero_internal_immediate_u_turns(world_result, label="World")

    assert not (tmp_path / runner.MANIFEST_JSON_NAME).exists()
    assert not (tmp_path / runner.RUN_SUMMARY_TXT_NAME).exists()
    assert not (tmp_path / runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME).exists()
    # Output directory must not be created on World failure (runner contract).
    assert not tmp_path.exists() or not any(tmp_path.iterdir())


def test_csv_u_turn_stops_without_manifest_or_run_summary(trial_output_dir):
    world, links = _build_abc_world()
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_legal",
        route_pref={links["b_to_a"]: 0.1, links["b_to_c"]: 100.0},
    )
    world.exec_simulation()
    assert vehicle.state == "end"

    topology = _abc_topology()
    world_result = _audit_world(world, ["veh_legal"], topology)
    runner.require_zero_internal_immediate_u_turns(world_result, label="World")

    # Intentional bad CSV route for audit failure. Not a production outcome.
    _write_vehicles_csv(
        trial_output_dir,
        [
            {
                "vehicle_name": "veh_legal",
                "route_audit_identity": json.dumps(["A_to_B", "B_to_A"]),
            }
        ],
    )
    assert (trial_output_dir / runner.VEHICLES_CSV_NAME).is_file()

    with pytest.raises(RuntimeError, match="CSV immediate U-turn audit failed"):
        runner.run_immediate_u_turn_csv_compare_and_combined(
            world_result,
            topology=topology,
        )

    assert (trial_output_dir / runner.VEHICLES_CSV_NAME).is_file()
    assert not (trial_output_dir / runner.MANIFEST_JSON_NAME).exists()
    assert not (trial_output_dir / runner.RUN_SUMMARY_TXT_NAME).exists()
    assert not (trial_output_dir / runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME).exists()


def test_world_csv_vehicle_set_mismatch_is_not_formal_success(trial_output_dir):
    world, links = _build_abc_world()
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_world",
        route_pref={links["b_to_a"]: 0.1, links["b_to_c"]: 100.0},
    )
    world.exec_simulation()
    assert vehicle.state == "end"

    topology = _abc_topology()
    world_result = _audit_world(world, ["veh_world"], topology)
    runner.require_zero_internal_immediate_u_turns(world_result, label="World")

    _write_vehicles_csv(
        trial_output_dir,
        [
            {
                "vehicle_name": "veh_csv_only",
                "route_audit_identity": json.dumps(["A_to_B", "B_to_C"]),
            }
        ],
    )

    with pytest.raises(RuntimeError, match="evaluated vehicle name set"):
        runner.run_immediate_u_turn_csv_compare_and_combined(
            world_result,
            topology=topology,
        )

    assert not (trial_output_dir / runner.MANIFEST_JSON_NAME).exists()
    assert not (trial_output_dir / runner.RUN_SUMMARY_TXT_NAME).exists()
    assert not (trial_output_dir / runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME).exists()


def test_write_json_and_csv_refuse_overwrite(tmp_path):
    json_path = tmp_path / "sample.json"
    csv_path = tmp_path / "sample.csv"
    runner._write_json(json_path, {"value": 1})
    runner._write_csv(csv_path, ["col"], [{"col": "a"}])

    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        runner._write_json(json_path, {"value": 2})
    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        runner._write_csv(csv_path, ["col"], [{"col": "b"}])

    assert json.loads(json_path.read_text(encoding="utf-8"))["value"] == 1


def test_refuse_existing_output_directory(tmp_path, monkeypatch):
    monkeypatch.setattr(runner, "TRIAL_OUTPUT_DIR", tmp_path)
    tmp_path.mkdir(parents=True, exist_ok=True)
    marker = tmp_path / "marker.txt"
    marker.write_text("keep\n", encoding="utf-8")

    with pytest.raises(RuntimeError, match="Output directory already exists"):
        runner._refuse_existing_output_directory()

    assert marker.is_file()
    assert marker.read_text(encoding="utf-8") == "keep\n"


def test_changed_audit_json_changes_sha256(trial_output_dir):
    world, links = _build_abc_world()
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_legal",
        route_pref={links["b_to_a"]: 0.1, links["b_to_c"]: 100.0},
    )
    world.exec_simulation()
    assert vehicle.state == "end"

    topology = _abc_topology()
    world_result = _audit_world(world, ["veh_legal"], topology)
    route, _timestamps = vehicle.traveled_route(
        include_arrival_time=False,
        include_departure_time=False,
    )
    route_names = [link.name for link in route.links]
    _write_vehicles_csv(
        trial_output_dir,
        [
            {
                "vehicle_name": "veh_legal",
                "route_audit_identity": json.dumps(route_names),
            }
        ],
    )
    csv_result, comparison, combined = (
        runner.run_immediate_u_turn_csv_compare_and_combined(
            world_result,
            topology=topology,
        )
    )
    payload = runner.build_immediate_u_turn_audit_payload(
        world_result,
        csv_result,
        comparison,
        combined,
    )
    audit_path = trial_output_dir / runner.IMMEDIATE_U_TURN_AUDIT_JSON_NAME
    runner._write_json(audit_path, payload)
    original_digest = runner._sha256_file(audit_path)

    # Test-side tamper check only. The runner does not re-hash after write.
    tampered = json.loads(audit_path.read_text(encoding="utf-8"))
    tampered["combined_result"]["internal_immediate_u_turn_vehicle_count"] = 1
    audit_path.write_text(
        json.dumps(tampered, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    changed_digest = runner._sha256_file(audit_path)
    assert changed_digest != original_digest
