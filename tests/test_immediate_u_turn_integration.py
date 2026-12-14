"""
Mode-level integration tests for immediate U-turn prohibition.

These tests use production simulation and virtual-calculation entry points.
They do not call Node.is_immediate_u_turn or route_next_link_choice alone.
"""

from uxsim import World
from uxsim.order_control_baseline_driver import run_snapshot_fixed_baseline_fork


def _link_kwargs():
    return {
        "length": 100.0,
        "free_flow_speed": 20.0,
        "jam_density": 0.2,
        "number_of_lanes": 1,
    }


def _traveled_link_names(vehicle):
    """Link names from the vehicle's route-level entry log."""
    names = []
    for _time_value, link_value in vehicle.log_t_link:
        if hasattr(link_value, "name"):
            names.append(link_value.name)
    return names


def _assert_legal_passage_without_u_turn(vehicle, *, u_turn_name, legal_name):
    names = _traveled_link_names(vehicle)
    assert legal_name in names, (
        f"Vehicle {vehicle.name} never entered legal outlink {legal_name}. "
        f"traveled={names}, state={vehicle.state}."
    )
    assert u_turn_name not in names, (
        f"Vehicle {vehicle.name} used prohibited U-turn {u_turn_name}. "
        f"traveled={names}."
    )


def _new_world(name, *, tmax, hard_deterministic_mode=False):
    return World(
        name=name,
        deltan=1,
        tmax=tmax,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
        hard_deterministic_mode=hard_deterministic_mode,
        duo_update_time=600,
    )


def test_normal_uxsim_integration_prohibits_immediate_u_turn():
    """Ordinary merge World.exec_simulation chooses B→C, not preferred B→A.

    Production entry: World.exec_simulation on a node with order_control_type none.
    After U-turn filtering only B→C remains, so the high B→A preference cannot
    revive the U-turn and no route-choice RNG draw is required.
    """
    world = _new_world("normal_uxsim_u_turn", tmax=80)
    world.addNode("A", 0.0, 0.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    world.addLink("A_to_B", "A", "B", **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", **_link_kwargs())
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_normal",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
    )

    world.exec_simulation()

    assert vehicle.state == "end"
    _assert_legal_passage_without_u_turn(
        vehicle,
        u_turn_name="B_to_A",
        legal_name="B_to_C",
    )
    assert "A_to_B" in _traveled_link_names(vehicle)


def test_signalized_uxsim_integration_prohibits_immediate_u_turn_on_green():
    """Signalized B with research signal=(59,0,59,0), offset 0, EW group 0.

    Production entry: World.exec_simulation. Phase starts at EW green. The
    vehicle must pass B→C and must not enter B→A.
    """
    signal_setting = [59, 0, 59, 0]
    world = _new_world("signalized_green_u_turn", tmax=80)
    world.addNode("A", 0.0, 0.0)
    world.addNode(
        "B",
        1.0,
        0.0,
        signal=signal_setting,
        signal_offset=0.0,
        prohibit_immediate_u_turn=True,
    )
    world.addNode("C", 2.0, 0.0)
    world.addNode("N", 1.0, 1.0)
    world.addNode("S", 1.0, -1.0)
    world.addLink("A_to_B", "A", "B", signal_group=0, **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", signal_group=0, **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", signal_group=0, **_link_kwargs())
    world.addLink("N_to_B", "N", "B", signal_group=2, **_link_kwargs())
    world.addLink("B_to_S", "B", "S", signal_group=2, **_link_kwargs())
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_signal_green",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
    )

    world.exec_simulation()

    assert vehicle.state == "end"
    _assert_legal_passage_without_u_turn(
        vehicle,
        u_turn_name="B_to_A",
        legal_name="B_to_C",
    )


def test_signalized_uxsim_integration_waits_on_red_then_passes_legal_outlink():
    """Offset 59 starts NS green, so the EW vehicle waits, then passes B→C.

    Waiting on red is not treated as a U-turn failure. After the EW phase
    returns, the vehicle uses B→C and never B→A.
    """
    signal_setting = [59, 0, 59, 0]
    world = _new_world("signalized_red_then_green", tmax=200)
    world.addNode("A", 0.0, 0.0)
    node_b = world.addNode(
        "B",
        1.0,
        0.0,
        signal=signal_setting,
        signal_offset=59.0,
        prohibit_immediate_u_turn=True,
    )
    world.addNode("C", 2.0, 0.0)
    world.addNode("N", 1.0, 1.0)
    world.addNode("S", 1.0, -1.0)
    world.addLink("A_to_B", "A", "B", signal_group=0, **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", signal_group=0, **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", signal_group=0, **_link_kwargs())
    world.addLink("N_to_B", "N", "B", signal_group=2, **_link_kwargs())
    world.addLink("B_to_S", "B", "S", signal_group=2, **_link_kwargs())
    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_signal_red",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
    )

    assert node_b.signal_phase == 2

    saw_red_wait_at_b = False
    while world.check_simulation_ongoing():
        world.exec_simulation(duration_t2=world.DELTAT)
        names = _traveled_link_names(vehicle)
        assert "B_to_A" not in names
        if vehicle in node_b.incoming_vehicles and "B_to_C" not in names:
            # Arrived at B while EW is not green. This wait is signal delay.
            if node_b.signal_phase != 0:
                saw_red_wait_at_b = True
        # Entering B_to_C is not trip end; keep running until the vehicle finishes.
        if vehicle.state == "end":
            break

    assert saw_red_wait_at_b is True
    assert "B_to_C" in _traveled_link_names(vehicle)
    assert "B_to_A" not in _traveled_link_names(vehicle)
    assert vehicle.state == "end"


def test_fcfs_integration_prohibits_immediate_u_turn_with_clearance():
    """FCFS production entry with default clearance keeps B→C and rejects B→A.

    Production entry: infer_order_control_eligible_nodes,
    set_order_control_for_nodes(..., fcfs), then World.exec_simulation.
    Clearance remains the World default of 1 timestep.
    """
    world = _new_world("fcfs_clearance_u_turn", tmax=120)
    world.addNode("A", 0.0, 0.0)
    world.addNode("D", 0.0, 1.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    world.addLink("A_to_B", "A", "B", **_link_kwargs())
    world.addLink("D_to_B", "D", "B", **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.infer_order_control_eligible_nodes()
    world.set_order_control_for_nodes(["B"], order_control_type="fcfs")
    node_b = world.get_node("B")
    assert node_b.order_control_type == "fcfs"
    assert node_b.order_control_clearance_timesteps == 1

    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_fcfs",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
    )

    world.exec_simulation()

    assert "B" in vehicle.order_control_node_arrival_times
    assert vehicle.state == "end"
    _assert_legal_passage_without_u_turn(
        vehicle,
        u_turn_name="B_to_A",
        legal_name="B_to_C",
    )
    assert vehicle.name in [
        veh.name for _time, veh in world.get_link("B_to_C").vehicles_enter_log.items()
    ]


def test_fcfs_integration_prohibits_immediate_u_turn_with_clearance_zero():
    """FCFS with clearance_timesteps=0 still never uses B→A.

    Production entry: set_order_control_clearance_timesteps(0),
    set_order_control_for_nodes(..., fcfs), World.exec_simulation.
    """
    world = _new_world("fcfs_clearance_zero_u_turn", tmax=120)
    world.addNode("A", 0.0, 0.0)
    world.addNode("D", 0.0, 1.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    world.addLink("A_to_B", "A", "B", **_link_kwargs())
    world.addLink("D_to_B", "D", "B", **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.infer_order_control_eligible_nodes()
    world.set_order_control_clearance_timesteps(0)
    world.set_order_control_for_nodes(["B"], order_control_type="fcfs")
    assert world.get_node("B").order_control_clearance_timesteps == 0

    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_fcfs_zero",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
    )

    world.exec_simulation()

    assert vehicle.state == "end"
    _assert_legal_passage_without_u_turn(
        vehicle,
        u_turn_name="B_to_A",
        legal_name="B_to_C",
    )


def test_batch_integration_prohibits_immediate_u_turn_through_service_queue():
    """BATCH formation and service-queue transfer use B→C, not B→A.

    Production entry: set_order_control_for_nodes(..., batch), then
    World.exec_simulation. Batch assignment on B proves the BATCH service
    path ran. Level 2 estimation is not required here.
    """
    world = _new_world("batch_service_u_turn", tmax=120)
    world.addNode("A", 0.0, 0.0)
    world.addNode("D", 0.0, 1.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    world.addLink("A_to_B", "A", "B", **_link_kwargs())
    world.addLink("D_to_B", "D", "B", **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.infer_order_control_eligible_nodes()
    world.set_order_control_for_nodes(
        ["B"],
        order_control_type="batch",
        batch_size=1,
        order_control_batch_t_trigger_level=1,
    )
    node_b = world.get_node("B")
    assert node_b.order_control_type == "batch"

    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_batch",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
    )

    world.exec_simulation()

    assert "B" in vehicle.order_control_batch_assignments
    assert vehicle.state == "end"
    _assert_legal_passage_without_u_turn(
        vehicle,
        u_turn_name="B_to_A",
        legal_name="B_to_C",
    )


def test_tvt_mp_real_world_integration_prohibits_immediate_u_turn():
    """TVT-MP real World.exec_simulation never uses B→A.

    Production entry: time_value order control, evaluation-end and baseline
    horizon fields, then World.exec_simulation. This checks real-World route
    choice and TVT physical transfer. It does not claim that a Candidate local
    calculation or a trade occurred.
    """
    world = _new_world("tvt_mp_real_u_turn", tmax=80)
    world.addNode("A", 0.0, 0.0)
    world.addNode("D", 0.0, 1.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    world.addLink("A_to_B", "A", "B", **_link_kwargs())
    world.addLink("D_to_B", "D", "B", **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.infer_order_control_eligible_nodes()
    world.set_order_control_for_nodes(
        ["B"],
        order_control_type="time_value",
        transaction_case=None,
    )
    world.order_control_tvt_evaluation_end_timestep = 40
    world.order_control_tvt_baseline_horizon_steps = 10
    world.order_control_tvt_max_candidate_visit_count = 4

    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_tvt",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
        vot_true=1.0,
        vot_declared=1.0,
        participates_in_order_exchange=True,
    )

    world.exec_simulation()

    assert vehicle.state == "end"
    _assert_legal_passage_without_u_turn(
        vehicle,
        u_turn_name="B_to_A",
        legal_name="B_to_C",
    )


def test_tvt_mp_baseline_fork_integration_preserves_u_turn_prohibition():
    """Formal baseline fork forward records B→C, never B→A.

    Production entry: run_snapshot_fixed_baseline_fork, which pickle-copies the
    real World and runs fork_W.exec_simulation for the horizon. The vehicle is
    not yet at B at the snapshot, so route choice and passage happen on the fork.
    """
    world = _new_world("tvt_mp_baseline_fork_u_turn", tmax=300)
    world.addNode("A", 0.0, 0.0)
    world.addNode("D", 0.0, 1.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    world.addNode("C", 2.0, 0.0)
    a_to_b = world.addLink("A_to_B", "A", "B", **_link_kwargs())
    world.addLink("D_to_B", "D", "B", **_link_kwargs())
    b_to_a = world.addLink("B_to_A", "B", "A", **_link_kwargs())
    b_to_c = world.addLink("B_to_C", "B", "C", **_link_kwargs())

    world.infer_order_control_eligible_nodes()
    world.set_order_control_for_nodes(
        ["B"],
        order_control_type="time_value",
        transaction_case=None,
    )
    world.order_control_tvt_evaluation_end_timestep = 80
    world.order_control_tvt_baseline_horizon_steps = 30
    world.order_control_tvt_max_candidate_visit_count = 4

    vehicle = world.addVehicle(
        "A",
        "C",
        0,
        name="veh_baseline_fork",
        route_pref={b_to_a: 100.0, b_to_c: 0.1},
        vot_true=1.0,
        vot_declared=1.0,
        participates_in_order_exchange=True,
    )

    while vehicle.link is None or vehicle.link.name != "A_to_B":
        assert world.check_simulation_ongoing()
        world.exec_simulation(duration_t2=world.DELTAT)

    # Use the natural simulation snapshot: on A_to_B and not yet arrived at B.
    node_b = world.get_node("B")
    current_visit = vehicle.order_control_current_visit
    assert vehicle.link is a_to_b
    assert vehicle.link.name == "A_to_B"
    assert vehicle.x < a_to_b.length
    assert vehicle not in node_b.incoming_vehicles
    assert current_visit is not None
    assert current_visit["node"] is node_b
    assert current_visit["arrival_time"] is None
    assert current_visit["arrival_tiebreaker"] is None

    result = run_snapshot_fixed_baseline_fork(
        world,
        target_node_names=["B"],
        baseline_horizon_steps=30,
    )

    assert result.registered_visit_count >= 1
    snapshot = result.collector.get_baseline_visit_snapshot(
        vehicle.name,
        vehicle.order_control_visit_id,
    )
    assert snapshot is not None
    assert snapshot["was_arrived_at_snapshot"] is False
    assert snapshot["baseline_arrival_timestep"] is not None
    assert snapshot["baseline_passage_timestep"] is not None
    assert snapshot["baseline_passage_route_next_link_name"] == "B_to_C"
    assert snapshot["baseline_passage_route_next_link_name"] != "B_to_A"
    assert world.get_node("B").prohibit_immediate_u_turn is True
    assert a_to_b.end_node.prohibit_immediate_u_turn is True


def test_prohibit_false_allows_immediate_u_turn_on_only_outlink():
    """With prohibition off, A→B→A remains the only outlink and is used.

    Production entry: World.exec_simulation. This is backward compatibility,
    not a claim that prohibition is active.
    """
    world = _new_world("prohibit_false_u_turn_allowed", tmax=80)
    world.addNode("A", 0.0, 0.0)
    world.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=False)
    world.addLink("A_to_B", "A", "B", **_link_kwargs())
    world.addLink("B_to_A", "B", "A", **_link_kwargs())
    vehicle = world.addVehicle("A", "A", 0, name="veh_allowed_u_turn")

    world.exec_simulation()

    names = _traveled_link_names(vehicle)
    assert "A_to_B" in names
    assert "B_to_A" in names
    assert vehicle.state == "end"
