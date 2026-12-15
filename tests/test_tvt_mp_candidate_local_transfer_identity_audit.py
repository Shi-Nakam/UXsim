"""
Direct Link-object audit of one Candidate local virtual calculation.

This test runs the formal one-candidate loop and records only transfers that
``_transfer_one_vehicle_like_uxsim`` actually completed. It checks those
inlink and outlink objects, not a research-visit route name.

Scope of this file:
- One small cross, one target Node, one candidate calculation.
- Binding transfers and unbound transfers that succeeded in that run.
- Prohibited immediate U-turns among those successful transfers: zero.

This file does not certify every future scenario, every candidate, or a
3,000-vehicle experiment. Outlink-boundary removal is a different operation
and is not counted as a target-Node passage.
"""

import uxsim.order_control_tvt_mp_candidate_binding_transfer as binding_transfer
import uxsim.order_control_tvt_mp_candidate_unbound_fcfs_transfer as unbound_transfer
from uxsim.order_control_baseline_collector import OrderControlBaselineCollector
from uxsim.order_control_baseline_downstream_boundary import (
    OrderControlBaselineDownstreamBoundaryNodeResult,
    OrderControlBaselineDownstreamBoundaryOutlinkResult,
)
from uxsim.order_control_tvt_mp_candidate_local_state import (
    build_tvt_mp_candidate_local_state,
)
from uxsim.order_control_tvt_mp_candidate_local_virtual_calculation import (
    initialize_tvt_mp_candidate_local_virtual_calculation_state,
    run_tvt_mp_candidate_local_virtual_calculation,
)
from uxsim.order_control_tvt_mp_concrete_buyer_candidate_set import (
    OrderControlTvtMpConcreteBuyerCandidateSet,
)
from uxsim.order_control_tvt_mp_local_binding_rank_sequence import (
    OrderControlTvtMpLocalBindingPartition,
    OrderControlTvtMpLocalBindingRankSequence,
    OrderControlTvtMpLocalBindingRankVisit,
    OrderControlTvtMpLocalBindingRouteOrigin,
    OrderControlTvtMpLocalBindingTradeRole,
)
from uxsim.uxsim import World


NODE_NAME = "center"
BASELINE_TIMESTEP_T = 10
INLINK_NAME = "north_to_center"
U_TURN_OUTLINK_NAME = "center_to_north"

# Physical queue on north_to_center. Binding rank follows this FIFO order.
# The unbound vehicle is behind both binding vehicles, so it becomes the
# inlink head only after the binding scan has moved them.
VEHICLE_SPECS = (
    {
        "name": "veh_buyer",
        "dest": "east",
        "route_name": "center_to_east",
        "binding": True,
        "role": OrderControlTvtMpLocalBindingTradeRole.BUYER,
    },
    {
        "name": "veh_seller",
        "dest": "south",
        "route_name": "center_to_south",
        "binding": True,
        "role": OrderControlTvtMpLocalBindingTradeRole.SELLER,
    },
    {
        "name": "veh_unbound",
        "dest": "west",
        "route_name": "center_to_west",
        "binding": False,
        "role": None,
    },
)


def _new_cross_world():
    """Cross with a prohibited U-turn outlink and three legal outlinks."""
    world = World(
        name="tvt_mp_candidate_local_transfer_identity_audit",
        deltan=1,
        tmax=120,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    world.addNode("north", 0.0, 1.0)
    world.addNode("east", 1.0, 0.0)
    world.addNode("south", 0.0, -1.0)
    world.addNode("west", -1.0, 0.0)
    world.addNode(
        NODE_NAME,
        0.0,
        0.0,
        order_control_eligible=True,
        order_control_type="time_value",
        flow_capacity=10.0,
        number_of_lanes=1,
        prohibit_immediate_u_turn=True,
    )
    link_args = {
        "length": 200,
        "free_flow_speed": 20,
        "number_of_lanes": 1,
    }
    # Registration order is the outlink order copied into the local state.
    link_pairs = (
        ("north_to_center", "north", NODE_NAME),
        ("center_to_north", NODE_NAME, "north"),
        ("east_to_center", "east", NODE_NAME),
        ("center_to_east", NODE_NAME, "east"),
        ("south_to_center", "south", NODE_NAME),
        ("center_to_south", NODE_NAME, "south"),
        ("west_to_center", "west", NODE_NAME),
        ("center_to_west", NODE_NAME, "west"),
    )
    for link_name, start_name, end_name in link_pairs:
        world.addLink(link_name, start_name, end_name, **link_args)
    return world


def _place_arrived_vehicle(world, vehicle, inlink, route_link):
    """Put one running vehicle at the downstream end of an inlink."""
    vehicle.link = inlink
    vehicle.state = "run"
    vehicle.x = inlink.length
    vehicle.x_old = inlink.length
    vehicle.x_next = inlink.length
    vehicle.v = 4.0
    vehicle.lane = 0
    vehicle.leader = None
    vehicle.follower = None
    vehicle.route_next_link = route_link
    vehicle.link_arrival_time = 5.0
    vehicle.move_remain = 2.0
    vehicle.flag_waiting_for_trip_end = 0
    vehicle.vot_true = 1.0
    world.VEHICLES_RUNNING[vehicle.name] = vehicle
    vehicle.begin_order_control_visit_on_link_entry()
    current_visit = vehicle.order_control_current_visit
    current_visit["arrival_time"] = 1.0
    current_visit["arrival_tiebreaker"] = 0.1


def _register_snapshot(collector, vehicle, *, route_name, binding):
    visit = vehicle.order_control_current_visit
    collector.register_snapshot_visit(
        vehicle_name=vehicle.name,
        vehicle_id=vehicle.id,
        node_name=NODE_NAME,
        inlink_name=vehicle.link.name,
        visit_id=visit["visit_id"],
        was_arrived_at_snapshot=True,
        baseline_arrival_timestep=8,
        arrival_tiebreaker=0.1,
        route_next_link_name=route_name,
        baseline_passage_timestep=None,
    )
    if binding:
        record = collector.prepare_baseline_passage_recording(
            vehicle_name=vehicle.name,
            visit_id=visit["visit_id"],
            node_name=NODE_NAME,
        )
        collector.apply_baseline_passage_result(
            record,
            BASELINE_TIMESTEP_T,
            record.route_next_link_name,
        )


def _binding_visit(vehicle, *, rank, route_name, role):
    current_visit = vehicle.order_control_current_visit
    return OrderControlTvtMpLocalBindingRankVisit(
        visit_key=(vehicle.name, current_visit["visit_id"]),
        vehicle_id=vehicle.id,
        binding_partition=(
            OrderControlTvtMpLocalBindingPartition.TRADE_SCOPE_OF_THIS_CANDIDATE
        ),
        binding_rank=rank,
        route_next_link_name=route_name,
        route_origin=(
            OrderControlTvtMpLocalBindingRouteOrigin.BASELINE_PHYSICAL_PASSAGE_ROUTE
        ),
        inlink_name=INLINK_NAME,
        baseline_arrival_timestep=8,
        arrival_tiebreaker=0.1,
        trade_role=role,
    )


def _open_local_capacities(local_state):
    """Give the copied Node and its links room for the three queued vehicles."""
    node = local_state.target_node
    node.flow_capacity_remain = 10.0
    node.order_control_clearance_timesteps = 0
    node.last_order_control_inlink = None
    node.last_order_control_entry_timestep = None
    for link in local_state.inlinks + local_state.outlinks:
        link.capacity_out_remain = 10.0
        link.capacity_in_remain = 10.0


def _prepare_local_calculation():
    """Real World at T, then the official local-state copy."""
    world = _new_cross_world()
    created = {}
    for spec in VEHICLE_SPECS:
        created[spec["name"]] = world.addVehicle(
            "north",
            spec["dest"],
            0,
            name=spec["name"],
        )
    if not getattr(world, "finalized", 0):
        world.finalize_scenario()
    for link in world.LINKS:
        link.update()
    world.T = BASELINE_TIMESTEP_T

    center = world.get_node(NODE_NAME)
    inlink = world.get_link(INLINK_NAME)
    collector = OrderControlBaselineCollector()
    binding_visits = []
    buyer_keys = []
    placed = []
    for spec in VEHICLE_SPECS:
        vehicle = created[spec["name"]]
        route_link = world.get_link(spec["route_name"])
        _place_arrived_vehicle(world, vehicle, inlink, route_link)
        inlink.vehicles.append(vehicle)
        center.incoming_vehicles.append(vehicle)
        placed.append(vehicle)
        _register_snapshot(
            collector,
            vehicle,
            route_name=spec["route_name"],
            binding=spec["binding"],
        )
        if spec["binding"]:
            visit = _binding_visit(
                vehicle,
                rank=len(binding_visits) + 1,
                route_name=spec["route_name"],
                role=spec["role"],
            )
            binding_visits.append(visit)
            if spec["role"] is OrderControlTvtMpLocalBindingTradeRole.BUYER:
                buyer_keys.append(visit.visit_key)

    # FIFO leader links. vehicles[0] is the physical head.
    placed[0].follower = placed[1]
    placed[1].leader = placed[0]
    placed[1].follower = placed[2]
    placed[2].leader = placed[1]

    visits = tuple(binding_visits)
    sequence = OrderControlTvtMpLocalBindingRankSequence(
        node_name=NODE_NAME,
        baseline_timestep_T=BASELINE_TIMESTEP_T,
        concrete_buyer_candidate_set=OrderControlTvtMpConcreteBuyerCandidateSet(
            buyers_sorted=tuple(buyer_keys),
        ),
        confirmed_before_this_baseline_visits=(),
        preconfirmed_by_this_baseline_visits=(),
        trade_scope_of_this_candidate_visits=visits,
        outside_trade_scope_inside_k_fixed_visits=(),
        visits_in_binding_order=visits,
        k_last_buyer=1,
        k_decision_window=len(visits),
        k_fixed=len(visits),
    )
    local_state = build_tvt_mp_candidate_local_state(world, sequence)
    _open_local_capacities(local_state)
    return world, local_state, collector


def _downstream_boundary(local_state):
    """One zero-outflow boundary row per copied outlink, in local-state order."""
    outlink_results = []
    for outlink in local_state.outlinks:
        outlink_results.append(
            OrderControlBaselineDownstreamBoundaryOutlinkResult(
                outlink_name=outlink.name,
                terminal_node_name=outlink.end_node.name,
                active_timestep_count=0,
                transferred_vehicle_count=0,
            )
        )
    return OrderControlBaselineDownstreamBoundaryNodeResult(
        node_name=NODE_NAME,
        outlink_results=tuple(outlink_results),
    )


def _install_transfer_recorders(monkeypatch, records):
    """Wrap both import-time references. Restore them when the test ends."""
    original_binding = binding_transfer._transfer_one_vehicle_like_uxsim
    original_unbound = unbound_transfer._transfer_one_vehicle_like_uxsim

    def _record_after_success(kind, original):
        def wrapped(*, target_node, local_world, local_vehicle, inlink, outlink):
            original(
                target_node=target_node,
                local_world=local_world,
                local_vehicle=local_vehicle,
                inlink=inlink,
                outlink=outlink,
            )
            records.append(
                {
                    "kind": kind,
                    "local_vehicle": local_vehicle,
                    "inlink": inlink,
                    "outlink": outlink,
                    "target_node": target_node,
                    "local_world": local_world,
                    "vehicle_name": local_vehicle.name,
                    "virtual_timestep": local_world.T,
                    "passage_time_seconds": local_world.T * local_world.DELTAT,
                    "prohibit_immediate_u_turn": (
                        target_node.prohibit_immediate_u_turn
                    ),
                    "is_immediate_u_turn": target_node.is_immediate_u_turn(
                        inlink,
                        outlink,
                    ),
                }
            )

        return wrapped

    monkeypatch.setattr(
        binding_transfer,
        "_transfer_one_vehicle_like_uxsim",
        _record_after_success("binding", original_binding),
    )
    monkeypatch.setattr(
        unbound_transfer,
        "_transfer_one_vehicle_like_uxsim",
        _record_after_success("unbound", original_unbound),
    )


def _assert_link_identity(record, real_world, local_state):
    """The transfer arguments are this local World's own Node and Links."""
    local_world = record["local_world"]
    inlink = record["inlink"]
    outlink = record["outlink"]
    target_node = record["target_node"]

    assert local_world is local_state.local_world
    assert local_world is not real_world
    assert target_node is local_state.target_node
    assert local_world.get_node(target_node.name) is target_node
    assert target_node is not real_world.get_node(target_node.name)

    assert inlink.end_node is target_node
    assert outlink.start_node is target_node
    assert local_world.get_link(inlink.name) is inlink
    assert local_world.get_link(outlink.name) is outlink
    assert target_node.inlinks[inlink.name] is inlink
    assert target_node.outlinks[outlink.name] is outlink
    assert inlink is not real_world.get_link(inlink.name)
    assert outlink is not real_world.get_link(outlink.name)

    assert record["prohibit_immediate_u_turn"] is True
    assert target_node.prohibit_immediate_u_turn is True
    assert record["is_immediate_u_turn"] is False
    assert target_node.is_immediate_u_turn(inlink, outlink) is False
    assert record["local_vehicle"].name == record["vehicle_name"]


def _production_transfer_counts(result):
    """Count successful binding keys and unbound records from the loop result.

    One successful ``_transfer_one_vehicle_like_uxsim`` call appends one
    binding visit key, or one unbound transfer record. Boundary removals are
    stored on ``outlink_boundary_result`` and are not included here.
    """
    binding_count = 0
    unbound_count = 0
    for timestep_result in result.timestep_results:
        binding_count += len(
            timestep_result.binding_transfer_result.transferred_binding_visit_keys
        )
        unbound_count += len(
            timestep_result.unbound_fcfs_result.transferred_vehicle_records
        )
    return binding_count, unbound_count


def test_candidate_local_transfers_keep_link_identity_and_exclude_immediate_u_turn(
    monkeypatch,
):
    """Successful local transfers use local Link objects and are not U-turns."""
    real_world, local_state, collector = _prepare_local_calculation()
    records = []
    _install_transfer_recorders(monkeypatch, records)

    state = initialize_tvt_mp_candidate_local_virtual_calculation_state(
        local_state,
        collector,
        _downstream_boundary(local_state),
        2,
    )
    result = run_tvt_mp_candidate_local_virtual_calculation(state)

    local_world = local_state.local_world
    inlink = local_world.get_link(INLINK_NAME)
    u_turn_outlink = local_world.get_link(U_TURN_OUTLINK_NAME)
    assert local_state.target_node.is_immediate_u_turn(inlink, u_turn_outlink) is True

    binding_records = [
        record for record in records if record["kind"] == "binding"
    ]
    unbound_records = [
        record for record in records if record["kind"] == "unbound"
    ]
    prohibited_records = [
        record for record in records if record["is_immediate_u_turn"] is True
    ]

    assert len(binding_records) >= 1
    assert len(unbound_records) >= 1
    assert len(records) >= 2
    assert len(prohibited_records) == 0

    production_binding_count, production_unbound_count = _production_transfer_counts(
        result
    )
    assert len(binding_records) == production_binding_count
    assert len(unbound_records) == production_unbound_count

    for record in records:
        _assert_link_identity(record, real_world, local_state)
        assert record["inlink"] is inlink
        assert record["outlink"] is not u_turn_outlink
        assert record["kind"] in ("binding", "unbound")

    assert {record["vehicle_name"] for record in binding_records} == {
        "veh_buyer",
        "veh_seller",
    }
    assert [record["vehicle_name"] for record in unbound_records] == ["veh_unbound"]
