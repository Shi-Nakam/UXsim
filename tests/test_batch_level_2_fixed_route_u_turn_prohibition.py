"""
Fixed-route U-turn checks for BATCH Level 2.

Each test calls _evaluate_vehicle_reference on a small real World.
It does not run a full BATCH virtual loop.
Kind B provisional choice is not changed by these tests.
"""

import pytest

from uxsim import Vehicle, World
from uxsim.order_control_batch_level_2_reference import (
    TRANSFER_OK,
    _evaluate_vehicle_reference,
)


def _link_kwargs():
    return {"length": 100.0, "free_flow_speed": 20.0, "jam_density": 0.2}


def _prepare_fixed_route_reference(
    *,
    name,
    prohibit_immediate_u_turn,
    inlink_is_self_loop,
    route_kind,
    fixed_outlink_name,
):
    """Build one arrived vehicle and the objects _evaluate_vehicle_reference needs."""
    world = World(
        name=name,
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    world.addNode("A", 0.0, 0.0)
    node_b = world.addNode(
        "B",
        1.0,
        0.0,
        order_control_type="batch",
        order_control_eligible=True,
        prohibit_immediate_u_turn=prohibit_immediate_u_turn,
    )
    world.addNode("C", 2.0, 0.0)
    world.addNode("Dest", 3.0, 0.0)

    if inlink_is_self_loop:
        inlink = world.addLink("B_to_B", "B", "B", **_link_kwargs())
    else:
        inlink = world.addLink("A_to_B", "A", "B", **_link_kwargs())

    outlinks = {}
    outlinks["B_to_A"] = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    outlinks["B_to_C"] = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.finalize_scenario(create_analyzer=False)

    # Normal simulation appends current-timestep cumulative entries before transfer.
    # This test calls the reference directly at virtual T=0, so we set that one element here.
    for link in world.LINKS:
        link.cum_arrival = [0]
        link.cum_departure = [0]
        link.capacity_out_remain = 10
        link.capacity_in_remain = 10

    vehicle = Vehicle(world, inlink.start_node.name, "Dest", 0, name="veh_fixed")
    vehicle.state = "run"
    vehicle.link = inlink
    vehicle.x = 0
    vehicle.v = 0
    vehicle.move_remain = 0
    vehicle.follower = None
    vehicle.link_arrival_time = 0
    vehicle.begin_order_control_visit_on_link_entry()
    vehicle.assign_order_control_batch_to_current_visit(node_b, 0)
    inlink.vehicles.append(vehicle)
    node_b.incoming_vehicles.append(vehicle)

    visit_id = vehicle.order_control_current_visit["visit_id"]
    service_unit = {
        "batch_id": 0,
        "inlink": inlink,
        "vehicles": [vehicle],
        "visit_ids": [visit_id],
    }
    node_b.order_control_batch_service_queue.append(service_unit)

    if route_kind == "A":
        route_state = {
            "kind": "A",
            "fixed_outlink": outlinks[fixed_outlink_name],
        }
    else:
        route_state = {"kind": "B", "fixed_outlink": None}

    return {
        "world": world,
        "node_b": node_b,
        "vehicle": vehicle,
        "inlink": inlink,
        "outlinks": outlinks,
        "service_unit": service_unit,
        "route_state": route_state,
    }


def _evaluate(prepared, virtual_outlink_choices):
    return _evaluate_vehicle_reference(
        prepared["node_b"],
        prepared["world"],
        prepared["vehicle"],
        prepared["service_unit"],
        snapshot_route_states={prepared["vehicle"]: prepared["route_state"]},
        mimic_to_real_vehicle={prepared["vehicle"]: prepared["vehicle"]},
        virtual_outlink_choices=virtual_outlink_choices,
        transferred_vehicle_count=0,
    )


def test_fixed_route_legal_b_to_c_transfers():
    """A→B then fixed B→C is legal and transfers when the Node prohibits U-turns."""
    prepared = _prepare_fixed_route_reference(
        name="fixed_legal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="A",
        fixed_outlink_name="B_to_C",
    )

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_C"]
    assert prepared["vehicle"] not in prepared["node_b"].incoming_vehicles
    assert prepared["service_unit"]["vehicles"] == []
    assert virtual_outlink_choices == {}


def test_fixed_route_prohibited_u_turn_stops_without_transfer():
    """A→B then fixed B→A stops. It is not transferred or replaced."""
    prepared = _prepare_fixed_route_reference(
        name="fixed_illegal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="A",
        fixed_outlink_name="B_to_A",
    )

    virtual_outlink_choices = {}
    with pytest.raises(RuntimeError) as exc_info:
        _evaluate(prepared, virtual_outlink_choices)

    message = str(exc_info.value)
    assert "BATCH Level 2" in message
    assert "node 'B'" in message
    assert "veh_fixed" in message
    assert "A_to_B" in message
    assert "B_to_A" in message
    assert "prohibited immediate U-turn" in message
    assert "not replaced" in message
    assert "Vehicle ID" in message
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["vehicle"] in prepared["node_b"].incoming_vehicles
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]
    assert prepared["service_unit"] in prepared["node_b"].order_control_batch_service_queue


def test_prohibited_fixed_u_turn_stops_before_clearance_wait():
    """A prohibited fixed U-turn stops even when clearance would otherwise wait."""
    prepared = _prepare_fixed_route_reference(
        name="fixed_illegal_clearance",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="A",
        fixed_outlink_name="B_to_A",
    )
    node_b = prepared["node_b"]
    node_b.order_control_clearance_timesteps = 1
    node_b.last_order_control_inlink = prepared["outlinks"]["B_to_C"]
    node_b.last_order_control_entry_timestep = prepared["world"].T

    virtual_outlink_choices = {}
    with pytest.raises(RuntimeError) as exc_info:
        _evaluate(prepared, virtual_outlink_choices)

    assert "prohibited immediate U-turn" in str(exc_info.value)
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]


def test_prohibited_fixed_u_turn_stops_before_inflow_capacity_wait():
    """A prohibited fixed U-turn stops before inflow capacity can hide it."""
    prepared = _prepare_fixed_route_reference(
        name="fixed_illegal_inflow",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="A",
        fixed_outlink_name="B_to_A",
    )
    prepared["outlinks"]["B_to_A"].capacity_in_remain = 0

    virtual_outlink_choices = {}
    with pytest.raises(RuntimeError) as exc_info:
        _evaluate(prepared, virtual_outlink_choices)

    assert "prohibited immediate U-turn" in str(exc_info.value)
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["vehicle"] in prepared["node_b"].incoming_vehicles
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]


def test_prohibited_fixed_u_turn_stops_before_entry_space_wait():
    """A prohibited fixed U-turn stops before a full outlink entrance can hide it."""
    prepared = _prepare_fixed_route_reference(
        name="fixed_illegal_entry",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="A",
        fixed_outlink_name="B_to_A",
    )
    blocked_outlink = prepared["outlinks"]["B_to_A"]
    blocker = Vehicle(
        prepared["world"],
        "A",
        "Dest",
        0,
        name="veh_blocker",
    )
    blocker.x = 0
    blocker.link = blocked_outlink
    blocked_outlink.vehicles.append(blocker)

    virtual_outlink_choices = {}
    with pytest.raises(RuntimeError) as exc_info:
        _evaluate(prepared, virtual_outlink_choices)

    assert "prohibited immediate U-turn" in str(exc_info.value)
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]


def test_fixed_u_turn_transfers_when_prohibition_is_false():
    """With prohibition off, a fixed B→A transfer stays allowed."""
    prepared = _prepare_fixed_route_reference(
        name="fixed_u_turn_allowed",
        prohibit_immediate_u_turn=False,
        inlink_is_self_loop=False,
        route_kind="A",
        fixed_outlink_name="B_to_A",
    )

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_A"]
    assert virtual_outlink_choices == {}


def test_self_loop_inlink_fixed_route_is_not_stopped_as_u_turn():
    """A B→B inlink is not an immediate U-turn, so fixed B→A can transfer."""
    prepared = _prepare_fixed_route_reference(
        name="fixed_self_loop",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=True,
        route_kind="A",
        fixed_outlink_name="B_to_A",
    )

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_A"]
    assert virtual_outlink_choices == {}


def test_kind_b_uses_vehicle_id_choice_after_prohibited_u_turn_is_removed():
    """Kind B has no fixed route; prohibited B→A is dropped, then id choice picks B→C.

    1. kind B does not use the fixed-route U-turn stop.
    2. B→A is an immediate U-turn and is removed from provisional candidates.
    3. Only B→C remains as a legal structural candidate (and is acceptable now).
    4. Vehicle id 0 with one candidate selects B→C via the existing id rule.
    5. Transfer completes and virtual_outlink_choices records B→C.
    """
    prepared = _prepare_fixed_route_reference(
        name="kind_b_unchanged",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        fixed_outlink_name=None,
    )
    assert prepared["vehicle"].id == 0

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_C"]
    assert prepared["vehicle"].link is not prepared["outlinks"]["B_to_A"]
    assert virtual_outlink_choices == {"veh_fixed": "B_to_C"}
