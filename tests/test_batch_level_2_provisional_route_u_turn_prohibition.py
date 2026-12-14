"""
Provisional-route U-turn checks for BATCH Level 2 kind B vehicles.

Each test calls _evaluate_vehicle_reference on a small real World.
It does not run a full BATCH virtual loop.
Kind A fixed routes are not given the provisional U-turn filter.
"""

import pytest

from uxsim import Vehicle, World
from uxsim.order_control_batch_level_2_reference import (
    STOP_QUEUE,
    TRANSFER_OK,
    _evaluate_vehicle_reference,
)


def _link_kwargs():
    return {"length": 100.0, "free_flow_speed": 20.0, "jam_density": 0.2}


def _prepare_provisional_route_reference(
    *,
    name,
    prohibit_immediate_u_turn,
    inlink_is_self_loop,
    route_kind,
    outlink_specs,
    fixed_outlink_name,
    preceding_vehicle_count,
):
    """Build one arrived vehicle and the objects _evaluate_vehicle_reference needs.

    outlink_specs is a list of (link_name, end_node_name) in creation order.
    Link ids follow that order. preceding_vehicle_count vehicles are created
    first so the subject vehicle id equals that count.
    """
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
    world.addNode("D", 2.0, 1.0)
    world.addNode("Dest", 3.0, 0.0)

    if inlink_is_self_loop:
        inlink = world.addLink("B_to_B", "B", "B", **_link_kwargs())
    else:
        inlink = world.addLink("A_to_B", "A", "B", **_link_kwargs())

    outlinks = {}
    for link_name, end_node_name in outlink_specs:
        outlinks[link_name] = world.addLink(
            link_name,
            "B",
            end_node_name,
            **_link_kwargs(),
        )

    world.finalize_scenario(create_analyzer=False)

    # Normal simulation appends current-timestep cumulative entries before transfer.
    # This test calls the reference directly at virtual T=0, so we set that one element here.
    for link in world.LINKS:
        link.cum_arrival = [0]
        link.cum_departure = [0]
        link.capacity_out_remain = 10
        link.capacity_in_remain = 10

    for index in range(preceding_vehicle_count):
        Vehicle(world, "A", "Dest", 0, name="unused_" + str(index))

    if route_kind == "A":
        vehicle_name = "veh_fixed"
    else:
        vehicle_name = "veh_provisional"
    vehicle = Vehicle(
        world,
        inlink.start_node.name,
        "Dest",
        0,
        name=vehicle_name,
    )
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


def test_kind_b_excludes_u_turn_and_transfers_legal_outlink():
    """A→B with B→A, B→C, and B→D drops B→A, then id 0 selects B→C."""
    prepared = _prepare_provisional_route_reference(
        name="provisional_excludes_u_turn",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(("B_to_A", "A"), ("B_to_C", "C"), ("B_to_D", "D")),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )
    assert prepared["vehicle"].id == 0

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_C"]
    assert virtual_outlink_choices == {"veh_provisional": "B_to_C"}
    assert "B_to_A" not in virtual_outlink_choices.values()
    assert prepared["vehicle"] not in prepared["node_b"].incoming_vehicles
    assert prepared["service_unit"]["vehicles"] == []


def test_kind_b_vehicle_id_remainder_uses_only_legal_acceptable_outlinks():
    """Vehicle id 1 selects the second legal link, not a count that includes B→A.

    After exclusion the id order is B→C, B→D. 1 % 2 is 1, so the choice is B→D.
    Counting B→A as well would make 1 % 3 equal 1 and select B→C.
    """
    prepared = _prepare_provisional_route_reference(
        name="provisional_remainder",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(("B_to_A", "A"), ("B_to_C", "C"), ("B_to_D", "D")),
        fixed_outlink_name=None,
        preceding_vehicle_count=1,
    )
    assert prepared["vehicle"].id == 1

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_D"]
    assert virtual_outlink_choices == {"veh_provisional": "B_to_D"}


def test_kind_b_excludes_every_parallel_u_turn_outlink():
    """Every parallel B→A outlink is removed. The remaining choice is B→C."""
    prepared = _prepare_provisional_route_reference(
        name="provisional_parallel_u_turn",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(
            ("B_to_A", "A"),
            ("B_to_A_parallel", "A"),
            ("B_to_C", "C"),
        ),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_C"]
    assert virtual_outlink_choices == {"veh_provisional": "B_to_C"}


def test_kind_b_stops_when_u_turn_exclusion_leaves_no_structural_outlink():
    """B→A alone is a prohibited U-turn, so the provisional choice stops."""
    prepared = _prepare_provisional_route_reference(
        name="provisional_no_legal_outlink",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(("B_to_A", "A"),),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )

    virtual_outlink_choices = {}
    with pytest.raises(RuntimeError) as exc_info:
        _evaluate(prepared, virtual_outlink_choices)

    message = str(exc_info.value)
    assert "BATCH Level 2" in message
    assert "node 'B'" in message
    assert "veh_provisional" in message
    assert "A_to_B" in message
    assert "immediate U-turn prohibition" in message
    assert "no legal provisional outlink" in message
    assert "Vehicle ID" in message
    assert "fallback" in message
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["vehicle"] in prepared["node_b"].incoming_vehicles
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]
    assert prepared["service_unit"] in prepared["node_b"].order_control_batch_service_queue


def test_kind_b_legal_outlink_without_inflow_capacity_returns_stop_queue():
    """B→C is legal but has no inflow left, so the vehicle waits."""
    prepared = _prepare_provisional_route_reference(
        name="provisional_no_inflow",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(("B_to_A", "A"), ("B_to_C", "C")),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )
    prepared["outlinks"]["B_to_C"].capacity_in_remain = 0

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == STOP_QUEUE
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]


def test_kind_b_legal_outlink_without_entry_space_returns_stop_queue():
    """B→C is legal but its entrance is blocked, so the vehicle waits."""
    prepared = _prepare_provisional_route_reference(
        name="provisional_no_entry_space",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(("B_to_A", "A"), ("B_to_C", "C")),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )
    blocked_outlink = prepared["outlinks"]["B_to_C"]
    blocker = Vehicle(prepared["world"], "A", "Dest", 0, name="veh_blocker")
    blocker.x = 0
    blocker.link = blocked_outlink
    blocked_outlink.vehicles.append(blocker)

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == STOP_QUEUE
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]


def test_kind_b_keeps_u_turn_when_prohibition_is_false():
    """With prohibition off, id order still selects B→A and transfers there."""
    prepared = _prepare_provisional_route_reference(
        name="provisional_u_turn_allowed",
        prohibit_immediate_u_turn=False,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(("B_to_A", "A"), ("B_to_C", "C")),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )
    assert prepared["vehicle"].id == 0

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_A"]
    assert virtual_outlink_choices == {"veh_provisional": "B_to_A"}


def test_kind_b_self_loop_inlink_does_not_exclude_reverse_outlink():
    """A B→B inlink does not treat B→A as an immediate U-turn.

    The vehicle is still on B→B, so that outlink has no entrance space.
    The id-ordered acceptable links are B→A then B→C, and id 0 selects B→A.
    """
    prepared = _prepare_provisional_route_reference(
        name="provisional_self_loop",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=True,
        route_kind="B",
        outlink_specs=(("B_to_A", "A"), ("B_to_C", "C")),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )
    assert prepared["vehicle"].id == 0

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_A"]
    assert virtual_outlink_choices == {"veh_provisional": "B_to_A"}


def test_kind_a_legal_fixed_route_still_transfers():
    """A legal fixed B→C still transfers and does not use the provisional choice."""
    prepared = _prepare_provisional_route_reference(
        name="fixed_route_unchanged",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="A",
        outlink_specs=(("B_to_A", "A"), ("B_to_C", "C")),
        fixed_outlink_name="B_to_C",
        preceding_vehicle_count=0,
    )

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == TRANSFER_OK
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_C"]
    assert virtual_outlink_choices == {}
    assert prepared["service_unit"]["vehicles"] == []


def test_kind_b_node_with_no_outlinks_returns_stop_queue():
    """A node that already has no outlink waits. That is not a U-turn exclusion."""
    prepared = _prepare_provisional_route_reference(
        name="provisional_no_outlinks",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        route_kind="B",
        outlink_specs=(),
        fixed_outlink_name=None,
        preceding_vehicle_count=0,
    )

    virtual_outlink_choices = {}
    result = _evaluate(prepared, virtual_outlink_choices)

    assert result == STOP_QUEUE
    assert virtual_outlink_choices == {}
    assert prepared["vehicle"].link is prepared["inlink"]
    assert prepared["service_unit"]["vehicles"] == [prepared["vehicle"]]
