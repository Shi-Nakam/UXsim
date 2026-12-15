"""
RANK_LEDGER_FORMAL_ROUTE fallback and immediate U-turn checks.

These tests connect partition-1 binding construction to Candidate new-arrival
route application. They do not run a full baseline fork or a long simulation.
"""

from __future__ import annotations

from types import MappingProxyType

import pytest

from uxsim import Vehicle, World
from uxsim.order_control_baseline_downstream_boundary import (
    OrderControlBaselineDownstreamBoundaryResult,
)
from uxsim.order_control_baseline_driver import OrderControlBaselineForkResult
from uxsim.order_control_tvt_arrived_undetermined_confirmation import (
    OrderControlTvtArrivedUndeterminedConfirmationResult,
    OrderControlTvtNodeArrivedUndeterminedConfirmationResult,
)
from uxsim.order_control_tvt_baseline_alignment import (
    OrderControlTvtSnapshotUndeterminedAlignmentResult,
)
from uxsim.order_control_tvt_baseline_fork_alignment import (
    OrderControlTvtBaselineForkAlignmentResult,
)
from uxsim.order_control_tvt_candidate_visit_set import (
    OrderControlTvtCandidateVisitSetResult,
    OrderControlTvtCandidateVisitSetStatus,
    OrderControlTvtNodeCandidateVisitSetResult,
)
from uxsim.order_control_tvt_inlink_candidate_physical_order import (
    OrderControlTvtInlinkCandidatePhysicalOrderSetResult,
    OrderControlTvtNodeInlinkCandidatePhysicalOrderResult,
)
from uxsim.order_control_tvt_leading_nonparticipating_confirmation import (
    OrderControlTvtLeadingNonparticipatingConfirmationResult,
    OrderControlTvtNodeLeadingNonparticipatingConfirmationResult,
)
from uxsim.order_control_tvt_mp_candidate_binding_transfer import (
    OrderControlTvtMpBindingTransferScanResult,
    OrderControlTvtMpBindingTransferStopReason,
    initialize_tvt_mp_candidate_binding_transfer_state,
)
from uxsim.order_control_tvt_mp_candidate_local_state import (
    OrderControlTvtMpBindingVisitLocalVehiclePair,
    OrderControlTvtMpCandidateLocalState,
)
from uxsim.order_control_tvt_mp_candidate_local_vehicle_advance import (
    advance_tvt_mp_candidate_local_vehicles_and_register_new_arrivals,
    initialize_tvt_mp_candidate_local_vehicle_advance_state,
)
from uxsim.order_control_tvt_mp_candidate_virtual_time import (
    OrderControlTvtMpCandidateVirtualTimeState,
)
from uxsim.order_control_tvt_mp_concrete_buyer_candidate_set import (
    OrderControlTvtMpConcreteBuyerCandidateSet,
    OrderControlTvtMpConcreteBuyerCandidateSetResult,
    OrderControlTvtNodeMpConcreteBuyerCandidateSetResult,
)
from uxsim.order_control_tvt_mp_fifo_inspection import (
    OrderControlTvtMpCandidateFifoInspectionResult,
    OrderControlTvtMpFifoInspectionSetResult,
    OrderControlTvtNodeMpFifoInspectionResult,
)
from uxsim.order_control_tvt_mp_general_trade_rank import (
    OrderControlTvtMpGeneralTradeRankResult,
    OrderControlTvtMpGeneralTradeRankSetResult,
    OrderControlTvtNodeMpGeneralTradeRankResult,
)
from uxsim.order_control_tvt_mp_local_binding_rank_sequence import (
    OrderControlTvtMpLocalBindingRankSequence,
    OrderControlTvtMpLocalBindingRouteOrigin,
    build_tvt_mp_local_binding_rank_sequence,
)
from uxsim.order_control_tvt_node_rank_state import (
    OrderControlTvtConfirmResult,
    OrderControlTvtNodeRankState,
)
from uxsim.order_control_tvt_right_of_entry_selection import (
    OrderControlTvtNodeRightOfEntrySelectionResult,
    OrderControlTvtRightOfEntrySelectionResult,
    OrderControlTvtRightOfEntrySelectionStatus,
)


NODE_NAME = "B"
INLINK_NAME = "A_to_B"
LEGAL_OUTLINK_NAME = "B_to_C"
U_TURN_OUTLINK_NAME = "B_to_A"
BASELINE_TIMESTEP_T = 0


class _Collector:
    """Minimal collector that returns fixed visit snapshots."""

    def __init__(self, records: dict[tuple[str, int], dict]) -> None:
        self.records = records

    def get_baseline_visit_snapshot(self, vehicle_name: str, visit_id: int):
        record = self.records.get((vehicle_name, visit_id))
        if record is None:
            return None
        return dict(record)


def _link_kwargs():
    # One free-flow step of length 20 m reaches the end of a 20 m link.
    return {"length": 20.0, "free_flow_speed": 20.0, "jam_density": 0.2}


def _visit_record(
    vehicle_name: str,
    visit_id: int,
    *,
    vehicle_id: int,
    route_next_link_name: str | None,
    was_arrived_at_snapshot: bool,
    baseline_passage_route_next_link_name: str | None = None,
    baseline_passage_timestep: int | None = None,
) -> dict:
    """
    One collector snapshot used by binding construction.

    For the formal-fallback case, arrival and passage routes stay None.
    baseline_arrival_timestep and arrival_tiebreaker are still numbers because
    _binding_visit_from_snapshot requires them when it builds the binding visit.
    Those numbers are not treated as a saved outlink name.
    """
    record = {
        "vehicle_name": vehicle_name,
        "vehicle_id": vehicle_id,
        "node_name": NODE_NAME,
        "inlink_name": INLINK_NAME,
        "visit_id": visit_id,
        "was_arrived_at_snapshot": was_arrived_at_snapshot,
        "baseline_arrival_timestep": 0,
        "arrival_tiebreaker": 0.0,
        "route_next_link_name": route_next_link_name,
        "baseline_passage_timestep": baseline_passage_timestep,
        "baseline_passage_route_next_link_name": (
            baseline_passage_route_next_link_name
        ),
    }
    return record


def _confirm_formal(
    rank_state: OrderControlTvtNodeRankState,
    visit_key: tuple[str, int],
    formal_route_name: str,
) -> None:
    rank_state.register_undetermined_visit(visit_key)
    rank_state.confirm_visits_and_formal_target_node_routes_atomically(
        [(visit_key, formal_route_name)],
        frozenset({LEGAL_OUTLINK_NAME, U_TURN_OUTLINK_NAME}),
    )


def _trade_rank_result() -> OrderControlTvtMpGeneralTradeRankResult:
    buyers = (("buy", 1),)
    sellers = (("sell", 1),)
    trade_order = (("buy", 1), ("sell", 1))
    return OrderControlTvtMpGeneralTradeRankResult(
        concrete_buyer_candidate_set=OrderControlTvtMpConcreteBuyerCandidateSet(
            buyers_sorted=buyers,
        ),
        buyers_sorted=buyers,
        sellers_sorted=sellers,
        nonparticipating_visits_sorted=(),
        last_buyer_rank=2,
        trade_scope=trade_order,
        trade_order=trade_order,
        trade_rank_by_visit_key={
            ("buy", 1): 1,
            ("sell", 1): 2,
        },
    )


def _build_fifo_chain(
    *,
    rank_state: OrderControlTvtNodeRankState,
    collector: _Collector,
    k_confirmed_before: int,
):
    """
    Build the confirmation / FIFO objects that
    build_tvt_mp_local_binding_rank_sequence reads.

    Trade-scope visits buy and sell exist only as collector records for the
    builder. They are not placed in the Candidate advance World.
    """
    trade_rank_result = _trade_rank_result()
    alignment = OrderControlTvtSnapshotUndeterminedAlignmentResult(
        node_name=NODE_NAME,
        resolved_undetermined_visits=(),
        unresolved_undetermined_visits=(),
        unregistered_collector_visit_keys=(),
    )
    fork_result = OrderControlBaselineForkResult(
        collector=collector,  # type: ignore[arg-type]
        target_node_names=(NODE_NAME,),
        baseline_timestep_T=BASELINE_TIMESTEP_T,
        configured_horizon_steps=6,
        fork_steps_executed=6,
        final_fork_timestep=BASELINE_TIMESTEP_T + 6,
        registered_visit_count=1,
        inlink_physical_orders=(),
        downstream_boundary_result=OrderControlBaselineDownstreamBoundaryResult(
            node_results=(),
        ),
    )
    alignment_fork = OrderControlTvtBaselineForkAlignmentResult(
        fork_result=fork_result,
        alignment_results=(alignment,),
    )
    arrived = OrderControlTvtArrivedUndeterminedConfirmationResult(
        alignment_fork_result=alignment_fork,
        node_confirmation_results=(
            OrderControlTvtNodeArrivedUndeterminedConfirmationResult(
                node_name=NODE_NAME,
                confirmed_arrived_visit_keys=(),
                confirm_result=OrderControlTvtConfirmResult(
                    k_confirmed_before=k_confirmed_before,
                    k_confirmed_after=k_confirmed_before,
                    newly_confirmed_count=0,
                ),
            ),
        ),
    )
    remaining_keys = (("buy", 1), ("sell", 1))
    leading = OrderControlTvtLeadingNonparticipatingConfirmationResult(
        arrived_confirmation_result=arrived,
        node_confirmation_results=(
            OrderControlTvtNodeLeadingNonparticipatingConfirmationResult(
                node_name=NODE_NAME,
                decision_window_visit_keys=remaining_keys,
                confirmed_leading_nonparticipating_visit_keys=(),
                remaining_decision_window_visit_keys=remaining_keys,
                confirm_result=OrderControlTvtConfirmResult(
                    k_confirmed_before=k_confirmed_before,
                    k_confirmed_after=k_confirmed_before,
                    newly_confirmed_count=0,
                ),
            ),
        ),
    )
    right_of_entry = OrderControlTvtRightOfEntrySelectionResult(
        leading_confirmation_result=leading,
        node_selection_results=(
            OrderControlTvtNodeRightOfEntrySelectionResult(
                node_name=NODE_NAME,
                selection_status=OrderControlTvtRightOfEntrySelectionStatus.SELECTED,
                right_of_entry_visit_key=("buy", 1),
                k_confirmed_before=k_confirmed_before,
            ),
        ),
    )
    candidate_visit_set = OrderControlTvtCandidateVisitSetResult(
        right_of_entry_selection_result=right_of_entry,
        max_tvt_candidate_visit_count=2,
        node_candidate_set_results=(
            OrderControlTvtNodeCandidateVisitSetResult(
                node_name=NODE_NAME,
                build_status=(
                    OrderControlTvtCandidateVisitSetStatus.BASELINE_INFORMATION_COMPLETE
                ),
                right_of_entry_visit_key=("buy", 1),
                right_of_entry_baseline_passage_timestep=12,
                k_confirmed_before=k_confirmed_before,
                p_minus_one_eligible_visit_count_before_limit=2,
                candidate_visits=(),
            ),
        ),
    )
    inlink_result = OrderControlTvtInlinkCandidatePhysicalOrderSetResult(
        candidate_visit_set_result=candidate_visit_set,
        node_inlink_candidate_physical_order_results=(
            OrderControlTvtNodeInlinkCandidatePhysicalOrderResult(
                node_name=NODE_NAME,
                build_status=(
                    OrderControlTvtCandidateVisitSetStatus.BASELINE_INFORMATION_COMPLETE
                ),
                inlink_candidate_physical_orders=(),
            ),
        ),
    )
    concrete_node = OrderControlTvtNodeMpConcreteBuyerCandidateSetResult(
        node_name=NODE_NAME,
        build_status=OrderControlTvtCandidateVisitSetStatus.BASELINE_INFORMATION_COMPLETE,
        buyer_candidate_inlink_prefix_results=(),
        concrete_buyer_candidate_sets=(trade_rank_result.concrete_buyer_candidate_set,),
    )
    concrete_set_result = OrderControlTvtMpConcreteBuyerCandidateSetResult(
        inlink_candidate_physical_order_result=inlink_result,
        node_concrete_buyer_candidate_set_results=(concrete_node,),
    )
    trade_set = OrderControlTvtMpGeneralTradeRankSetResult(
        concrete_buyer_candidate_set_result=concrete_set_result,
        node_trade_rank_results=(
            OrderControlTvtNodeMpGeneralTradeRankResult(
                node_name=NODE_NAME,
                build_status=(
                    OrderControlTvtCandidateVisitSetStatus.BASELINE_INFORMATION_COMPLETE
                ),
                candidate_trade_rank_results=(trade_rank_result,),
            ),
        ),
    )
    candidate = OrderControlTvtMpCandidateFifoInspectionResult(
        general_trade_rank_result=trade_rank_result,
        preserves_inlink_fifo=True,
    )
    fifo_set = OrderControlTvtMpFifoInspectionSetResult(
        general_trade_rank_set_result=trade_set,
        node_fifo_inspection_results=(
            OrderControlTvtNodeMpFifoInspectionResult(
                node_name=NODE_NAME,
                build_status=(
                    OrderControlTvtCandidateVisitSetStatus.BASELINE_INFORMATION_COMPLETE
                ),
                candidate_fifo_inspection_results=(candidate,),
            ),
        ),
    )
    return fifo_set, candidate


def _build_partition1_sequence(
    *,
    vehicle_name: str,
    visit_id: int,
    vehicle_id: int,
    formal_route_name: str,
    baseline_passage_route_next_link_name: str | None = None,
    baseline_passage_timestep: int | None = None,
    arrival_route_next_link_name: str | None = None,
    was_arrived_at_snapshot: bool = False,
):
    """Build a binding sequence whose partition 1 visit is the named vehicle."""
    rank_state = OrderControlTvtNodeRankState(NODE_NAME)
    visit_key = (vehicle_name, visit_id)
    _confirm_formal(rank_state, visit_key, formal_route_name)
    formal_before = rank_state.formal_route_next_link_name(visit_key)

    partition1_record = _visit_record(
        vehicle_name,
        visit_id,
        vehicle_id=vehicle_id,
        route_next_link_name=arrival_route_next_link_name,
        was_arrived_at_snapshot=was_arrived_at_snapshot,
        baseline_passage_route_next_link_name=baseline_passage_route_next_link_name,
        baseline_passage_timestep=baseline_passage_timestep,
    )
    # Trade-scope stubs so the builder has a complete FIFO chain.
    buy_record = _visit_record(
        "buy",
        1,
        vehicle_id=9001,
        route_next_link_name=LEGAL_OUTLINK_NAME,
        was_arrived_at_snapshot=False,
        baseline_passage_route_next_link_name=LEGAL_OUTLINK_NAME,
        baseline_passage_timestep=1,
    )
    sell_record = _visit_record(
        "sell",
        1,
        vehicle_id=9002,
        route_next_link_name=LEGAL_OUTLINK_NAME,
        was_arrived_at_snapshot=True,
    )
    collector = _Collector(
        {
            visit_key: partition1_record,
            ("buy", 1): buy_record,
            ("sell", 1): sell_record,
        }
    )
    fifo_set, candidate = _build_fifo_chain(
        rank_state=rank_state,
        collector=collector,
        k_confirmed_before=1,
    )
    sequence = build_tvt_mp_local_binding_rank_sequence(
        fifo_set,
        candidate,
        rank_state,
    )
    return sequence, rank_state, formal_before, visit_key


def _make_world_with_unarrived_partition1_vehicle(name: str):
    """
    Small A-B-C World with one vehicle still on the inlink.

    The vehicle is not placed in incoming_vehicles. One Candidate advance step
    reaches the link end and runs the new-arrival path.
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
        NODE_NAME,
        1.0,
        0.0,
        order_control_type="time_value",
        order_control_eligible=True,
        prohibit_immediate_u_turn=True,
    )
    world.addNode("C", 2.0, 0.0)
    inlink = world.addLink(INLINK_NAME, "A", NODE_NAME, **_link_kwargs())
    outlink_back = world.addLink(U_TURN_OUTLINK_NAME, NODE_NAME, "A", **_link_kwargs())
    outlink_forward = world.addLink(
        LEGAL_OUTLINK_NAME,
        NODE_NAME,
        "C",
        **_link_kwargs(),
    )
    world.finalize_scenario(create_analyzer=False)

    for link in world.LINKS:
        link.cum_arrival = [0]
        link.cum_departure = [0]
        link.capacity_out_remain = 10
        link.capacity_in_remain = 10

    vehicle = Vehicle(world, "A", "C", 0, name="veh_partition1")
    vehicle.state = "run"
    vehicle.link = inlink
    vehicle.x = 0.0
    vehicle.x_old = 0.0
    vehicle.x_next = 0.0
    vehicle.v = 0.0
    vehicle.move_remain = 0.0
    vehicle.lane = 0
    vehicle.leader = None
    vehicle.follower = None
    vehicle.link_arrival_time = 0.0
    vehicle.flag_waiting_for_trip_end = 0
    inlink.vehicles.append(vehicle)
    # Running vehicles on a link are in VEHICLES_RUNNING during normal UXsim.
    # Vehicle.__init__ already registers VEHICLES_LIVING; advance checks both.
    world.VEHICLES_RUNNING[vehicle.name] = vehicle
    vehicle.record_successful_physical_link_entry()
    vehicle.begin_order_control_visit_on_link_entry()

    assert vehicle.order_control_current_visit is not None
    assert vehicle.order_control_current_visit["arrival_time"] is None
    assert vehicle not in node_b.incoming_vehicles

    return {
        "world": world,
        "node_b": node_b,
        "inlink": inlink,
        "outlink_back": outlink_back,
        "outlink_forward": outlink_forward,
        "vehicle": vehicle,
        "visit_id": vehicle.order_control_current_visit["visit_id"],
    }


def _candidate_state_for_partition1_arrival(prepared, partition1_visit):
    """Candidate local state that contains only the partition-1 binding visit."""
    world = prepared["world"]
    node_b = prepared["node_b"]
    vehicle = prepared["vehicle"]
    inlink = prepared["inlink"]
    outlinks = (prepared["outlink_back"], prepared["outlink_forward"])

    minimal_sequence = OrderControlTvtMpLocalBindingRankSequence(
        node_name=NODE_NAME,
        baseline_timestep_T=BASELINE_TIMESTEP_T,
        concrete_buyer_candidate_set=None,
        confirmed_before_this_baseline_visits=(partition1_visit,),
        preconfirmed_by_this_baseline_visits=(),
        trade_scope_of_this_candidate_visits=(),
        outside_trade_scope_inside_k_fixed_visits=(),
        visits_in_binding_order=(partition1_visit,),
        k_last_buyer=0,
        k_decision_window=0,
        k_fixed=0,
    )
    pair = OrderControlTvtMpBindingVisitLocalVehiclePair(
        binding_visit=partition1_visit,
        local_vehicle_name=vehicle.name,
        local_vehicle=vehicle,
    )
    local_state = OrderControlTvtMpCandidateLocalState(
        binding_rank_sequence=minimal_sequence,
        real_world_timestep_T=BASELINE_TIMESTEP_T,
        local_world=world,
        target_node_name=NODE_NAME,
        target_node=node_b,
        inlinks=(inlink,),
        outlinks=outlinks,
        local_vehicles=(vehicle,),
        inlink_local_vehicle_states=(),
        outlink_local_vehicle_states=(),
        incoming_local_vehicles=(),
        binding_visit_local_vehicle_pairs=(pair,),
        local_vehicle_by_real_vehicle_name=MappingProxyType({vehicle.name: vehicle}),
        real_vehicle_name_by_local_vehicle_name=MappingProxyType(
            {vehicle.name: vehicle.name}
        ),
        _real_vehicle_id_by_real_vehicle_name=MappingProxyType(
            {vehicle.name: vehicle.id}
        ),
    )
    return local_state


def _run_one_new_arrival_advance(local_state):
    """Run one production advance at virtual timestep T after an empty binding scan."""
    virtual_time = OrderControlTvtMpCandidateVirtualTimeState(
        local_state,
        BASELINE_TIMESTEP_T,
    )
    binding_state = initialize_tvt_mp_candidate_binding_transfer_state(virtual_time)
    advance_state = initialize_tvt_mp_candidate_local_vehicle_advance_state(
        binding_state
    )
    empty_scan = OrderControlTvtMpBindingTransferScanResult(
        node_name=NODE_NAME,
        virtual_timestep=BASELINE_TIMESTEP_T,
        transferred_binding_visit_keys=(),
        temporarily_skipped_visits=(),
        stop_reason=(
            OrderControlTvtMpBindingTransferStopReason.BINDING_SEQUENCE_COMPLETED
        ),
        stopped_binding_visit_key=None,
    )
    return advance_tvt_mp_candidate_local_vehicles_and_register_new_arrivals(
        advance_state,
        empty_scan,
    )


def test_a_legal_formal_fallback_is_used_on_candidate_new_arrival():
    """Partition 1 with no baseline routes uses a legal formal route on arrival."""
    prepared = _make_world_with_unarrived_partition1_vehicle("formal_fallback_legal")
    vehicle = prepared["vehicle"]
    sequence, rank_state, formal_before, visit_key = _build_partition1_sequence(
        vehicle_name=vehicle.name,
        visit_id=prepared["visit_id"],
        vehicle_id=vehicle.id,
        formal_route_name=LEGAL_OUTLINK_NAME,
    )

    assert len(sequence.confirmed_before_this_baseline_visits) == 1
    partition1_visit = sequence.confirmed_before_this_baseline_visits[0]
    assert partition1_visit.visit_key == visit_key
    assert (
        partition1_visit.route_origin
        is OrderControlTvtMpLocalBindingRouteOrigin.RANK_LEDGER_FORMAL_ROUTE
    )
    assert partition1_visit.route_next_link_name == LEGAL_OUTLINK_NAME
    assert rank_state.formal_route_next_link_name(visit_key) == formal_before
    assert formal_before == LEGAL_OUTLINK_NAME

    local_state = _candidate_state_for_partition1_arrival(prepared, partition1_visit)
    assert vehicle not in prepared["node_b"].incoming_vehicles

    result = _run_one_new_arrival_advance(local_state)

    assert vehicle.name in result.newly_arrived_vehicle_names
    assert vehicle in prepared["node_b"].incoming_vehicles
    assert vehicle.route_next_link is prepared["outlink_forward"]
    assert vehicle.route_next_link.name == LEGAL_OUTLINK_NAME
    assert vehicle.route_next_link is not prepared["outlink_back"]
    assert rank_state.formal_route_next_link_name(visit_key) == formal_before


def test_b_prohibited_formal_fallback_stops_on_candidate_new_arrival():
    """Partition 1 prohibited formal route stops on arrival and is not replaced."""
    prepared = _make_world_with_unarrived_partition1_vehicle(
        "formal_fallback_prohibited"
    )
    vehicle = prepared["vehicle"]
    node_b = prepared["node_b"]
    sequence, rank_state, formal_before, visit_key = _build_partition1_sequence(
        vehicle_name=vehicle.name,
        visit_id=prepared["visit_id"],
        vehicle_id=vehicle.id,
        formal_route_name=U_TURN_OUTLINK_NAME,
    )

    partition1_visit = sequence.confirmed_before_this_baseline_visits[0]
    assert (
        partition1_visit.route_origin
        is OrderControlTvtMpLocalBindingRouteOrigin.RANK_LEDGER_FORMAL_ROUTE
    )
    assert partition1_visit.route_next_link_name == U_TURN_OUTLINK_NAME
    assert partition1_visit.route_next_link_name != LEGAL_OUTLINK_NAME
    assert rank_state.formal_route_next_link_name(visit_key) == U_TURN_OUTLINK_NAME

    local_state = _candidate_state_for_partition1_arrival(prepared, partition1_visit)
    x_before = vehicle.x
    incoming_before = list(node_b.incoming_vehicles)
    had_route_before = hasattr(vehicle, "route_next_link")
    route_before = getattr(vehicle, "route_next_link", None)

    with pytest.raises(RuntimeError) as exc_info:
        _run_one_new_arrival_advance(local_state)

    message = str(exc_info.value)
    assert "prohibited immediate U-turn" in message
    assert vehicle.name in message
    assert INLINK_NAME in message
    assert U_TURN_OUTLINK_NAME in message
    assert "not replaced" in message
    assert LEGAL_OUTLINK_NAME not in message

    # Restore contract: advance rolls the copied World back after the error.
    assert vehicle.x == x_before
    assert list(node_b.incoming_vehicles) == incoming_before
    assert vehicle not in node_b.incoming_vehicles
    if had_route_before:
        assert vehicle.route_next_link is route_before
        assert vehicle.route_next_link is not prepared["outlink_forward"]
        assert vehicle.route_next_link is not prepared["outlink_back"]
    else:
        assert not hasattr(vehicle, "route_next_link")
    assert rank_state.formal_route_next_link_name(visit_key) == formal_before
    assert formal_before == U_TURN_OUTLINK_NAME


def test_c_baseline_passage_route_is_preferred_over_past_formal_route():
    """A baseline passage route wins over a past formal U-turn name."""
    sequence, rank_state, formal_before, visit_key = _build_partition1_sequence(
        vehicle_name="veh_priority",
        visit_id=1,
        vehicle_id=42,
        formal_route_name=U_TURN_OUTLINK_NAME,
        baseline_passage_route_next_link_name=LEGAL_OUTLINK_NAME,
        baseline_passage_timestep=3,
        arrival_route_next_link_name=None,
        was_arrived_at_snapshot=False,
    )

    partition1_visit = sequence.confirmed_before_this_baseline_visits[0]
    assert partition1_visit.visit_key == visit_key
    assert partition1_visit.route_next_link_name == LEGAL_OUTLINK_NAME
    assert (
        partition1_visit.route_origin
        is OrderControlTvtMpLocalBindingRouteOrigin.BASELINE_PHYSICAL_PASSAGE_ROUTE
    )
    assert partition1_visit.route_next_link_name != U_TURN_OUTLINK_NAME
    assert rank_state.formal_route_next_link_name(visit_key) == formal_before
    assert formal_before == U_TURN_OUTLINK_NAME


def test_d_baseline_route_choice_is_not_bound_to_past_formal_route():
    """Live route_next_link_choice keeps a legal outlink when formal is a U-turn."""
    world = World(
        name="baseline_formal_independence",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
        hard_deterministic_mode=False,
    )
    world.addNode("A", 0.0, 0.0)
    node_b = world.addNode(
        NODE_NAME,
        1.0,
        0.0,
        order_control_type="time_value",
        order_control_eligible=True,
        prohibit_immediate_u_turn=True,
    )
    world.addNode("C", 2.0, 0.0)
    inlink = world.addLink(INLINK_NAME, "A", NODE_NAME, **_link_kwargs())
    world.addLink(U_TURN_OUTLINK_NAME, NODE_NAME, "A", **_link_kwargs())
    outlink_forward = world.addLink(
        LEGAL_OUTLINK_NAME,
        NODE_NAME,
        "C",
        **_link_kwargs(),
    )
    world.finalize_scenario(create_analyzer=False)

    vehicle = Vehicle(world, "A", "C", 0, name="veh_baseline_choice")
    vehicle.state = "run"
    vehicle.link = inlink
    vehicle.x = 0.0
    vehicle.record_successful_physical_link_entry()
    vehicle.begin_order_control_visit_on_link_entry()
    visit_id = vehicle.order_control_current_visit["visit_id"]
    visit_key = (vehicle.name, visit_id)

    rank_state = OrderControlTvtNodeRankState(NODE_NAME)
    _confirm_formal(rank_state, visit_key, U_TURN_OUTLINK_NAME)
    world.order_control_tvt_rank_states_by_node_name = {NODE_NAME: rank_state}
    formal_before = rank_state.formal_route_next_link_name(visit_key)
    assert formal_before == U_TURN_OUTLINK_NAME

    vehicle.route_next_link_choice()

    assert vehicle.route_next_link is outlink_forward
    assert vehicle.route_next_link.name == LEGAL_OUTLINK_NAME
    assert vehicle.route_next_link.name != U_TURN_OUTLINK_NAME
    assert rank_state.formal_route_next_link_name(visit_key) == formal_before
    assert node_b.prohibit_immediate_u_turn is True
