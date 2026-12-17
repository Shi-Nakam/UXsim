"""
Link-history completeness for immediate U-turn formal audit.

These tests check that successful physical link entries are kept, in order, in:
- an independent observer of production record_successful_physical_link_entry
- Vehicle.log_t_link
- Vehicle.traveled_route().links
- route_audit_identity from evaluate_network_wide_waiting_time

They do not mock Node transfer. They do not copy the expected sequence from
traveled_route. They do not claim full coverage of FCFS / TVT-MP / signalized
prohibition logic (see tests/test_immediate_u_turn_integration.py).
"""

from __future__ import annotations

from uxsim import World
from uxsim.network_wide_waiting_time_evaluation import (
    evaluate_network_wide_waiting_time,
)
from uxsim.uxsim import Link, Vehicle


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------

def _link_kwargs(*, length=100.0):
    return {
        "length": length,
        "free_flow_speed": 20.0,
        "jam_density": 0.2,
        "number_of_lanes": 1,
    }


def _new_world(name, *, tmax, vehicle_logging_timestep_interval=1):
    """Build a World with fixed seeds and an explicit logging interval."""
    return World(
        name=name,
        deltan=1,
        tmax=tmax,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
        hard_deterministic_mode=False,
        duo_update_time=600,
        vehicle_logging_timestep_interval=vehicle_logging_timestep_interval,
    )


def _build_abcd_corridor(world, *, length=100.0):
    """
    Build A→B→C→D with reverse B→A at prohibited node B.

    Expected legal trip when the vehicle prefers the forward outlinks:
    A_to_B, then B_to_C, then C_to_D.
    """
    world.addNode("A", 0.0, 0.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    world.addNode("D", 3.0, 0.0)

    kwargs = _link_kwargs(length=length)
    a_to_b = world.addLink("A_to_B", "A", "B", **kwargs)
    b_to_a = world.addLink("B_to_A", "B", "A", **kwargs)
    b_to_c = world.addLink("B_to_C", "B", "C", **kwargs)
    c_to_d = world.addLink("C_to_D", "C", "D", **kwargs)

    # Forward path decided from network construction, not from traveled_route.
    expected_forward_links = (a_to_b, b_to_c, c_to_d)
    return {
        "a_to_b": a_to_b,
        "b_to_a": b_to_a,
        "b_to_c": b_to_c,
        "c_to_d": c_to_d,
        "expected_forward_links": expected_forward_links,
        "expected_forward_names": tuple(link.name for link in expected_forward_links),
    }


def _install_successful_entry_observer(vehicle: Vehicle) -> list:
    """
    Observe production successful entries without changing transfer order.

    Production callers set vehicle.link, then call
    record_successful_physical_link_entry. This wrapper calls that production
    method first, then appends the current link object.
    """
    observed_links = []
    production_record = vehicle.record_successful_physical_link_entry

    def observed_record_successful_physical_link_entry():
        production_record()
        entered_link = vehicle.link
        if entered_link is None:
            raise AssertionError(
                "record_successful_physical_link_entry finished with link=None."
            )
        if not isinstance(entered_link, Link):
            raise AssertionError(
                f"Entered link is not a Link object: {entered_link!r}."
            )
        observed_links.append(entered_link)

    vehicle.record_successful_physical_link_entry = (
        observed_record_successful_physical_link_entry
    )
    return observed_links


def _links_from_log_t_link(vehicle: Vehicle) -> list:
    """Link objects stored in the route-level entry log."""
    links = []
    for _time_value, place in vehicle.log_t_link:
        if isinstance(place, Link):
            links.append(place)
    return links


def _assert_no_immediate_u_turn_on_adjacent_pairs(route_links: list) -> None:
    """Adjacent successful entries must not form a prohibited immediate U-turn."""
    index = 0
    while index + 1 < len(route_links):
        inlink = route_links[index]
        outlink = route_links[index + 1]
        node = inlink.end_node
        assert outlink.start_node is node
        assert node.is_immediate_u_turn(inlink, outlink) is False, (
            f"Prohibited immediate U-turn at node {node.name!r}: "
            f"{inlink.name!r} → {outlink.name!r}."
        )
        index = index + 1


def _assert_history_matches_expected(
    *,
    vehicle: Vehicle,
    world: World,
    expected_links: tuple,
    observed_links: list,
) -> None:
    """
    Compare four histories: observer, log_t_link, traveled_route, audit identity.

    expected_links comes from network construction (forward corridor), not from
    traveled_route.
    """
    assert vehicle.state == "end"
    assert len(expected_links) >= 1

    expected_names = tuple(link.name for link in expected_links)
    log_links = _links_from_log_t_link(vehicle)
    traveled_route, _timestamps = vehicle.traveled_route(
        include_arrival_time=False,
        include_departure_time=False,
    )
    traveled_links = list(traveled_route.links)

    # 1) Observer matches the network-defined forward path.
    assert len(observed_links) == len(expected_links)
    assert tuple(link.name for link in observed_links) == expected_names
    for index, link in enumerate(observed_links):
        assert link is expected_links[index]
        assert link is world.get_link(link.name)

    # 2) log_t_link Link column matches observer (same objects, same order).
    assert len(log_links) == len(observed_links)
    for index, link in enumerate(log_links):
        assert link is observed_links[index]

    # 3) traveled_route().links matches observer (same objects, same order).
    assert len(traveled_links) == len(observed_links)
    for index, link in enumerate(traveled_links):
        assert link is observed_links[index]

    # Final link survives trip end.
    final_link = expected_links[-1]
    assert log_links[-1] is final_link
    assert traveled_links[-1] is final_link
    assert vehicle.link is None

    # No unnatural consecutive duplicate of the same object.
    index = 0
    while index + 1 < len(observed_links):
        assert observed_links[index] is not observed_links[index + 1], (
            "Unexpected consecutive entry of the same Link object."
        )
        index = index + 1

    _assert_no_immediate_u_turn_on_adjacent_pairs(observed_links)

    # 4) route_audit_identity matches the name column of the same sequence.
    # method_name is an audit label only; formulas do not branch on it.
    result = evaluate_network_wide_waiting_time(
        real_world=world,
        method_name="signalized_uxsim",
        evaluated_vehicle_names=[vehicle.name],
        true_vot_per_second_by_vehicle_name={vehicle.name: 1.0},
        evaluation_cohort_by_vehicle_name={vehicle.name: "all"},
    )
    assert len(result.vehicle_records) == 1
    record = result.vehicle_records[0]
    assert record.route_audit_identity == expected_names
    assert record.route_audit_identity[-1] == final_link.name


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

def test_normal_uxsim_route_history_matches_successful_entries():
    """
    Ordinary merge: successful entries, log_t_link, traveled_route, and
    route_audit_identity share one A→B→C→D sequence after trip end.
    """
    world = _new_world("route_history_normal", tmax=120)
    corridor = _build_abcd_corridor(world, length=100.0)

    # Prefer the legal forward outlink at B; keep reverse available for U-turn checks.
    vehicle = world.addVehicle(
        "A",
        "D",
        0,
        name="veh_history",
        route_pref={
            corridor["b_to_a"]: 0.1,
            corridor["b_to_c"]: 100.0,
            corridor["c_to_d"]: 100.0,
        },
    )
    observed_links = _install_successful_entry_observer(vehicle)

    world.exec_simulation()

    assert corridor["b_to_a"].name not in [
        link.name for link in observed_links
    ]
    _assert_history_matches_expected(
        vehicle=vehicle,
        world=world,
        expected_links=corridor["expected_forward_links"],
        observed_links=observed_links,
    )


def test_route_history_keeps_final_link_after_trip_end_on_short_links():
    """
    Shorter free-flow links still record the last entered link before end.

    Length 20 m at 20 m/s is one free-flow second per link. The path remains a
    normal A→B→C→D corridor; the vehicle is not moved by a test-only transfer.
    """
    world = _new_world("route_history_short_links", tmax=80)
    corridor = _build_abcd_corridor(world, length=20.0)

    vehicle = world.addVehicle(
        "A",
        "D",
        0,
        name="veh_short",
        route_pref={
            corridor["b_to_a"]: 0.1,
            corridor["b_to_c"]: 100.0,
            corridor["c_to_d"]: 100.0,
        },
    )
    observed_links = _install_successful_entry_observer(vehicle)

    world.exec_simulation()

    _assert_history_matches_expected(
        vehicle=vehicle,
        world=world,
        expected_links=corridor["expected_forward_links"],
        observed_links=observed_links,
    )


def test_route_history_complete_when_detail_logging_interval_is_suppressed():
    """
    log_t_link completeness does not depend on detail-log sampling.

    World default vehicle_logging_timestep_interval=1 samples detail logs every
    timestep. Setting the interval to -1 turns detail logging off (uxsim.py
    World docstring). Route-level log_t_link updates remain outside that gate.
    """
    expected_names = ("A_to_B", "B_to_C", "C_to_D")

    def run_once(interval: int, world_name: str):
        world = _new_world(
            world_name,
            tmax=120,
            vehicle_logging_timestep_interval=interval,
        )
        assert world.vehicle_logging_timestep_interval == interval
        corridor = _build_abcd_corridor(world, length=100.0)
        vehicle = world.addVehicle(
            "A",
            "D",
            0,
            name=f"veh_interval_{interval}",
            route_pref={
                corridor["b_to_a"]: 0.1,
                corridor["b_to_c"]: 100.0,
                corridor["c_to_d"]: 100.0,
            },
        )
        observed_links = _install_successful_entry_observer(vehicle)
        world.exec_simulation()
        return world, vehicle, corridor, observed_links

    world_on, vehicle_on, corridor_on, observed_on = run_once(
        1,
        "route_history_interval_on",
    )
    world_off, vehicle_off, corridor_off, observed_off = run_once(
        -1,
        "route_history_interval_off",
    )

    _assert_history_matches_expected(
        vehicle=vehicle_on,
        world=world_on,
        expected_links=corridor_on["expected_forward_links"],
        observed_links=observed_on,
    )
    _assert_history_matches_expected(
        vehicle=vehicle_off,
        world=world_off,
        expected_links=corridor_off["expected_forward_links"],
        observed_links=observed_off,
    )

    names_on = tuple(link.name for link in observed_on)
    names_off = tuple(link.name for link in observed_off)
    assert names_on == expected_names
    assert names_off == expected_names
    assert names_on == names_off


def test_fcfs_route_history_matches_successful_entries():
    """
    FCFS clearance transfer path also keeps the same four histories aligned.

    Scope is history completeness on a short corridor, not a full FCFS audit.
    Node B needs two inlinks to become order_control_eligible (same rule as
    World.infer_order_control_eligible_nodes).
    """
    world = _new_world("route_history_fcfs", tmax=160)
    world.addNode("A", 0.0, 0.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    world.addNode("D", 3.0, 0.0)
    world.addNode("E", 1.0, 1.0)

    kwargs = _link_kwargs(length=100.0)
    a_to_b = world.addLink("A_to_B", "A", "B", **kwargs)
    world.addLink("E_to_B", "E", "B", **kwargs)
    b_to_a = world.addLink("B_to_A", "B", "A", **kwargs)
    b_to_c = world.addLink("B_to_C", "B", "C", **kwargs)
    c_to_d = world.addLink("C_to_D", "C", "D", **kwargs)
    expected_forward_links = (a_to_b, b_to_c, c_to_d)

    eligible_nodes = world.infer_order_control_eligible_nodes()
    eligible_names = [node.name for node in eligible_nodes]
    assert "B" in eligible_names
    world.set_order_control_clearance_timesteps(1)
    world.set_order_control_for_nodes(["B"], order_control_type="fcfs")

    vehicle = world.addVehicle(
        "A",
        "D",
        0,
        name="veh_fcfs_history",
        route_pref={
            b_to_a: 0.1,
            b_to_c: 100.0,
            c_to_d: 100.0,
        },
    )
    observed_links = _install_successful_entry_observer(vehicle)

    world.exec_simulation()

    assert world.get_node("B").order_control_type == "fcfs"
    assert world.get_node("B").order_control_clearance_timesteps == 1
    _assert_history_matches_expected(
        vehicle=vehicle,
        world=world,
        expected_links=expected_forward_links,
        observed_links=observed_links,
    )
