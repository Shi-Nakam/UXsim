"""
TVT-MP Candidate local virtual calculation integration with U-turn prohibition.

This test builds a small cross intersection, runs the formal production path
World.exec_simulation -> run_tvt_mp_driver -> candidate local virtual
calculation, and checks research-output records for candidate formation,
candidate passage times, and real-World legal passage without immediate
U-turns.

It does not call candidate builders or local-calculation functions directly,
and it does not plant fake candidate state.
"""

from uxsim import World
from uxsim.order_control_tvt_mp_research_output import build_tvt_mp_research_output


# # # Immediate U-turn outlink for each central inlink (Node/Link identity via names).
U_TURN_OUTLINK_BY_INLINK = {
    "north_to_intersection": "intersection_to_north",
    "east_to_intersection": "intersection_to_east",
    "south_to_intersection": "intersection_to_south",
    "west_to_intersection": "intersection_to_west",
}

# # # Origin direction -> reverse outlink that would be an immediate U-turn at the center.
U_TURN_OUTLINK_BY_ORIGIN = {
    "north": "intersection_to_north",
    "east": "intersection_to_east",
    "south": "intersection_to_south",
    "west": "intersection_to_west",
}


def _link_kwargs():
    # Shorter than the 12-vehicle research runner so a small evaluation window works.
    return {
        "length": 100.0,
        "free_flow_speed": 20.0,
        "jam_density": 0.2,
        "number_of_lanes": 1,
    }


def _traveled_link_names(vehicle):
    names = []
    for _time_value, link_value in vehicle.log_t_link:
        if hasattr(link_value, "name"):
            names.append(link_value.name)
    return names


def _assert_no_immediate_u_turn_in_travel_log(vehicle):
    """Fail if an inlink to the center is followed by its reverse outlink."""
    names = _traveled_link_names(vehicle)
    for index in range(len(names) - 1):
        inlink_name = names[index]
        next_name = names[index + 1]
        u_turn_out = U_TURN_OUTLINK_BY_INLINK.get(inlink_name)
        if u_turn_out is not None and next_name == u_turn_out:
            raise AssertionError(
                f"Vehicle {vehicle.name} used prohibited immediate U-turn "
                f"{inlink_name} -> {next_name}. traveled={names}."
            )


def _assert_legal_center_passage(vehicle, *, origin):
    """Require a non-U-turn outlink from the center after the matching inlink."""
    names = _traveled_link_names(vehicle)
    inlink_name = f"{origin}_to_intersection"
    u_turn_out = U_TURN_OUTLINK_BY_ORIGIN[origin]
    assert inlink_name in names, (
        f"Vehicle {vehicle.name} never entered {inlink_name}. traveled={names}."
    )
    found_legal_out = False
    for index in range(len(names) - 1):
        if names[index] != inlink_name:
            continue
        next_name = names[index + 1]
        if next_name.startswith("intersection_to_") and next_name != u_turn_out:
            found_legal_out = True
            break
    assert found_legal_out is True, (
        f"Vehicle {vehicle.name} from {origin} never used a legal center outlink. "
        f"traveled={names}."
    )


def _build_small_cross_tvt_world():
    """Build a small cross with prohibit_immediate_u_turn on the center only."""
    evaluation_end = 50
    baseline_horizon = 20
    # Leave margin after evaluation_end so the last decision still has a full baseline.
    tmax = evaluation_end + baseline_horizon + 5

    world = World(
        name="tvt_mp_candidate_u_turn_integration",
        deltan=1,
        reaction_time=1,
        tmax=tmax,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )

    world.addNode("north", 0.0, 1.0)
    world.addNode("east", 1.0, 0.0)
    world.addNode("south", 0.0, -1.0)
    world.addNode("west", -1.0, 0.0)
    center = world.addNode(
        "intersection",
        0.0,
        0.0,
        prohibit_immediate_u_turn=True,
    )

    link_specs = (
        ("north_to_intersection", "north", "intersection"),
        ("intersection_to_north", "intersection", "north"),
        ("east_to_intersection", "east", "intersection"),
        ("intersection_to_east", "intersection", "east"),
        ("south_to_intersection", "south", "intersection"),
        ("intersection_to_south", "intersection", "south"),
        ("west_to_intersection", "west", "intersection"),
        ("intersection_to_west", "intersection", "west"),
    )
    for link_name, upstream, downstream in link_specs:
        world.addLink(link_name, upstream, downstream, **_link_kwargs())

    world.infer_order_control_eligible_nodes()
    world.set_order_control_for_nodes(
        ["intersection"],
        order_control_type="time_value",
        transaction_case=None,
    )
    world.order_control_tvt_evaluation_end_timestep = evaluation_end
    world.order_control_tvt_baseline_horizon_steps = baseline_horizon
    world.order_control_tvt_max_candidate_visit_count = 8

    assert center.prohibit_immediate_u_turn is True
    assert center.order_control_type == "time_value"
    assert center.order_control_eligible is True

    return world, evaluation_end, baseline_horizon


def _add_overlapping_participating_vehicles(world):
    """Add two waves of straight-through participating vehicles with mixed VOT.

    Roles are not assigned here. TVT-MP decides buyer/seller during the run.
    """
    # Wave 1: same departure from four approaches -> overlapping arrivals.
    wave_one = (
        ("veh_n1", "north", "south", 3, 5.0),
        ("veh_e1", "east", "west", 3, 0.4),
        ("veh_s1", "south", "north", 3, 4.5),
        ("veh_w1", "west", "east", 3, 0.5),
    )
    # Wave 2: denser competition a few timesteps later.
    wave_two = (
        ("veh_n2", "north", "east", 8, 3.0),
        ("veh_e2", "east", "south", 8, 0.6),
        ("veh_s2", "south", "west", 8, 2.5),
        ("veh_w2", "west", "north", 8, 0.7),
    )

    vehicles = []
    origin_by_name = {}
    for vehicle_name, origin, destination, departure, vot in wave_one + wave_two:
        vehicle = world.addVehicle(
            origin,
            destination,
            departure,
            name=vehicle_name,
            departure_time_is_time_step=1,
            vot_true=vot,
            vot_declared=vot,
            participates_in_order_exchange=True,
        )
        vehicles.append(vehicle)
        origin_by_name[vehicle_name] = origin
    return vehicles, origin_by_name


def test_tvt_mp_candidate_local_integration_preserves_u_turn_prohibition():
    """Formal TVT-MP path: candidate local calc runs; real World avoids U-turns.

    Checks research-output evidence that a selected candidate had a recorded
    candidate_passage_timestep (local virtual calculation passage), and that
    real-World travel logs use legal center outlinks only.
    """
    world, evaluation_end, baseline_horizon = _build_small_cross_tvt_world()
    vehicles, origin_by_name = _add_overlapping_participating_vehicles(world)

    world.finalize_scenario(create_analyzer=True)
    assert world.TSIZE > evaluation_end + baseline_horizon

    # Formal production entry: each timestep calls run_tvt_mp_driver when
    # evaluation_end is set, which may run candidate local virtual calculation.
    world.exec_simulation()

    center = world.get_node("intersection")
    assert center.prohibit_immediate_u_turn is True

    # A. Real-World legal passage and no immediate U-turn.
    for vehicle in vehicles:
        assert vehicle.state == "end", (
            f"Vehicle {vehicle.name} did not finish; state={vehicle.state!r}."
        )
        _assert_no_immediate_u_turn_in_travel_log(vehicle)
        _assert_legal_center_passage(
            vehicle,
            origin=origin_by_name[vehicle.name],
        )

    # Research output is built from the production wait registry after the run.
    research = build_tvt_mp_research_output(
        world,
        scenario_name="tvt_mp_candidate_u_turn_integration",
    )

    # B. Candidate formation / selection: at least one applied transaction.
    assert len(research.transactions) >= 1, (
        "No TVT-MP transaction was recorded. Candidate formation/selection was "
        "not confirmed for this demand pattern."
    )
    first_transaction = research.transactions[0]
    assert first_transaction.node_name == "intersection"
    assert first_transaction.buyer_visit_count >= 1
    assert first_transaction.seller_visit_count >= 1
    assert len(first_transaction.buyers_sorted) >= 1

    # C and D. Candidate local virtual calculation passage times on visit rows.
    assert len(research.visits) >= 1, (
        "No TVT-MP visit research rows. Candidate local passage was not recorded."
    )
    visits_with_candidate_passage = [
        visit
        for visit in research.visits
        if visit.candidate_passage_timestep is not None
    ]
    assert len(visits_with_candidate_passage) >= 1, (
        "No visit has candidate_passage_timestep. Candidate local virtual "
        "calculation passage was not confirmed."
    )

    roles_seen = {visit.role for visit in research.visits}
    assert "buyer" in roles_seen
    assert "seller" in roles_seen

    # E. Where production stores the predicted route for a trade visit, check
    # it is not the immediate U-turn outlink for that vehicle's origin.
    for visit in visits_with_candidate_passage:
        origin = origin_by_name.get(visit.vehicle_name)
        assert origin is not None, (
            f"Unexpected visit vehicle {visit.vehicle_name!r} not in the test fleet."
        )
        u_turn_out = U_TURN_OUTLINK_BY_ORIGIN[origin]
        assert visit.predicted_route_next_link_name != u_turn_out, (
            f"Visit {visit.vehicle_name}:{visit.visit_id} predicted route "
            f"{visit.predicted_route_next_link_name!r} is the immediate U-turn "
            f"outlink for origin {origin}."
        )
        if visit.formal_route_next_link_name is not None:
            assert visit.formal_route_next_link_name != u_turn_out, (
                f"Visit {visit.vehicle_name}:{visit.visit_id} formal route "
                f"{visit.formal_route_next_link_name!r} is the immediate U-turn "
                f"outlink for origin {origin}."
            )
        if visit.actual_route_next_link_name is not None:
            assert visit.actual_route_next_link_name != u_turn_out, (
                f"Visit {visit.vehicle_name}:{visit.visit_id} actual route "
                f"{visit.actual_route_next_link_name!r} is the immediate U-turn "
                f"outlink for origin {origin}."
            )
