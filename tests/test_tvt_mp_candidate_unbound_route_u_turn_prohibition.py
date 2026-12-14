"""
U-turn checks for unbound vehicles in a TVT-MP Candidate local scan.

Each test calls scan_and_transfer_tvt_mp_unbound_fcfs_vehicles_at_current_timestep.
The scan uses a small real World, collector, and candidate state. It does not
run a full Candidate simulation.
"""

from types import MappingProxyType

import pytest

from uxsim import Vehicle, World
from uxsim.order_control_baseline_collector import OrderControlBaselineCollector
from uxsim.order_control_tvt_mp_candidate_binding_transfer import (
    OrderControlTvtMpBindingTransferScanResult,
    OrderControlTvtMpBindingTransferStopReason,
    initialize_tvt_mp_candidate_binding_transfer_state,
)
from uxsim.order_control_tvt_mp_candidate_local_state import (
    OrderControlTvtMpCandidateLocalState,
)
from uxsim.order_control_tvt_mp_candidate_unbound_fcfs_transfer import (
    OrderControlTvtMpUnboundTemporarySkipReason,
    initialize_tvt_mp_candidate_unbound_fcfs_transfer_state,
    scan_and_transfer_tvt_mp_unbound_fcfs_vehicles_at_current_timestep,
)
from uxsim.order_control_tvt_mp_candidate_virtual_time import (
    OrderControlTvtMpCandidateVirtualTimeState,
)
from uxsim.order_control_tvt_mp_local_binding_rank_sequence import (
    OrderControlTvtMpLocalBindingRankSequence,
)


def _link_kwargs():
    return {"length": 100.0, "free_flow_speed": 20.0, "jam_density": 0.2}


def _prepare_unbound_scan(
    *,
    name,
    prohibit_immediate_u_turn,
    route_kind,
    saved_route_name,
    outlink_end_node_names,
    inlink_is_self_loop,
    capacity_in_remain_by_outlink_name,
    blocked_entry_outlink_name,
    real_vehicle_id,
):
    """Build one arrived unbound vehicle and the objects the production scan needs."""
    world = World(
        name=name,
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    node_a = world.addNode("A", 0.0, 0.0)
    node_b = world.addNode(
        "B",
        1.0,
        0.0,
        prohibit_immediate_u_turn=prohibit_immediate_u_turn,
    )
    world.addNode("Dest", 3.0, 0.0)
    end_nodes = {"A": node_a, "B": node_b}
    for end_name in outlink_end_node_names:
        if end_name not in end_nodes:
            end_nodes[end_name] = world.addNode(end_name, 2.0, 1.0)

    if inlink_is_self_loop:
        inlink = world.addLink("B_to_B", "B", "B", **_link_kwargs())
    else:
        inlink = world.addLink("A_to_B", "A", "B", **_link_kwargs())

    outlinks = {}
    for end_name in outlink_end_node_names:
        outlink_name = "B_to_" + end_name
        outlinks[outlink_name] = world.addLink(
            outlink_name,
            "B",
            end_name,
            **_link_kwargs(),
        )

    world.finalize_scenario(create_analyzer=False)

    # Normal simulation appends current-timestep cumulative entries before transfer.
    # This test calls the scan directly at virtual T=0, so we set that one element here.
    for link in world.LINKS:
        link.cum_arrival = [0]
        link.cum_departure = [0]
        link.capacity_out_remain = 10
        link.capacity_in_remain = 10
    for outlink_name, remain in capacity_in_remain_by_outlink_name.items():
        outlinks[outlink_name].capacity_in_remain = remain

    vehicle = Vehicle(world, inlink.start_node.name, "Dest", 0, name="veh_unbound")
    vehicle.state = "run"
    vehicle.link = inlink
    vehicle.x = 0
    vehicle.v = 0
    vehicle.move_remain = 0
    vehicle.follower = None
    vehicle.link_arrival_time = 0
    inlink.vehicles.append(vehicle)
    node_b.incoming_vehicles.append(vehicle)
    vehicle.order_control_current_visit = {
        "visit_id": 1,
        "node": node_b,
        "arrival_time": 0,
        "arrival_tiebreaker": 0.0,
    }

    if blocked_entry_outlink_name is not None:
        blocked_outlink = outlinks[blocked_entry_outlink_name]
        blocker = Vehicle(world, "A", "Dest", 0, name="veh_blocker")
        blocker.x = 0
        blocker.link = blocked_outlink
        blocked_outlink.vehicles.append(blocker)

    collector = OrderControlBaselineCollector()
    if route_kind == "virtual":
        collector.register_snapshot_visit(
            vehicle_name=vehicle.name,
            vehicle_id=real_vehicle_id,
            node_name="B",
            inlink_name=inlink.name,
            visit_id=1,
            was_arrived_at_snapshot=False,
            baseline_arrival_timestep=None,
            arrival_tiebreaker=None,
            route_next_link_name=None,
            baseline_passage_timestep=None,
        )
    elif route_kind == "baseline_arrival":
        collector.register_snapshot_visit(
            vehicle_name=vehicle.name,
            vehicle_id=real_vehicle_id,
            node_name="B",
            inlink_name=inlink.name,
            visit_id=1,
            was_arrived_at_snapshot=False,
            baseline_arrival_timestep=None,
            arrival_tiebreaker=None,
            route_next_link_name=None,
            baseline_passage_timestep=None,
        )
        collector.record_baseline_arrival(
            vehicle_name=vehicle.name,
            visit_id=1,
            node_name="B",
            baseline_arrival_timestep=0,
            arrival_tiebreaker=0.0,
            route_next_link_name=saved_route_name,
        )
    else:
        collector.register_snapshot_visit(
            vehicle_name=vehicle.name,
            vehicle_id=real_vehicle_id,
            node_name="B",
            inlink_name=inlink.name,
            visit_id=1,
            was_arrived_at_snapshot=True,
            baseline_arrival_timestep=0,
            arrival_tiebreaker=0.0,
            route_next_link_name=saved_route_name,
            baseline_passage_timestep=None,
        )
        if route_kind == "physical":
            passage_record = collector.prepare_baseline_passage_recording(
                vehicle_name=vehicle.name,
                visit_id=1,
                node_name="B",
            )
            collector.apply_baseline_passage_result(
                passage_record,
                0,
                saved_route_name,
            )

    binding_sequence = OrderControlTvtMpLocalBindingRankSequence(
        node_name="B",
        baseline_timestep_T=0,
        concrete_buyer_candidate_set=None,
        confirmed_before_this_baseline_visits=(),
        preconfirmed_by_this_baseline_visits=(),
        trade_scope_of_this_candidate_visits=(),
        outside_trade_scope_inside_k_fixed_visits=(),
        visits_in_binding_order=(),
        k_last_buyer=0,
        k_decision_window=0,
        k_fixed=0,
    )
    local_state = OrderControlTvtMpCandidateLocalState(
        binding_rank_sequence=binding_sequence,
        real_world_timestep_T=0,
        local_world=world,
        target_node_name="B",
        target_node=node_b,
        inlinks=(inlink,),
        outlinks=tuple(outlinks.values()),
        local_vehicles=(vehicle,),
        inlink_local_vehicle_states=(),
        outlink_local_vehicle_states=(),
        incoming_local_vehicles=(vehicle,),
        binding_visit_local_vehicle_pairs=(),
        local_vehicle_by_real_vehicle_name=MappingProxyType({vehicle.name: vehicle}),
        real_vehicle_name_by_local_vehicle_name=MappingProxyType(
            {vehicle.name: vehicle.name}
        ),
        _real_vehicle_id_by_real_vehicle_name=MappingProxyType(
            {vehicle.name: real_vehicle_id}
        ),
    )
    virtual_time = OrderControlTvtMpCandidateVirtualTimeState(local_state, 0)
    binding_state = initialize_tvt_mp_candidate_binding_transfer_state(virtual_time)
    unbound_state = initialize_tvt_mp_candidate_unbound_fcfs_transfer_state(
        binding_state,
        collector,
    )
    binding_scan = OrderControlTvtMpBindingTransferScanResult(
        node_name="B",
        virtual_timestep=0,
        transferred_binding_visit_keys=(),
        temporarily_skipped_visits=(),
        stop_reason=OrderControlTvtMpBindingTransferStopReason.BINDING_SEQUENCE_COMPLETED,
        stopped_binding_visit_key=None,
    )
    return {
        "vehicle": vehicle,
        "node_b": node_b,
        "inlink": inlink,
        "outlinks": outlinks,
        "unbound_state": unbound_state,
        "binding_scan": binding_scan,
    }


def _scan(prepared):
    return scan_and_transfer_tvt_mp_unbound_fcfs_vehicles_at_current_timestep(
        prepared["unbound_state"],
        prepared["binding_scan"],
    )


def test_scan_transfers_legal_baseline_physical_saved_route():
    """A saved physical B→C is transferred. It is not a prohibited U-turn."""
    prepared = _prepare_unbound_scan(
        name="saved_legal",
        prohibit_immediate_u_turn=True,
        route_kind="physical",
        saved_route_name="B_to_C",
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    result = _scan(prepared)

    record = result.transferred_vehicle_records[0]
    assert record.outlink_name == "B_to_C"
    assert record.route_classification.value == "baseline_physical_passage_route"
    assert prepared["vehicle"].link is prepared["outlinks"]["B_to_C"]


def test_scan_stops_on_prohibited_baseline_physical_saved_u_turn():
    """A saved physical B→A stops the scan and does not transfer or fall back."""
    prepared = _prepare_unbound_scan(
        name="saved_illegal",
        prohibit_immediate_u_turn=True,
        route_kind="physical",
        saved_route_name="B_to_A",
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    with pytest.raises(RuntimeError) as exc_info:
        _scan(prepared)

    message = str(exc_info.value)
    assert "B" in message
    assert "veh_unbound" in message
    assert "A_to_B" in message
    assert "B_to_A" in message
    assert "baseline_physical_passage_route" in message
    assert "prohibited immediate U-turn" in message
    assert "not replaced" in message
    assert "deterministic virtual route" in message
    assert prepared["vehicle"] in prepared["node_b"].incoming_vehicles
    assert prepared["vehicle"].link is prepared["inlink"]


def test_scan_stops_on_prohibited_snapshot_fixed_saved_u_turn():
    """SNAPSHOT_FIXED_ROUTE uses the same saved-route stop, without substitution."""
    prepared = _prepare_unbound_scan(
        name="snapshot_illegal",
        prohibit_immediate_u_turn=True,
        route_kind="snapshot",
        saved_route_name="B_to_A",
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    with pytest.raises(RuntimeError) as exc_info:
        _scan(prepared)

    message = str(exc_info.value)
    assert "snapshot_fixed_route" in message
    assert "prohibited immediate U-turn" in message
    assert "not replaced" in message
    assert prepared["vehicle"].link is prepared["inlink"]


def test_scan_stops_on_prohibited_baseline_arrival_saved_u_turn():
    """BASELINE_ARRIVAL_ROUTE uses the same saved-route stop, without substitution."""
    prepared = _prepare_unbound_scan(
        name="arrival_illegal",
        prohibit_immediate_u_turn=True,
        route_kind="baseline_arrival",
        saved_route_name="B_to_A",
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    with pytest.raises(RuntimeError) as exc_info:
        _scan(prepared)

    message = str(exc_info.value)
    assert "baseline_arrival_route" in message
    assert "prohibited immediate U-turn" in message
    assert prepared["vehicle"].link is prepared["inlink"]


def test_scan_provisional_route_excludes_u_turn_and_keeps_vehicle_id_remainder():
    """B→A is omitted. The remainder uses only the remaining acceptable outlinks."""
    prepared = _prepare_unbound_scan(
        name="provisional_choice",
        prohibit_immediate_u_turn=True,
        route_kind="virtual",
        saved_route_name=None,
        outlink_end_node_names=("A", "C", "D"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=1,
    )

    result = _scan(prepared)

    record = result.transferred_vehicle_records[0]
    assert record.route_classification.value == "deterministic_virtual_route"
    assert "B_to_A" not in record.acceptable_outlink_names
    assert record.acceptable_outlink_names == ("B_to_C", "B_to_D")
    assert record.selection_index == 1 % len(record.acceptable_outlink_names)
    assert record.outlink_name == record.acceptable_outlink_names[record.selection_index]


def test_scan_stops_when_u_turn_removal_leaves_no_structural_legal_outlink():
    """Only B→A remains after prohibition, so this is not a temporary skip."""
    prepared = _prepare_unbound_scan(
        name="provisional_none",
        prohibit_immediate_u_turn=True,
        route_kind="virtual",
        saved_route_name=None,
        outlink_end_node_names=("A",),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    with pytest.raises(RuntimeError) as exc_info:
        _scan(prepared)

    message = str(exc_info.value)
    assert "veh_unbound" in message
    assert "A_to_B" in message
    assert "B" in message
    assert "immediate U-turn prohibition" in message
    assert "legal provisional outlink" in message
    assert "deterministic virtual route" in message
    assert "fallback" in message
    assert "acceptable_outlinks_empty" not in message
    assert prepared["vehicle"] in prepared["node_b"].incoming_vehicles
    assert prepared["vehicle"].link is prepared["inlink"]


def test_scan_skips_when_legal_outlink_has_no_inflow_capacity():
    """A structurally legal outlink with no inflow capacity stays a temporary skip."""
    prepared = _prepare_unbound_scan(
        name="capacity_empty",
        prohibit_immediate_u_turn=True,
        route_kind="virtual",
        saved_route_name=None,
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={"B_to_C": 0},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    result = _scan(prepared)

    assert result.transferred_vehicle_records == ()
    assert len(result.temporary_skips) == 1
    assert (
        result.temporary_skips[0].skip_reason
        is OrderControlTvtMpUnboundTemporarySkipReason.ACCEPTABLE_OUTLINKS_EMPTY
    )
    assert prepared["vehicle"] in prepared["node_b"].incoming_vehicles


def test_scan_skips_when_legal_outlink_has_no_entry_space():
    """A structurally legal outlink with no entry space stays a temporary skip."""
    prepared = _prepare_unbound_scan(
        name="entry_empty",
        prohibit_immediate_u_turn=True,
        route_kind="virtual",
        saved_route_name=None,
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name="B_to_C",
        real_vehicle_id=0,
    )

    result = _scan(prepared)

    assert result.transferred_vehicle_records == ()
    assert (
        result.temporary_skips[0].skip_reason
        is OrderControlTvtMpUnboundTemporarySkipReason.ACCEPTABLE_OUTLINKS_EMPTY
    )
    assert prepared["vehicle"].link is prepared["inlink"]


def test_scan_allows_saved_u_turn_when_prohibition_is_false():
    """A saved B→A is transferred when the node does not prohibit U-turns."""
    prepared = _prepare_unbound_scan(
        name="saved_allowed",
        prohibit_immediate_u_turn=False,
        route_kind="physical",
        saved_route_name="B_to_A",
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    result = _scan(prepared)

    assert result.transferred_vehicle_records[0].outlink_name == "B_to_A"


def test_scan_keeps_u_turn_in_provisional_candidates_when_prohibition_is_false():
    """With prohibition off, B→A stays in the id-ordered acceptable list."""
    prepared = _prepare_unbound_scan(
        name="provisional_allowed",
        prohibit_immediate_u_turn=False,
        route_kind="virtual",
        saved_route_name=None,
        outlink_end_node_names=("A", "C"),
        inlink_is_self_loop=False,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    result = _scan(prepared)

    record = result.transferred_vehicle_records[0]
    assert record.acceptable_outlink_names == ("B_to_A", "B_to_C")
    assert record.selection_index == 0
    assert record.outlink_name == "B_to_A"


def test_scan_self_loop_inlink_does_not_remove_provisional_outlinks():
    """A self-loop inlink is outside this U-turn check, so B→A stays selectable."""
    prepared = _prepare_unbound_scan(
        name="self_loop",
        prohibit_immediate_u_turn=True,
        route_kind="virtual",
        saved_route_name=None,
        outlink_end_node_names=("A",),
        inlink_is_self_loop=True,
        capacity_in_remain_by_outlink_name={},
        blocked_entry_outlink_name=None,
        real_vehicle_id=0,
    )

    result = _scan(prepared)

    record = result.transferred_vehicle_records[0]
    assert record.acceptable_outlink_names == ("B_to_A",)
    assert record.outlink_name == "B_to_A"
