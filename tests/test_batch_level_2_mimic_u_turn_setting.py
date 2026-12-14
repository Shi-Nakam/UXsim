"""
BATCH Level 2 formal mimic World: prohibit copy and Case E U-turn judgment.

These tests call production _build_mimic_world. They do not rebuild a hand-made
star network. Level 2 U-turn checks use the real-World link mapping.
"""

import pytest

from uxsim import World
from uxsim.order_control_batch_level_2_reference import (
    _build_mimic_world,
    _is_prohibited_immediate_u_turn_in_level_2,
    _require_fixed_route_not_prohibited_immediate_u_turn,
    _require_level_2_transfer_not_prohibited_immediate_u_turn,
    _structural_legal_outlinks_excluding_immediate_u_turn,
    estimate_order_control_batch_t_trigger_level_2_reference,
)


def _link_kwargs():
    return {
        "length": 100.0,
        "free_flow_speed": 20.0,
        "jam_density": 0.2,
        "number_of_lanes": 1,
    }


def _prepare_real_batch_world(
    *,
    name,
    prohibit_immediate_u_turn,
    parallel_back_count=1,
    include_self_loop=False,
):
    """Build one arrived trigger vehicle on a BATCH node with B→A and B→C."""
    world = World(
        name=name,
        deltan=1,
        tmax=100,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    world.addNode("A", 0.0, 0.0)
    world.addNode("D", 0.0, 1.0)
    node_b = world.addNode(
        "B",
        1.0,
        0.0,
        order_control_type="batch",
        order_control_eligible=True,
        batch_size=1,
        order_control_batch_t_trigger_level=1,
        prohibit_immediate_u_turn=prohibit_immediate_u_turn,
    )
    world.addNode("C", 2.0, 0.0)
    world.addNode("Dest", 3.0, 0.0)

    if include_self_loop:
        inlink = world.addLink("B_to_B", "B", "B", **_link_kwargs())
    else:
        inlink = world.addLink("A_to_B", "A", "B", **_link_kwargs())
    world.addLink("D_to_B", "D", "B", **_link_kwargs())

    outlinks_back = []
    for index in range(parallel_back_count):
        if parallel_back_count == 1:
            link_name = "B_to_A"
        else:
            link_name = f"B_to_A_{index}"
        outlinks_back.append(world.addLink(link_name, "B", "A", **_link_kwargs()))
    outlink_forward = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.finalize_scenario(create_analyzer=False)
    world.T = 10

    for link in world.LINKS:
        link.cum_arrival = [0]
        link.cum_departure = [0]
        link.capacity_out_remain = 10
        link.capacity_in_remain = 10

    vehicle = world.addVehicle("A", "Dest", 0, name="veh_trigger")
    vehicle.state = "run"
    vehicle.link = inlink
    vehicle.x = inlink.length
    vehicle.v = 0
    vehicle.move_remain = 0
    vehicle.follower = None
    vehicle.link_arrival_time = 0
    vehicle.route_next_link = outlink_forward
    vehicle.begin_order_control_visit_on_link_entry()
    vehicle.order_control_current_visit["arrival_time"] = 10.0
    vehicle.order_control_current_visit["arrival_tiebreaker"] = 0.1
    inlink.vehicles.append(vehicle)
    node_b.incoming_vehicles.append(vehicle)

    return {
        "world": world,
        "node_b": node_b,
        "vehicle": vehicle,
        "inlink": inlink,
        "outlinks_back": outlinks_back,
        "outlink_back": outlinks_back[0],
        "outlink_forward": outlink_forward,
    }


def _build_formal_mimic(prepared):
    """Call the production mimic-World builder used by Level 2."""
    return _build_mimic_world(
        prepared["node_b"],
        prepared["vehicle"],
        mimic_random_seed=0,
    )


def _level_2_mapping(mimic_bundle):
    """Real node and mimic→real link map from the formal mimic bundle."""
    node_maps = mimic_bundle["node_maps"]
    return {
        "real_node": node_maps["real_node"],
        "mimic_to_real_link": node_maps["mimic_to_real_link"],
    }


def test_mimic_node_copies_prohibit_immediate_u_turn_true():
    """Real Node True must become mimic Node True through _build_mimic_world."""
    prepared = _prepare_real_batch_world(
        name="mimic_u_turn_true",
        prohibit_immediate_u_turn=True,
    )
    assert prepared["node_b"].prohibit_immediate_u_turn is True

    mimic_bundle = _build_formal_mimic(prepared)
    mimic_node = mimic_bundle["mimic_node"]

    assert mimic_node is mimic_bundle["mimic_W"].get_node("B")
    assert mimic_node.prohibit_immediate_u_turn is True


def test_mimic_node_copies_prohibit_immediate_u_turn_false():
    """Real Node False must become mimic Node False through _build_mimic_world."""
    prepared = _prepare_real_batch_world(
        name="mimic_u_turn_false",
        prohibit_immediate_u_turn=False,
    )
    assert prepared["node_b"].prohibit_immediate_u_turn is False

    mimic_bundle = _build_formal_mimic(prepared)
    mimic_node = mimic_bundle["mimic_node"]

    assert mimic_node.prohibit_immediate_u_turn is False


def test_level_2_helper_prohibits_a_to_b_to_a_on_formal_mimic_when_true():
    """Case E: formal mimic A→B then B→A is prohibited via the real-World map."""
    prepared = _prepare_real_batch_world(
        name="mimic_u_turn_judgment_true",
        prohibit_immediate_u_turn=True,
    )
    mimic_bundle = _build_formal_mimic(prepared)
    mimic_world = mimic_bundle["mimic_W"]
    mimic_node = mimic_bundle["mimic_node"]
    mapping = _level_2_mapping(mimic_bundle)

    mimic_inlink = mimic_world.get_link("A_to_B")
    mimic_outlink_back = mimic_world.get_link("B_to_A")
    mimic_outlink_forward = mimic_world.get_link("B_to_C")

    assert mimic_inlink.end_node is mimic_node
    assert mimic_outlink_back.start_node is mimic_node
    assert mimic_outlink_forward.start_node is mimic_node
    # Star topology: mimic Node identity alone does not see the real U-turn.
    assert mimic_node.is_immediate_u_turn(mimic_inlink, mimic_outlink_back) is False
    assert (
        _is_prohibited_immediate_u_turn_in_level_2(
            mimic_node,
            mimic_inlink,
            mimic_outlink_back,
            real_node=mapping["real_node"],
            mimic_to_real_link=mapping["mimic_to_real_link"],
        )
        is True
    )
    assert (
        _is_prohibited_immediate_u_turn_in_level_2(
            mimic_node,
            mimic_inlink,
            mimic_outlink_forward,
            real_node=mapping["real_node"],
            mimic_to_real_link=mapping["mimic_to_real_link"],
        )
        is False
    )


def test_level_2_helper_allows_b_to_a_on_formal_mimic_when_false():
    """Case E: with prohibition off, formal mimic B→A is allowed."""
    prepared = _prepare_real_batch_world(
        name="mimic_u_turn_judgment_false",
        prohibit_immediate_u_turn=False,
    )
    mimic_bundle = _build_formal_mimic(prepared)
    mimic_world = mimic_bundle["mimic_W"]
    mimic_node = mimic_bundle["mimic_node"]
    mapping = _level_2_mapping(mimic_bundle)

    mimic_inlink = mimic_world.get_link("A_to_B")
    mimic_outlink_back = mimic_world.get_link("B_to_A")
    mimic_outlink_forward = mimic_world.get_link("B_to_C")

    assert mimic_node.prohibit_immediate_u_turn is False
    assert (
        _is_prohibited_immediate_u_turn_in_level_2(
            mimic_node,
            mimic_inlink,
            mimic_outlink_back,
            real_node=mapping["real_node"],
            mimic_to_real_link=mapping["mimic_to_real_link"],
        )
        is False
    )
    assert (
        _is_prohibited_immediate_u_turn_in_level_2(
            mimic_node,
            mimic_inlink,
            mimic_outlink_forward,
            real_node=mapping["real_node"],
            mimic_to_real_link=mapping["mimic_to_real_link"],
        )
        is False
    )


def test_level_2_helper_prohibits_all_parallel_b_to_a_on_formal_mimic():
    """Each parallel B→A mimic outlink maps to its own real outlink and is banned."""
    prepared = _prepare_real_batch_world(
        name="mimic_u_turn_parallel",
        prohibit_immediate_u_turn=True,
        parallel_back_count=2,
    )
    mimic_bundle = _build_formal_mimic(prepared)
    mimic_world = mimic_bundle["mimic_W"]
    mimic_node = mimic_bundle["mimic_node"]
    mapping = _level_2_mapping(mimic_bundle)

    mimic_inlink = mimic_world.get_link("A_to_B")
    for real_back in prepared["outlinks_back"]:
        mimic_back = mimic_world.get_link(real_back.name)
        assert (
            _is_prohibited_immediate_u_turn_in_level_2(
                mimic_node,
                mimic_inlink,
                mimic_back,
                real_node=mapping["real_node"],
                mimic_to_real_link=mapping["mimic_to_real_link"],
            )
            is True
        )

    structural = _structural_legal_outlinks_excluding_immediate_u_turn(
        mimic_node,
        mimic_inlink,
        real_node=mapping["real_node"],
        mimic_to_real_link=mapping["mimic_to_real_link"],
    )
    assert [link.name for link in structural] == ["B_to_C"]


def test_level_2_helper_does_not_prohibit_self_loop_via_real_node_check():
    """Self-loop inlinks stay outside prohibition via real Node.is_immediate_u_turn.

    Formal _build_mimic_world cannot currently host a self-loop (same link is both
    inlink and outlink, so the star builder would reuse one Link name). Case E still
    delegates to the real Node shared check, so this test uses that real World path
    with an identity mimic_to_real_link map.
    """
    prepared = _prepare_real_batch_world(
        name="mimic_u_turn_self_loop",
        prohibit_immediate_u_turn=True,
        include_self_loop=True,
    )
    real_node = prepared["node_b"]
    real_inlink = prepared["inlink"]
    real_outlink_back = prepared["outlink_back"]
    real_outlink_forward = prepared["outlink_forward"]
    identity_map = {
        real_inlink: real_inlink,
        real_outlink_back: real_outlink_back,
        real_outlink_forward: real_outlink_forward,
    }

    assert (
        _is_prohibited_immediate_u_turn_in_level_2(
            real_node,
            real_inlink,
            real_outlink_back,
            real_node=real_node,
            mimic_to_real_link=identity_map,
        )
        is False
    )
    assert (
        _is_prohibited_immediate_u_turn_in_level_2(
            real_node,
            real_inlink,
            real_outlink_forward,
            real_node=real_node,
            mimic_to_real_link=identity_map,
        )
        is False
    )


def test_level_2_helper_raises_when_required_mimic_link_missing_from_map():
    """Incomplete formal mapping must stop with RuntimeError, not fall back."""
    prepared = _prepare_real_batch_world(
        name="mimic_u_turn_missing_map",
        prohibit_immediate_u_turn=True,
    )
    mimic_bundle = _build_formal_mimic(prepared)
    mimic_world = mimic_bundle["mimic_W"]
    mimic_node = mimic_bundle["mimic_node"]
    mapping = _level_2_mapping(mimic_bundle)

    mimic_inlink = mimic_world.get_link("A_to_B")
    mimic_outlink_back = mimic_world.get_link("B_to_A")
    incomplete_map = dict(mapping["mimic_to_real_link"])
    del incomplete_map[mimic_outlink_back]

    with pytest.raises(RuntimeError, match="missing from mimic_to_real_link"):
        _is_prohibited_immediate_u_turn_in_level_2(
            mimic_node,
            mimic_inlink,
            mimic_outlink_back,
            real_node=mapping["real_node"],
            mimic_to_real_link=incomplete_map,
        )


def test_fixed_route_safety_stops_prohibited_u_turn_on_formal_mimic():
    """Fixed-route safety uses Case E on the formal mimic bundle."""
    prepared = _prepare_real_batch_world(
        name="mimic_fixed_u_turn_stop",
        prohibit_immediate_u_turn=True,
    )
    mimic_bundle = _build_formal_mimic(prepared)
    mimic_world = mimic_bundle["mimic_W"]
    mimic_node = mimic_bundle["mimic_node"]
    mapping = _level_2_mapping(mimic_bundle)
    mimic_vehicle = mimic_bundle["mimic_trigger"]

    with pytest.raises(RuntimeError, match="prohibited immediate U-turn"):
        _require_fixed_route_not_prohibited_immediate_u_turn(
            mimic_node,
            mimic_vehicle,
            mimic_world.get_link("A_to_B"),
            mimic_world.get_link("B_to_A"),
            real_node=mapping["real_node"],
            mimic_to_real_link=mapping["mimic_to_real_link"],
        )


def test_provisional_route_excludes_prohibited_u_turn_on_formal_mimic():
    """Provisional structural filter uses Case E on the formal mimic bundle."""
    prepared = _prepare_real_batch_world(
        name="mimic_provisional_u_turn_filter",
        prohibit_immediate_u_turn=True,
    )
    mimic_bundle = _build_formal_mimic(prepared)
    mimic_world = mimic_bundle["mimic_W"]
    mimic_node = mimic_bundle["mimic_node"]
    mapping = _level_2_mapping(mimic_bundle)

    structural = _structural_legal_outlinks_excluding_immediate_u_turn(
        mimic_node,
        mimic_world.get_link("A_to_B"),
        real_node=mapping["real_node"],
        mimic_to_real_link=mapping["mimic_to_real_link"],
    )
    assert [link.name for link in structural] == ["B_to_C"]


def test_final_transfer_defense_stops_prohibited_u_turn_on_formal_mimic():
    """Final transfer defense uses Case E on the formal mimic bundle."""
    prepared = _prepare_real_batch_world(
        name="mimic_transfer_u_turn_stop",
        prohibit_immediate_u_turn=True,
    )
    mimic_bundle = _build_formal_mimic(prepared)
    mimic_world = mimic_bundle["mimic_W"]
    mimic_node = mimic_bundle["mimic_node"]
    mapping = _level_2_mapping(mimic_bundle)
    mimic_vehicle = mimic_bundle["mimic_trigger"]

    with pytest.raises(RuntimeError, match="prohibited immediate U-turn"):
        _require_level_2_transfer_not_prohibited_immediate_u_turn(
            mimic_node,
            mimic_vehicle,
            mimic_world.get_link("A_to_B"),
            mimic_world.get_link("B_to_A"),
            real_node=mapping["real_node"],
            mimic_to_real_link=mapping["mimic_to_real_link"],
        )


def test_formal_level_2_estimate_transfers_legal_fixed_route_trigger():
    """Formal Level 2 entry: legal fixed B→C trigger transfers; real World stays intact.

    Traffic condition:
    - Node B with prohibit_immediate_u_turn=True
    - Trigger veh_trigger waits on A→B with fixed route B→C
    - B→A exists as the prohibited U-turn alternative
    - Snapshot time T=10, empty service queue, unassigned trigger
    """
    prepared = _prepare_real_batch_world(
        name="formal_level_2_legal_fixed_route",
        prohibit_immediate_u_turn=True,
    )
    real_node = prepared["node_b"]
    real_trigger = prepared["vehicle"]
    real_inlink = prepared["inlink"]
    real_outlink_back = prepared["outlink_back"]
    real_outlink_forward = prepared["outlink_forward"]

    assert real_node.prohibit_immediate_u_turn is True
    assert real_trigger.name == "veh_trigger"
    assert real_trigger.link is real_inlink
    assert real_inlink.name == "A_to_B"
    assert real_trigger.route_next_link is real_outlink_forward
    assert real_outlink_forward.name == "B_to_C"
    assert real_outlink_back.name == "B_to_A"
    assert real_trigger in real_node.incoming_vehicles
    assert real_trigger.get_order_control_batch_assignment(real_node) is None

    # Snapshot real-World state that the estimator must leave unchanged.
    real_link_before = real_trigger.link
    real_route_before = real_trigger.route_next_link
    real_incoming_before = list(real_node.incoming_vehicles)
    real_prohibit_before = real_node.prohibit_immediate_u_turn
    real_back_vehicles_before = list(real_outlink_back.vehicles)
    real_forward_vehicles_before = list(real_outlink_forward.vehicles)

    # Trigger is already waiting at the node, so one serve at offset 0 is enough.
    virtual_horizon = 0
    t_level_1 = 10

    result = estimate_order_control_batch_t_trigger_level_2_reference(
        real_node,
        real_trigger,
        t_level_1,
        virtual_horizon,
        mimic_random_seed=0,
    )

    assert result["resolved"] is True
    assert result["t_virtual_trigger"] is not None
    assert "veh_trigger" in result["vehicle_transfer_timesteps"]
    assert result["vehicle_transfer_timesteps"]["veh_trigger"] == result["t_virtual_trigger"]

    # Kind A fixed routes do not write virtual_outlink_choices; B→A must not appear.
    chosen_outlink_name = result["virtual_outlink_choices"].get("veh_trigger")
    assert chosen_outlink_name != "B_to_A"

    # Real World is a read-only snapshot for Level 2; physical state is unchanged.
    assert real_trigger.link is real_link_before
    assert real_trigger.route_next_link is real_route_before
    assert list(real_node.incoming_vehicles) == real_incoming_before
    assert real_node.prohibit_immediate_u_turn is real_prohibit_before
    assert real_node.prohibit_immediate_u_turn is True
    assert list(real_outlink_back.vehicles) == real_back_vehicles_before
    assert list(real_outlink_forward.vehicles) == real_forward_vehicles_before
    assert real_trigger in real_node.incoming_vehicles
    assert real_trigger.link is real_inlink
    assert real_trigger.route_next_link is real_outlink_forward


def _prepare_kind_b_ahead_of_trigger_world(*, name):
    """Build unarrived kind-B vehicle X ahead of arrived trigger Y on different inlinks.

    X: A→B, near the end, not yet at B, batch-assigned, first in the service queue.
        route_next_link is A→B itself, so production classifies X as kind B.

    Y: D→B, already waiting at B, unassigned trigger, fixed route B→C (kind A).

    Production appends Y's pseudo service unit after X's copied unit.
    """
    world = World(
        name=name,
        deltan=1,
        tmax=100,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    world.addNode("A", 0.0, 0.0)
    world.addNode("D", 0.0, 1.0)
    node_b = world.addNode(
        "B",
        1.0,
        0.0,
        order_control_type="batch",
        order_control_eligible=True,
        batch_size=1,
        order_control_batch_t_trigger_level=1,
        prohibit_immediate_u_turn=True,
    )
    world.addNode("C", 2.0, 0.0)
    world.addNode("Dest", 3.0, 0.0)

    inlink_a = world.addLink("A_to_B", "A", "B", **_link_kwargs())
    inlink_d = world.addLink("D_to_B", "D", "B", **_link_kwargs())
    outlink_back = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    outlink_forward = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.finalize_scenario(create_analyzer=False)
    world.T = 10

    for link in world.LINKS:
        link.cum_arrival = [0]
        link.cum_departure = [0]
        link.capacity_out_remain = 10
        link.capacity_in_remain = 10

    # Vehicle X: approaching B on A→B. Not in incoming_vehicles.
    # route_next_link is the current inlink, so the snapshot kind is B.
    vehicle_x = world.addVehicle("A", "Dest", 0, name="veh_x")
    vehicle_x.state = "run"
    vehicle_x.link = inlink_a
    vehicle_x.x = inlink_a.length - 1.0
    vehicle_x.x_old = vehicle_x.x
    vehicle_x.x_next = vehicle_x.x
    vehicle_x.v = 0
    vehicle_x.move_remain = 0
    vehicle_x.follower = None
    vehicle_x.leader = None
    vehicle_x.link_arrival_time = 0
    vehicle_x.route_next_link = inlink_a
    vehicle_x.begin_order_control_visit_on_link_entry()
    vehicle_x.assign_order_control_batch_to_current_visit(node_b, 0)
    inlink_a.vehicles.append(vehicle_x)

    visit_id_x = vehicle_x.order_control_current_visit["visit_id"]
    service_unit_x = {
        "batch_id": 0,
        "inlink": inlink_a,
        "vehicles": [vehicle_x],
        "visit_ids": [visit_id_x],
    }
    node_b.order_control_batch_service_queue.append(service_unit_x)

    # Vehicle Y: arrived trigger on D→B with fixed legal route B→C.
    vehicle_y = world.addVehicle("D", "Dest", 0, name="veh_trigger")
    vehicle_y.state = "run"
    vehicle_y.link = inlink_d
    vehicle_y.x = inlink_d.length
    vehicle_y.v = 0
    vehicle_y.move_remain = 0
    vehicle_y.follower = None
    vehicle_y.leader = None
    vehicle_y.link_arrival_time = 0
    vehicle_y.route_next_link = outlink_forward
    vehicle_y.begin_order_control_visit_on_link_entry()
    vehicle_y.order_control_current_visit["arrival_time"] = 10.0
    vehicle_y.order_control_current_visit["arrival_tiebreaker"] = 0.1
    inlink_d.vehicles.append(vehicle_y)
    node_b.incoming_vehicles.append(vehicle_y)

    return {
        "world": world,
        "node_b": node_b,
        "vehicle_x": vehicle_x,
        "vehicle_y": vehicle_y,
        "inlink_a": inlink_a,
        "inlink_d": inlink_d,
        "outlink_back": outlink_back,
        "outlink_forward": outlink_forward,
        "service_unit_x": service_unit_x,
    }


def test_level_2_api_contract_kind_b_excludes_prohibited_u_turn():
    """Level 2 API contract: kind B drops a prohibited U-turn on a planted snapshot.

    This test calls the formal Level 2 estimate API directly. It places unarrived
    vehicle X at the head of the existing BATCH service queue by hand.

    That snapshot is not one that normal transfer_batch() reaches for a new
    formation: when the queue head is unarrived, transfer_batch() does not start
    a new BATCH, so Level 2 is not launched from that path.

    Therefore this is not an end-to-end test of reachability through normal BATCH
    formation. It only checks the API contract: given this snapshot, the kind B
    provisional route excludes the prohibited U-turn (B→A) and chooses B→C.
    """
    prepared = _prepare_kind_b_ahead_of_trigger_world(
        name="formal_level_2_kind_b_u_turn",
    )
    real_node = prepared["node_b"]
    vehicle_x = prepared["vehicle_x"]
    vehicle_y = prepared["vehicle_y"]
    inlink_a = prepared["inlink_a"]
    inlink_d = prepared["inlink_d"]
    outlink_back = prepared["outlink_back"]
    outlink_forward = prepared["outlink_forward"]
    service_unit_x = prepared["service_unit_x"]

    assert real_node.prohibit_immediate_u_turn is True
    assert vehicle_x.name == "veh_x"
    assert vehicle_y.name == "veh_trigger"
    assert vehicle_x.link is inlink_a
    assert vehicle_y.link is inlink_d
    assert vehicle_x.route_next_link is inlink_a
    assert vehicle_y.route_next_link is outlink_forward
    assert vehicle_x not in real_node.incoming_vehicles
    assert vehicle_y in real_node.incoming_vehicles
    assert vehicle_x.get_order_control_batch_assignment(real_node) == 0
    assert vehicle_y.get_order_control_batch_assignment(real_node) is None
    assert list(real_node.order_control_batch_service_queue) == [service_unit_x]
    assert inlink_a.vehicles[0] is vehicle_x
    assert inlink_d.vehicles[0] is vehicle_y

    # Snapshot real-World state that the estimator must leave unchanged.
    x_link_before = vehicle_x.link
    x_route_before = vehicle_x.route_next_link
    y_link_before = vehicle_y.link
    y_route_before = vehicle_y.route_next_link
    incoming_before = list(real_node.incoming_vehicles)
    service_queue_before = list(real_node.order_control_batch_service_queue)
    x_batch_before = vehicle_x.get_order_control_batch_assignment(real_node)
    y_batch_before = vehicle_y.get_order_control_batch_assignment(real_node)
    prohibit_before = real_node.prohibit_immediate_u_turn
    link_vehicles_before = {
        link.name: list(link.vehicles) for link in real_node.W.LINKS
    }
    capacity_out_before = {
        link.name: link.capacity_out_remain for link in real_node.W.LINKS
    }
    capacity_in_before = {
        link.name: link.capacity_in_remain for link in real_node.W.LINKS
    }
    last_inlink_before = real_node.last_order_control_inlink
    last_entry_before = real_node.last_order_control_entry_timestep

    # Timeline with X one free-flow step from B and World clearance=1:
    # offset 0: X not arrived → STOP_QUEUE; then X arrives
    # offset 1: X transfers (kind B → B_to_C)
    # offset 2: Y blocked by clearance
    # offset 3: Y transfers and resolves Level 2
    # Use 5 so one short travel delay still fits in a small test.
    virtual_horizon = 5
    t_level_1 = 10

    result = estimate_order_control_batch_t_trigger_level_2_reference(
        real_node,
        vehicle_y,
        t_level_1,
        virtual_horizon,
        mimic_random_seed=0,
    )

    assert result["resolved"] is True
    assert result["t_virtual_trigger"] is not None

    transfer_times = result["vehicle_transfer_timesteps"]
    assert "veh_x" in transfer_times
    assert "veh_trigger" in transfer_times
    assert transfer_times["veh_x"] < transfer_times["veh_trigger"]
    assert transfer_times["veh_trigger"] == result["t_virtual_trigger"]

    # Kind B records the provisional choice; B→A must be excluded.
    assert "veh_x" in result["virtual_outlink_choices"]
    assert result["virtual_outlink_choices"]["veh_x"] == "B_to_C"
    assert result["virtual_outlink_choices"]["veh_x"] != "B_to_A"

    # Kind A trigger Y does not write a provisional choice record.
    assert "veh_trigger" not in result["virtual_outlink_choices"]

    # Real World remains a read-only snapshot.
    assert vehicle_x.link is x_link_before
    assert vehicle_x.route_next_link is x_route_before
    assert vehicle_y.link is y_link_before
    assert vehicle_y.route_next_link is y_route_before
    assert list(real_node.incoming_vehicles) == incoming_before
    assert list(real_node.order_control_batch_service_queue) == service_queue_before
    assert vehicle_x.get_order_control_batch_assignment(real_node) == x_batch_before
    assert vehicle_y.get_order_control_batch_assignment(real_node) == y_batch_before
    assert real_node.prohibit_immediate_u_turn is prohibit_before
    assert real_node.prohibit_immediate_u_turn is True
    for link in real_node.W.LINKS:
        assert list(link.vehicles) == link_vehicles_before[link.name]
        assert link.capacity_out_remain == capacity_out_before[link.name]
        assert link.capacity_in_remain == capacity_in_before[link.name]
    assert real_node.last_order_control_inlink is last_inlink_before
    assert real_node.last_order_control_entry_timestep == last_entry_before
    assert vehicle_x not in real_node.incoming_vehicles
    assert vehicle_y in real_node.incoming_vehicles
    assert vehicle_x.route_next_link is inlink_a
    assert vehicle_y.route_next_link is outlink_forward
    assert outlink_back.name == "B_to_A"
    assert outlink_forward.name == "B_to_C"
