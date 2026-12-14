"""
Unit tests for immediate U-turn prohibition (implementation units 1–2).

Each test builds a small World and checks one production contract directly.
No full simulation runs.
"""

import pytest

from uxsim import Vehicle, World


def _link_kwargs():
    return {"length": 100.0, "free_flow_speed": 20.0, "jam_density": 0.2}


def test_immediate_u_turn_node_setting_defaults_and_validates_bool():
    """Node attribute default False; True when set; non-bool raises ValueError."""
    W = World(
        name="node_setting",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    default_node = W.addNode("N_default", 0.0, 0.0)
    assert default_node.prohibit_immediate_u_turn is False

    true_node = W.addNode("N_true", 1.0, 0.0, prohibit_immediate_u_turn=True)
    assert true_node.prohibit_immediate_u_turn is True

    with pytest.raises(ValueError) as exc_info:
        W.addNode("N_bad", 2.0, 0.0, prohibit_immediate_u_turn=1)
    message = str(exc_info.value)
    assert "prohibit_immediate_u_turn" in message
    assert "bool" in message


def test_is_immediate_u_turn_uses_node_relationships_and_excludes_self_loop():
    """Common judgment via node identity; parallel B→A links; self-loop inlink is not U-turn."""
    W = World(
        name="common_judgment",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("B_off", 1.0, 1.0, prohibit_immediate_u_turn=False)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    A_to_B_off = W.addLink("A_to_B_off", "A", "B_off", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_off_to_A = W.addLink("B_off_to_A", "B_off", "A", **_link_kwargs())
    B_to_A_alt = W.addLink("B_to_A_alt", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())
    B_to_B = W.addLink("B_to_B", "B", "B", **_link_kwargs())
    A_to_C = W.addLink("A_to_C", "A", "C", **_link_kwargs())

    node_b = W.NODES_NAME_DICT["B"]
    node_b_off = W.NODES_NAME_DICT["B_off"]

    assert node_b.is_immediate_u_turn(A_to_B, B_to_A) is True
    assert node_b.is_immediate_u_turn(A_to_B, B_to_A_alt) is True
    assert node_b.is_immediate_u_turn(A_to_B, B_to_C) is False
    assert node_b.is_immediate_u_turn(A_to_B, A_to_C) is False
    assert node_b.is_immediate_u_turn(B_to_B, B_to_A) is False
    assert node_b_off.is_immediate_u_turn(A_to_B_off, B_off_to_A) is False


def test_route_next_link_choice_excludes_u_turn_and_uses_no_attempt_for_one_legal_candidate():
    """High preference on prohibited U-turn still selects the one legal outlink; no attempt bump."""
    W = World(
        name="one_legal",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
        hard_deterministic_mode=False,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())

    veh = Vehicle(
        W,
        "A",
        "C",
        0,
        name="veh_one_legal",
        route_pref={B_to_A: 100.0, B_to_C: 0.1},
    )
    veh.link = A_to_B
    veh.state = "run"
    veh.current_link_route_choice_attempt_count = 0

    veh.route_next_link_choice()

    assert veh.route_next_link is B_to_C
    assert veh.current_link_route_choice_attempt_count == 0


def test_route_next_link_choice_fails_when_u_turn_removal_leaves_no_legal_candidate():
    """After U-turn removal leaves zero outlinks: ValueError, no route_next_link, no attempt."""
    W = World(
        name="zero_legal",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())

    veh = Vehicle(W, "A", "C", 0, name="veh_zero_legal")
    veh.link = A_to_B
    veh.state = "run"
    veh.current_link_route_choice_attempt_count = 0
    assert not hasattr(veh, "route_next_link")

    with pytest.raises(ValueError) as exc_info:
        veh.route_next_link_choice()

    msg = str(exc_info.value)
    assert "veh_zero_legal" in msg
    assert "A_to_B" in msg
    assert "B" in msg
    assert "immediate U-turn prohibition" in msg
    assert "current_link_route_choice_attempt_count is not increased" in msg
    assert veh.current_link_route_choice_attempt_count == 0
    if hasattr(veh, "route_next_link"):
        assert veh.route_next_link is not B_to_A


def test_links_prefer_does_not_restore_prohibited_u_turn():
    """links_prefer cannot revive a prohibited U-turn when another legal outlink exists."""
    W = World(
        name="prefer_no_uturn",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())

    veh = Vehicle(
        W,
        "A",
        "C",
        0,
        name="veh_prefer",
        links_prefer=["B_to_A"],
    )
    veh.link = A_to_B
    veh.state = "run"
    veh.current_link_route_choice_attempt_count = 0

    veh.route_next_link_choice()

    assert veh.route_next_link is B_to_C
    assert veh.current_link_route_choice_attempt_count == 0


def test_links_avoid_empty_result_keeps_existing_prefer_avoid_error_contract():
    """U-turn removed first; avoid then empties list → existing prefer/avoid ValueError, not U-turn zero."""
    W = World(
        name="avoid_empty",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())

    veh = Vehicle(
        W,
        "A",
        "C",
        0,
        name="veh_avoid",
        links_avoid=["B_to_C"],
    )
    veh.link = A_to_B
    veh.state = "run"
    veh.current_link_route_choice_attempt_count = 0

    with pytest.raises(ValueError) as exc_info:
        veh.route_next_link_choice()

    msg = str(exc_info.value)
    assert "links_prefer" in msg
    assert "links_avoid" in msg
    assert "immediate U-turn prohibition" not in msg
    assert veh.current_link_route_choice_attempt_count == 0


def test_probabilistic_route_choice_uses_one_attempt_for_two_legal_candidates():
    """Two legal outlinks after U-turn removal: choice is legal only; attempt increases by one."""
    W = World(
        name="prob_two",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
        hard_deterministic_mode=False,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    W.addNode("D", 2.0, 1.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())
    B_to_D = W.addLink("B_to_D", "B", "D", **_link_kwargs())

    veh = Vehicle(
        W,
        "A",
        "C",
        0,
        name="veh_prob",
        route_pref={B_to_A: 100.0, B_to_C: 1.0, B_to_D: 1.0},
    )
    veh.link = A_to_B
    veh.state = "run"
    veh.link_entry_count_by_link_name = {A_to_B.name: 1}
    veh.current_link_route_choice_attempt_count = 0

    veh.route_next_link_choice()

    assert veh.route_next_link in (B_to_C, B_to_D)
    assert veh.route_next_link is not B_to_A
    assert veh.current_link_route_choice_attempt_count == 1


def test_hard_deterministic_route_choice_selects_best_legal_outlink():
    """Hard deterministic mode picks best legal outlink; prohibited U-turn is ignored."""
    W = World(
        name="hard_det",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
        hard_deterministic_mode=True,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    W.addNode("D", 2.0, 1.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())
    B_to_D = W.addLink("B_to_D", "B", "D", **_link_kwargs())

    veh = Vehicle(
        W,
        "A",
        "C",
        0,
        name="veh_hard",
        route_pref={B_to_A: 100.0, B_to_C: 5.0, B_to_D: 1.0},
    )
    veh.link = A_to_B
    veh.state = "run"
    veh.current_link_route_choice_attempt_count = 0

    veh.route_next_link_choice()

    assert veh.route_next_link is B_to_C
    assert veh.current_link_route_choice_attempt_count == 0


def test_specified_route_prohibited_u_turn_fails_without_substitution():
    """specified_route demanding prohibited U-turn fails fast; no substitution to legal outlink."""
    W = World(
        name="specified_uturn",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())
    B_to_C = W.addLink("B_to_C", "B", "C", **_link_kwargs())

    veh = Vehicle(W, "A", "C", 0, name="veh_spec")
    veh.link = A_to_B
    veh.state = "run"
    veh.specified_route = [A_to_B, B_to_A]
    veh.log_t_link = [[0, "home"], [1, A_to_B]]
    veh.current_link_route_choice_attempt_count = 0

    with pytest.raises(ValueError) as exc_info:
        veh.route_next_link_choice()

    msg = str(exc_info.value)
    assert "veh_spec" in msg
    assert "specified_route" in msg
    assert "B_to_A" in msg
    assert "A_to_B" in msg
    assert "B" in msg
    assert "prohibited immediate U-turn" in msg
    assert "not chosen automatically" in msg
    assert veh.current_link_route_choice_attempt_count == 0
    if hasattr(veh, "route_next_link"):
        assert veh.route_next_link is not B_to_C
        assert veh.route_next_link is not B_to_A


def test_route_next_link_choice_allows_u_turn_when_node_setting_is_false():
    """When prohibition is False, U-turn outlink remains selectable (legacy behavior)."""
    W = World(
        name="legacy_uturn",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B", 1.0, 0.0, prohibit_immediate_u_turn=False)
    A_to_B = W.addLink("A_to_B", "A", "B", **_link_kwargs())
    B_to_A = W.addLink("B_to_A", "B", "A", **_link_kwargs())

    veh = Vehicle(
        W,
        "A",
        "A",
        0,
        name="veh_legacy",
        route_pref={B_to_A: 10.0},
    )
    veh.link = A_to_B
    veh.state = "run"
    veh.dest = W.NODES_NAME_DICT["A"]
    veh.current_link_route_choice_attempt_count = 0

    veh.route_next_link_choice()

    assert veh.route_next_link is B_to_A
    assert veh.current_link_route_choice_attempt_count == 0


def test_original_dead_end_keeps_route_next_link_none():
    """Node with no outlinks: route_next_link None even if U-turn prohibition is True."""
    W = World(
        name="dead_end",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("dead", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("C", 2.0, 0.0)
    A_to_dead = W.addLink("A_to_dead", "A", "dead", **_link_kwargs())

    veh = Vehicle(W, "A", "C", 0, name="veh_dead")
    veh.link = A_to_dead
    veh.state = "run"
    veh.current_link_route_choice_attempt_count = 0

    veh.route_next_link_choice()

    assert veh.route_next_link is None
    assert veh.current_link_route_choice_attempt_count == 0


def test_world_copy_preserves_immediate_u_turn_setting_and_identity_behavior():
    """World.copy() (dill dumps/loads) keeps prohibit_immediate_u_turn and is_immediate_u_turn behavior."""
    W = World(
        name="world_copy",
        deltan=1,
        tmax=10,
        print_mode=0,
        save_mode=0,
        show_mode=0,
        random_seed=0,
    )
    W.addNode("A", 0.0, 0.0)
    W.addNode("B_on", 1.0, 0.0, prohibit_immediate_u_turn=True)
    W.addNode("B_off", 1.0, 1.0, prohibit_immediate_u_turn=False)
    A_to_B_on = W.addLink("A_to_B_on", "A", "B_on", **_link_kwargs())
    B_on_to_A = W.addLink("B_on_to_A", "B_on", "A", **_link_kwargs())

    W_copy = W.copy()

    b_on_copy = W_copy.NODES_NAME_DICT["B_on"]
    b_off_copy = W_copy.NODES_NAME_DICT["B_off"]
    assert b_on_copy.prohibit_immediate_u_turn is True
    assert b_off_copy.prohibit_immediate_u_turn is False

    a_to_b_copy = W_copy.LINKS_NAME_DICT["A_to_B_on"]
    b_to_a_copy = W_copy.LINKS_NAME_DICT["B_on_to_A"]
    assert b_on_copy.is_immediate_u_turn(a_to_b_copy, b_to_a_copy) is True