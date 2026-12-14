"""
Saved-route immediate U-turn checks for TVT-MP Candidate local calculation.

These tests call the production functions that assign a binding outlink.
They do not run a full Candidate local simulation.
"""

from types import SimpleNamespace

import pytest

from uxsim import Vehicle, World
from uxsim.order_control_tvt_mp_candidate_local_state import (
    OrderControlTvtMpBindingVisitLocalVehiclePair,
)
from uxsim.order_control_tvt_mp_candidate_local_vehicle_advance import (
    _apply_current_target_binding_route,
    apply_initial_arrived_binding_routes,
)
from uxsim.order_control_tvt_mp_local_binding_rank_sequence import (
    OrderControlTvtMpLocalBindingPartition,
    OrderControlTvtMpLocalBindingRankVisit,
    OrderControlTvtMpLocalBindingRouteOrigin,
    OrderControlTvtMpLocalBindingTradeRole,
)


def _link_kwargs():
    return {"length": 100.0, "free_flow_speed": 20.0, "jam_density": 0.2}


def _world(name):
    return World(
        name=name,
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )


def _binding_visit(vehicle, route_name, inlink_name, visit_id, binding_rank):
    """One binding visit whose saved outlink name is route_name."""
    return OrderControlTvtMpLocalBindingRankVisit(
        visit_key=(vehicle.name, visit_id),
        vehicle_id=vehicle.id,
        binding_partition=(
            OrderControlTvtMpLocalBindingPartition.TRADE_SCOPE_OF_THIS_CANDIDATE
        ),
        binding_rank=binding_rank,
        route_next_link_name=route_name,
        route_origin=(
            OrderControlTvtMpLocalBindingRouteOrigin.RANK_LEDGER_FORMAL_ROUTE
        ),
        inlink_name=inlink_name,
        baseline_arrival_timestep=0,
        arrival_tiebreaker=0.0,
        trade_role=OrderControlTvtMpLocalBindingTradeRole.BUYER,
    )


def _pair(binding_visit, vehicle):
    return OrderControlTvtMpBindingVisitLocalVehiclePair(
        binding_visit=binding_visit,
        local_vehicle_name=vehicle.name,
        local_vehicle=vehicle,
    )


def _local_state(world, target_node, inlinks, pairs):
    return SimpleNamespace(
        target_node=target_node,
        local_world=world,
        target_node_name=target_node.name,
        inlinks=tuple(inlinks),
        binding_visit_local_vehicle_pairs=tuple(pairs),
    )


def _place_waiting(vehicle, inlink, target_node, visit_id):
    """Put a vehicle on an inlink and in the node's waiting list."""
    vehicle.link = inlink
    vehicle.state = "run"
    inlink.vehicles.append(vehicle)
    target_node.incoming_vehicles.append(vehicle)
    vehicle.order_control_current_visit = {
        "visit_id": visit_id,
        "node": target_node,
    }


def test_initial_arrived_binding_vehicle_keeps_legal_saved_outlink():
    """A vehicle already waiting receives the saved legal outlink B→C."""
    W = _world("initial_legal")
    W.addNode("A", 0.0, 0.0)
    node_b = W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())
    veh = Vehicle(W, "A", "C", 0, name="veh_legal")
    _place_waiting(veh, A_to_B, node_b, 1)
    visit = _binding_visit(veh, "B_to_C", "A_to_B", 1, 1)
    state = _local_state(W, node_b, (A_to_B,), (_pair(visit, veh),))

    apply_initial_arrived_binding_routes(state, ())

    assert veh.route_next_link is B_to_C


def test_initial_arrived_binding_vehicle_rejects_prohibited_saved_u_turn():
    """A saved B→A at a prohibiting node stops before route_next_link is written."""
    W = _world("initial_illegal")
    W.addNode("A", 0.0, 0.0)
    node_b = W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    W.addLink("B_to_A", "B", "A", **_link_kwargs())
    W.addLink("B_to_C", "B", "C", **_link_kwargs())
    veh = Vehicle(W, "A", "C", 0, name="veh_illegal")
    _place_waiting(veh, A_to_B, node_b, 1)
    visit = _binding_visit(veh, "B_to_A", "A_to_B", 1, 1)
    state = _local_state(W, node_b, (A_to_B,), (_pair(visit, veh),))

    with pytest.raises(RuntimeError) as exc_info:
        apply_initial_arrived_binding_routes(state, ())

    message = str(exc_info.value)
    assert "B" in message
    assert "veh_illegal" in message
    assert "A_to_B" in message
    assert "B_to_A" in message
    assert "prohibited immediate U-turn" in message
    assert "not replaced" in message
    assert not hasattr(veh, "route_next_link")


def test_initial_arrived_binding_routes_write_none_when_a_later_vehicle_is_illegal():
    """One illegal saved route leaves every waiting vehicle's route_next_link unchanged."""
    W = _world("initial_atomic")
    W.addNode("A", 0.0, 0.0)
    node_b = W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    A2_to_B = W.addLink("A2_to_B", "A", "B", **_link_kwargs())
    W.addLink("B_to_A", "B", "A", **_link_kwargs())
    W.addLink("B_to_C", "B", "C", **_link_kwargs())
    legal_vehicle = Vehicle(W, "A", "C", 0, name="veh_first_legal")
    illegal_vehicle = Vehicle(W, "A", "C", 0, name="veh_second_illegal")
    _place_waiting(legal_vehicle, A_to_B, node_b, 1)
    _place_waiting(illegal_vehicle, A2_to_B, node_b, 1)
    legal_visit = _binding_visit(legal_vehicle, "B_to_C", "A_to_B", 1, 1)
    illegal_visit = _binding_visit(illegal_vehicle, "B_to_A", "A2_to_B", 1, 2)
    state = _local_state(
        W,
        node_b,
        (A_to_B, A2_to_B),
        (
            _pair(legal_visit, legal_vehicle),
            _pair(illegal_visit, illegal_vehicle),
        ),
    )

    with pytest.raises(RuntimeError):
        apply_initial_arrived_binding_routes(state, ())

    assert not hasattr(legal_vehicle, "route_next_link")
    assert not hasattr(illegal_vehicle, "route_next_link")


def test_new_arrival_binding_vehicle_keeps_legal_saved_outlink():
    """A vehicle that arrives during the local calculation receives saved B→C."""
    W = _world("new_legal")
    W.addNode("A", 0.0, 0.0)
    node_b = W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())
    veh = Vehicle(W, "A", "C", 0, name="veh_new_legal")
    veh.link = A_to_B
    veh.order_control_current_visit = {"visit_id": 1, "node": node_b}
    visit = _binding_visit(veh, "B_to_C", "A_to_B", 1, 1)
    state = _local_state(W, node_b, (A_to_B,), (_pair(visit, veh),))

    _apply_current_target_binding_route(state, veh)

    assert veh.route_next_link is B_to_C


def test_new_arrival_binding_vehicle_rejects_prohibited_saved_u_turn():
    """A new arrival's saved B→A stops before route_next_link is written."""
    W = _world("new_illegal")
    W.addNode("A", 0.0, 0.0)
    node_b = W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    W.addLink("B_to_A", "B", "A", **_link_kwargs())
    W.addLink("B_to_C", "B", "C", **_link_kwargs())
    veh = Vehicle(W, "A", "C", 0, name="veh_new_illegal")
    veh.link = A_to_B
    veh.order_control_current_visit = {"visit_id": 1, "node": node_b}
    visit = _binding_visit(veh, "B_to_A", "A_to_B", 1, 1)
    state = _local_state(W, node_b, (A_to_B,), (_pair(visit, veh),))

    with pytest.raises(RuntimeError) as exc_info:
        _apply_current_target_binding_route(state, veh)

    message = str(exc_info.value)
    assert "prohibited immediate U-turn" in message
    assert "veh_new_illegal" in message
    assert "B_to_A" in message
    assert not hasattr(veh, "route_next_link")


def test_saved_u_turn_is_allowed_when_target_node_prohibition_is_false():
    """A saved B→A is kept when the target node does not prohibit U-turns."""
    W = _world("prohibition_false")
    W.addNode("A", 0.0, 0.0)
    node_b = W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=False)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    veh = Vehicle(W, "A", "A", 0, name="veh_allowed")
    _place_waiting(veh, A_to_B, node_b, 1)
    visit = _binding_visit(veh, "B_to_A", "A_to_B", 1, 1)
    state = _local_state(W, node_b, (A_to_B,), (_pair(visit, veh),))

    apply_initial_arrived_binding_routes(state, ())

    assert veh.route_next_link is B_to_A


def test_self_loop_inlink_does_not_make_saved_outlink_an_immediate_u_turn():
    """A self-loop current inlink is outside this U-turn check, so the saved outlink is kept."""
    W = _world("self_loop")
    node_b = W.addNode("B", 0.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("A", 1.0, 0.0)
    B_to_B = W.addLink("B_to_B", "B", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    veh = Vehicle(W, "B", "A", 0, name="veh_self_loop")
    _place_waiting(veh, B_to_B, node_b, 1)
    visit = _binding_visit(veh, "B_to_A", "B_to_B", 1, 1)
    state = _local_state(W, node_b, (B_to_B,), (_pair(visit, veh),))

    apply_initial_arrived_binding_routes(state, ())

    assert veh.route_next_link is B_to_A
