"""
Final-transfer immediate U-turn defense checks.

Each test builds a small World and calls one production transfer path.
It does not run a full simulation.
"""

import pytest

from uxsim import Vehicle, World
from uxsim.order_control_batch_level_2_reference import _transfer_vehicle_reference
from uxsim.order_control_tvt_mp_candidate_binding_transfer import (
    _transfer_one_vehicle_like_uxsim,
)


def _link_kwargs():
    return {"length": 100.0, "free_flow_speed": 20.0, "jam_density": 0.2}


def _prepare_transfer_world(
    *,
    name,
    prohibit_immediate_u_turn,
    inlink_is_self_loop,
    order_control_type,
    vehicle_name,
):
    """Build one arrived vehicle on A→B or B→B, with outlinks B→A and B→C."""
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
        order_control_type=order_control_type,
        order_control_eligible=order_control_type != "none",
        prohibit_immediate_u_turn=prohibit_immediate_u_turn,
    )
    world.addNode("C", 2.0, 0.0)
    world.addNode("Dest", 3.0, 0.0)

    if inlink_is_self_loop:
        inlink = world.addLink("B_to_B", "B", "B", **_link_kwargs())
    else:
        inlink = world.addLink("A_to_B", "A", "B", **_link_kwargs())
    outlink_back = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    outlink_forward = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.finalize_scenario(create_analyzer=False)

    # Direct transfer needs the current-timestep cumulative entry that the
    # normal simulation loop would append before a vehicle moves.
    for link in world.LINKS:
        link.cum_arrival = [0]
        link.cum_departure = [0]
        link.capacity_out_remain = 10
        link.capacity_in_remain = 10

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
    vehicle.route_next_link = outlink_back
    if order_control_type != "none":
        vehicle.begin_order_control_visit_on_link_entry()
        vehicle.order_control_current_visit["arrival_time"] = 0.0
        vehicle.order_control_current_visit["arrival_tiebreaker"] = 0.0
        if order_control_type == "batch":
            vehicle.assign_order_control_batch_to_current_visit(node_b, 0)
    inlink.vehicles.append(vehicle)
    node_b.incoming_vehicles.append(vehicle)

    if order_control_type == "batch":
        visit_id = vehicle.order_control_current_visit["visit_id"]
        service_unit = {
            "batch_id": 0,
            "inlink": inlink,
            "vehicles": [vehicle],
            "visit_ids": [visit_id],
        }
        node_b.order_control_batch_service_queue.append(service_unit)
    else:
        service_unit = None

    return {
        "world": world,
        "node_b": node_b,
        "vehicle": vehicle,
        "inlink": inlink,
        "outlink_back": outlink_back,
        "outlink_forward": outlink_forward,
        "service_unit": service_unit,
    }


def _snapshot(prepared):
    inlink = prepared["inlink"]
    outlink_back = prepared["outlink_back"]
    outlink_forward = prepared["outlink_forward"]
    node_b = prepared["node_b"]
    vehicle = prepared["vehicle"]
    service_unit = prepared["service_unit"]
    if service_unit is None:
        service_vehicles = None
        service_visit_ids = None
        queue_units = None
    else:
        service_vehicles = list(service_unit["vehicles"])
        service_visit_ids = list(service_unit["visit_ids"])
        queue_units = list(node_b.order_control_batch_service_queue)
    return {
        "link": vehicle.link,
        "route_next_link": vehicle.route_next_link,
        "inlink_vehicles": list(inlink.vehicles),
        "outlink_back_vehicles": list(outlink_back.vehicles),
        "outlink_forward_vehicles": list(outlink_forward.vehicles),
        "incoming": list(node_b.incoming_vehicles),
        "inlink_cum_departure": list(inlink.cum_departure),
        "outlink_back_cum_arrival": list(outlink_back.cum_arrival),
        "outlink_forward_cum_arrival": list(outlink_forward.cum_arrival),
        "inlink_capacity_out": inlink.capacity_out_remain,
        "outlink_back_capacity_in": outlink_back.capacity_in_remain,
        "outlink_forward_capacity_in": outlink_forward.capacity_in_remain,
        "last_inlink": node_b.last_order_control_inlink,
        "last_timestep": node_b.last_order_control_entry_timestep,
        "service_vehicles": service_vehicles,
        "service_visit_ids": service_visit_ids,
        "queue_units": queue_units,
    }


def _assert_unchanged_after_prohibited_u_turn(prepared, before):
    vehicle = prepared["vehicle"]
    inlink = prepared["inlink"]
    node_b = prepared["node_b"]
    assert vehicle.link is inlink
    assert vehicle.link is before["link"]
    assert vehicle.route_next_link is before["route_next_link"]
    assert vehicle.route_next_link is prepared["outlink_back"]
    assert list(inlink.vehicles) == before["inlink_vehicles"]
    assert vehicle in inlink.vehicles
    assert list(prepared["outlink_back"].vehicles) == before["outlink_back_vehicles"]
    assert vehicle not in prepared["outlink_back"].vehicles
    assert list(prepared["outlink_forward"].vehicles) == before["outlink_forward_vehicles"]
    assert vehicle not in prepared["outlink_forward"].vehicles
    assert list(node_b.incoming_vehicles) == before["incoming"]
    assert vehicle in node_b.incoming_vehicles
    assert list(inlink.cum_departure) == before["inlink_cum_departure"]
    assert list(prepared["outlink_back"].cum_arrival) == before["outlink_back_cum_arrival"]
    assert list(prepared["outlink_forward"].cum_arrival) == before[
        "outlink_forward_cum_arrival"
    ]
    assert inlink.capacity_out_remain == before["inlink_capacity_out"]
    assert prepared["outlink_back"].capacity_in_remain == before["outlink_back_capacity_in"]
    assert prepared["outlink_forward"].capacity_in_remain == before[
        "outlink_forward_capacity_in"
    ]
    assert node_b.last_order_control_inlink is before["last_inlink"]
    assert node_b.last_order_control_entry_timestep == before["last_timestep"]
    if prepared["service_unit"] is not None:
        assert prepared["service_unit"]["vehicles"] == before["service_vehicles"]
        assert prepared["service_unit"]["visit_ids"] == before["service_visit_ids"]
        assert list(node_b.order_control_batch_service_queue) == before["queue_units"]


def _assert_prohibited_message(message, vehicle_name, context_text):
    assert "final transfer defense" in message
    assert context_text in message
    assert "B" in message
    assert vehicle_name in message
    assert "A_to_B" in message
    assert "B_to_A" in message
    assert "prohibited immediate U-turn" in message
    assert "not chosen" in message
    assert "route_next_link is not rewritten" in message


def test_shared_transfer_stops_prohibited_u_turn_without_state_change():
    """Shared transfer from A→B to B→A stops and leaves the vehicle unmoved."""
    prepared = _prepare_transfer_world(
        name="shared_illegal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="none",
        vehicle_name="veh_shared",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]
    before = _snapshot(prepared)

    with pytest.raises(RuntimeError) as exc_info:
        prepared["node_b"]._transfer_one_vehicle_between_links(
            prepared["vehicle"],
            prepared["inlink"],
            prepared["outlink_back"],
        )

    _assert_prohibited_message(
        str(exc_info.value),
        "veh_shared",
        "normal / shared transfer",
    )
    _assert_unchanged_after_prohibited_u_turn(prepared, before)


def test_batch_service_queue_stops_prohibited_u_turn_without_state_change():
    """BATCH service of a prohibited B→A stops before the queue changes."""
    prepared = _prepare_transfer_world(
        name="batch_illegal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="batch",
        vehicle_name="veh_batch",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]
    before = _snapshot(prepared)

    with pytest.raises(RuntimeError) as exc_info:
        prepared["node_b"].serve_order_control_batch_service_queue()

    _assert_prohibited_message(
        str(exc_info.value),
        "veh_batch",
        "BATCH service queue",
    )
    _assert_unchanged_after_prohibited_u_turn(prepared, before)


def test_fcfs_no_clearance_stops_prohibited_u_turn_without_state_change():
    """FCFS without clearance stops a prohibited B→A instead of skipping it."""
    prepared = _prepare_transfer_world(
        name="fcfs_plain_illegal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="fcfs",
        vehicle_name="veh_fcfs_plain",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]
    before = _snapshot(prepared)

    with pytest.raises(RuntimeError) as exc_info:
        prepared["node_b"].transfer_fcfs_no_clearance()

    _assert_prohibited_message(
        str(exc_info.value),
        "veh_fcfs_plain",
        "FCFS no-clearance",
    )
    _assert_unchanged_after_prohibited_u_turn(prepared, before)


def test_fcfs_clearance_stops_prohibited_u_turn_without_state_change():
    """FCFS with clearance stops a prohibited B→A before clearance judgment."""
    prepared = _prepare_transfer_world(
        name="fcfs_clearance_illegal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="fcfs",
        vehicle_name="veh_fcfs_clearance",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]
    before = _snapshot(prepared)

    with pytest.raises(RuntimeError) as exc_info:
        prepared["node_b"].transfer_fcfs_clearance()

    _assert_prohibited_message(
        str(exc_info.value),
        "veh_fcfs_clearance",
        "FCFS clearance",
    )
    _assert_unchanged_after_prohibited_u_turn(prepared, before)


def test_candidate_local_transfer_stops_prohibited_u_turn_without_state_change():
    """Candidate local transfer stops a prohibited B→A before any move."""
    prepared = _prepare_transfer_world(
        name="candidate_illegal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="batch",
        vehicle_name="veh_candidate",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]
    before = _snapshot(prepared)

    with pytest.raises(RuntimeError) as exc_info:
        _transfer_one_vehicle_like_uxsim(
            target_node=prepared["node_b"],
            local_world=prepared["world"],
            local_vehicle=prepared["vehicle"],
            inlink=prepared["inlink"],
            outlink=prepared["outlink_back"],
        )

    _assert_prohibited_message(
        str(exc_info.value),
        "veh_candidate",
        "Candidate local transfer",
    )
    _assert_unchanged_after_prohibited_u_turn(prepared, before)


def test_batch_level_2_transfer_stops_prohibited_u_turn_without_state_change():
    """BATCH Level 2 physical transfer stops a prohibited B→A before any move."""
    prepared = _prepare_transfer_world(
        name="level2_illegal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="batch",
        vehicle_name="veh_level2",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]
    before = _snapshot(prepared)

    with pytest.raises(RuntimeError) as exc_info:
        _transfer_vehicle_reference(
            prepared["node_b"],
            prepared["world"],
            prepared["vehicle"],
            prepared["inlink"],
            prepared["outlink_back"],
        )

    _assert_prohibited_message(
        str(exc_info.value),
        "veh_level2",
        "BATCH Level 2",
    )
    _assert_unchanged_after_prohibited_u_turn(prepared, before)


def test_shared_transfer_moves_legal_b_to_c():
    """Shared transfer still moves a legal A→B vehicle onto B→C."""
    prepared = _prepare_transfer_world(
        name="shared_legal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="none",
        vehicle_name="veh_shared_legal",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_forward"]

    prepared["node_b"]._transfer_one_vehicle_between_links(
        prepared["vehicle"],
        prepared["inlink"],
        prepared["outlink_forward"],
    )

    assert prepared["vehicle"].link is prepared["outlink_forward"]
    assert prepared["vehicle"] in prepared["outlink_forward"].vehicles
    assert prepared["vehicle"] not in prepared["inlink"].vehicles
    assert prepared["vehicle"] not in prepared["node_b"].incoming_vehicles
    assert prepared["vehicle"].route_next_link is prepared["outlink_forward"]


def test_shared_transfer_allows_b_to_a_when_prohibition_is_false():
    """With prohibition off, shared transfer still allows B→A."""
    prepared = _prepare_transfer_world(
        name="shared_allowed",
        prohibit_immediate_u_turn=False,
        inlink_is_self_loop=False,
        order_control_type="none",
        vehicle_name="veh_shared_allowed",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]

    prepared["node_b"]._transfer_one_vehicle_between_links(
        prepared["vehicle"],
        prepared["inlink"],
        prepared["outlink_back"],
    )

    assert prepared["vehicle"].link is prepared["outlink_back"]
    assert prepared["vehicle"] in prepared["outlink_back"].vehicles


def test_shared_transfer_self_loop_inlink_is_not_stopped_as_u_turn():
    """A B→B inlink is not an immediate U-turn, so B→A still transfers."""
    prepared = _prepare_transfer_world(
        name="shared_self_loop",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=True,
        order_control_type="none",
        vehicle_name="veh_shared_loop",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_back"]

    prepared["node_b"]._transfer_one_vehicle_between_links(
        prepared["vehicle"],
        prepared["inlink"],
        prepared["outlink_back"],
    )

    assert prepared["vehicle"].link is prepared["outlink_back"]
    assert prepared["vehicle"] in prepared["outlink_back"].vehicles


def test_candidate_local_transfer_moves_legal_b_to_c():
    """Candidate local transfer still moves a legal vehicle onto B→C."""
    prepared = _prepare_transfer_world(
        name="candidate_legal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="batch",
        vehicle_name="veh_candidate_legal",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_forward"]

    _transfer_one_vehicle_like_uxsim(
        target_node=prepared["node_b"],
        local_world=prepared["world"],
        local_vehicle=prepared["vehicle"],
        inlink=prepared["inlink"],
        outlink=prepared["outlink_forward"],
    )

    assert prepared["vehicle"].link is prepared["outlink_forward"]
    assert prepared["vehicle"] in prepared["outlink_forward"].vehicles
    assert prepared["vehicle"].route_next_link is prepared["outlink_forward"]


def test_batch_level_2_transfer_moves_legal_b_to_c():
    """BATCH Level 2 transfer still moves a legal vehicle onto B→C."""
    prepared = _prepare_transfer_world(
        name="level2_legal",
        prohibit_immediate_u_turn=True,
        inlink_is_self_loop=False,
        order_control_type="batch",
        vehicle_name="veh_level2_legal",
    )
    prepared["vehicle"].route_next_link = prepared["outlink_forward"]

    _transfer_vehicle_reference(
        prepared["node_b"],
        prepared["world"],
        prepared["vehicle"],
        prepared["inlink"],
        prepared["outlink_forward"],
    )

    assert prepared["vehicle"].link is prepared["outlink_forward"]
    assert prepared["vehicle"] in prepared["outlink_forward"].vehicles
    assert prepared["vehicle"].route_next_link is prepared["outlink_forward"]
