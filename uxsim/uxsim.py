"""
UXsim: Macroscopic/mesoscopic traffic flow simulator in a network.
This `uxsim.py` is the core of UXsim. It summarizes the classes and methods that are essential for the simulation.
"""

import csv, time, math, string, warnings, copy
from collections import deque, OrderedDict
from collections import defaultdict as ddict
import warnings
from typing import Any

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
import dill as pickle

from .analyzer import *
from .utils import *
from .scenario_reader_writer import *
from uxsim.order_control_tvt_mp_actual_passage import (
    OrderControlTvtMpActualNodePassageHistoryRegistry,
    OrderControlTvtMpActualPassageWaitRegistry,
)
from .common_seed_rng_keyed_uniform import (
    normalize_seed_sequence_entropy as _normalize_seed_sequence_entropy,
    keyed_uniform_value as _keyed_uniform_value,
)
from .common_seed_rng_route_choice import (
    IN_TRIP_ROUTE_CHOICE_DOMAIN as _IN_TRIP_ROUTE_CHOICE_DOMAIN,
    ORIGIN_ROUTE_CHOICE_DOMAIN as _ORIGIN_ROUTE_CHOICE_DOMAIN,
    select_route_choice_candidate as _select_route_choice_candidate,
)
from .common_seed_rng_arrival_tiebreaker import (
    ARRIVAL_TIEBREAKER_DOMAIN as _ARRIVAL_TIEBREAKER_DOMAIN,
    arrival_tiebreaker_key_parts as _arrival_tiebreaker_key_parts,
    node_visit_number_from_link_entries as _node_visit_number_from_link_entries,
)


def _validate_order_control_batch_t_trigger_level(value, node_name=None):
    if not isinstance(value, int) or isinstance(value, bool):
        if node_name is not None:
            raise ValueError(
                f"Node {node_name} received invalid "
                f"order_control_batch_t_trigger_level={value!r}; "
                "expected 0, 1, or 2 as a non-bool int."
            )
        raise ValueError(
            f"Invalid order_control_batch_t_trigger_level={value!r}; "
            "expected 0, 1, or 2 as a non-bool int."
        )
    if value not in (0, 1, 2):
        if node_name is not None:
            raise ValueError(
                f"Node {node_name} received invalid "
                f"order_control_batch_t_trigger_level={value}; "
                "expected 0, 1, or 2 as a non-bool int."
            )
        raise ValueError(
            f"Invalid order_control_batch_t_trigger_level={value}; "
            "expected 0, 1, or 2 as a non-bool int."
        )


def _validate_order_control_deltan(deltan):
    if not isinstance(deltan, int) or isinstance(deltan, bool) or deltan != 1:
        raise ValueError(
            "Intersection order control requires DELTAN=1 because FCFS, BATCH, and "
            f"TVT control individual Vehicle objects; got DELTAN={deltan!r} with type "
            f"{type(deltan).__name__}."
        )


def _validate_order_control_batch_virtual_horizon(value, node_name=None):
    if not isinstance(value, int) or isinstance(value, bool):
        if node_name is not None:
            raise ValueError(
                f"Node {node_name} received invalid "
                f"order_control_batch_virtual_horizon={value!r}; "
                "expected a non-negative int."
            )
        raise ValueError(
            f"Invalid order_control_batch_virtual_horizon={value!r}; "
            "expected a non-negative int."
        )
    if value < 0:
        if node_name is not None:
            raise ValueError(
                f"Node {node_name} received invalid "
                f"order_control_batch_virtual_horizon={value}; "
                "expected a non-negative int."
            )
        raise ValueError(
            f"Invalid order_control_batch_virtual_horizon={value}; "
            "expected a non-negative int."
        )


class Node:
    """
    Node in a network.

    Optional research attributes for intersection order control: order_control_type, batch_size, transaction_case, order_control_eligible, order_control_batch_t_trigger_level.
    """
    def __init__(s, W: "World", name: str, x: float, y: float, signal: list[float]=[0], signal_offset: float=0, signal_offset_old: float|None=None, flow_capacity: float|None=None, number_of_lanes: int|None=None, auto_rename=False, attribute=None, user_attribute=None, user_function=None, order_control_type="none", batch_size=1, transaction_case=None, order_control_eligible=False, order_control_batch_t_trigger_level=1, order_control_batch_virtual_horizon=30, prohibit_immediate_u_turn=False):
        """
        Create a node.

        Parameters
        ----------
        W : object
            The world to which the node belongs.
        name : str
            The name of the node.
        x : float
            The x-coordinate of the node (for visualization purposes).
        y : float
            The y-coordinate of the node (for visualization purposes).
        signal : list of float, optional
            A list representing the signal at the node. Default is [0], representing no signal.
            If a signal is present, the list contains the green times for each group.
            For example, `signal`=[60, 10, 50, 5] means that this signal has 4 phases, and green time for the 1st group is 60 s.
        signal_offset : float, optional
            The offset of the signal. Default is 0.
        signal_offset_old : float, optional
            The old parameter used to set offset of the signal prior to v1.8.1. This is the opposite of the usual definition of offset. Default is None, meaning `signal_offset` is used.
        flow_capacity : float, optional
            The maximum flow capacity of the node. Default is None, meaning infinite capacity.
        auto_rename : bool, optional
            Whether to automatically rename the node if the name is already used. Default is False.
        number_of_lanes : int, optional
            The number of lanes that can be green simultaneously at the node. Default is None.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        user_attribute : any, optional
            Additional (meta) attributes defined by users. Same functionality to `attribute`, but with more understandable name.
        user_function : func, optional
            User-defined custom function that is automatically called when the timestep is incremented (more precisely, when `update()` is called). It takes only one argument: the Node object itself. Example: The following code prints the current number of incoming vehicles to the node at each timestep. If user_function=None (default), no functions will be executed.

            >>> def user_function(node):
            >>>     print(len(node.incoming_vehicles))
            >>> W = World(...)
            >>> W.addNode("node", 0, 0, user_function=user_function)
            >>> ... #define your scenario
            >>> W.exec_simulation()
        order_control_type : str, optional
            Intersection order control mode for research use: "none", "fcfs", "batch", or "time_value". Default is "none".
        batch_size : int, optional
            Batch size for batch order control (research use). Default is 1.
        transaction_case : str or None, optional
            Transaction case for time-value order control (research use): "I", "II", "III", or None. Default is None.
        order_control_eligible : bool, optional
            Whether this node is eligible for intersection order control (research use). Default is False.
        order_control_batch_t_trigger_level : int, optional
            Estimator level used to calculate the planned trigger-passage timestep when forming a BATCH at this node. Default is 1.
        prohibit_immediate_u_turn : bool, optional
            If True, vehicles may not leave this node on an outlink that immediately returns to the node they entered from (immediate U-turn at this node). Default is False (U-turns allowed, same as legacy UXsim).

        Notes
        -----
        Nodes are not order-control eligible by default. The recommended workflow is:

        1. Create nodes with the default order_control_type="none".
        2. Create links.
        3. Call World.infer_order_control_eligible_nodes() after the network is built.
        4. Optionally adjust eligibility with World.set_order_control_eligible_flag_for_nodes(...).
        5. Set order_control_type with World.set_order_control_for_nodes(...).

        Example::

            W.addNode("orig1", 0, 1)
            W.addNode("orig2", 0, -1)
            W.addNode("merge", 1, 0)
            W.addNode("dest", 2, 0)

            W.addLink("link1", "orig1", "merge", ...)
            W.addLink("link2", "orig2", "merge", ...)
            W.addLink("link3", "merge", "dest", ...)

            W.infer_order_control_eligible_nodes()

            # In this example, "merge" has two incoming links and one outgoing link,
            # so infer_order_control_eligible_nodes() sets
            # merge.order_control_eligible = True.

            W.set_order_control_for_nodes(
                ["merge"],
                order_control_type="fcfs",
            )

        If order_control_type is specified directly at node creation,
        order_control_eligible must be True unless order_control_type is "none".

        Valid direct specification example::

            W.addNode(
                "merge",
                0,
                0,
                order_control_eligible=True,
                order_control_type="fcfs",
            )

        Invalid direct specification example::

            W.addNode(
                "merge",
                0,
                0,
                order_control_eligible=False,
                order_control_type="fcfs",
            )

        The invalid example raises ValueError because a node cannot use fcfs, batch, or time_value order control unless it is marked as order_control_eligible=True.

        Attributes
        ----------
        signal_phase : int
            The phase of current signal. Links that have the same `signal_group` have a green signal.
        signal_t : float
            The elapsed time since the current signal phase started. When it is larger than `Link.signal[Link.signal_phase]`, the phase changes to the next one.
        """

        allowed_order_control_types = {"none", "fcfs", "batch", "time_value"}
        if order_control_type not in allowed_order_control_types:
            raise ValueError(
                f"order_control_type must be one of {sorted(allowed_order_control_types)}."
            )

        if not isinstance(batch_size, int) or isinstance(batch_size, bool) or batch_size < 1:
            raise ValueError("batch_size must be an integer greater than or equal to 1.")

        allowed_transaction_cases = {None, "I", "II", "III"}
        if transaction_case not in allowed_transaction_cases:
            raise ValueError('transaction_case must be None, "I", "II", or "III".')

        if not isinstance(order_control_eligible, bool):
            raise ValueError("order_control_eligible must be a bool.")

        if not isinstance(prohibit_immediate_u_turn, bool):
            raise ValueError("prohibit_immediate_u_turn must be a bool.")

        if order_control_type != "none" and not order_control_eligible:
            raise ValueError(
                'A node must be order_control_eligible=True before using fcfs, batch, or time_value order control.'
            )

        if order_control_type != "none":
            _validate_order_control_deltan(W.DELTAN)

        _validate_order_control_batch_t_trigger_level(
            order_control_batch_t_trigger_level,
            node_name=name,
        )
        _validate_order_control_batch_virtual_horizon(
            order_control_batch_virtual_horizon,
            node_name=name,
        )

        s.W = W
        #node position (for visualization)
        s.x = x
        s.y = y

        #custom attributes
        s.attribute = attribute
        s.user_attribute = user_attribute
        s.user_function = user_function
        s.order_control_type = order_control_type
        s.batch_size = batch_size
        s.transaction_case = transaction_case
        s.order_control_eligible = order_control_eligible
        s.order_control_batch_t_trigger_level = order_control_batch_t_trigger_level
        s.order_control_batch_virtual_horizon = order_control_batch_virtual_horizon
        s.prohibit_immediate_u_turn = prohibit_immediate_u_turn
        # World共通のorder-control clearance設定を、Nodeごとの参照値として保持する。
        # last_order_control_* は、clearance-awareなorder-control transferで、
        # 直近にこのNodeへ進入したVehicleのinlinkと進入タイムステップを記録するための初期値。
        s.order_control_clearance_timesteps = W.order_control_clearance_timesteps
        s.last_order_control_inlink = None
        s.last_order_control_entry_timestep = None
        s.order_control_batch_service_queue = deque()
        s.order_control_batch_next_id = 0
        
        #incoming/outgoing links
        s.inlinks: dict[str,Link] = dict()
        s.outlinks: dict[str,Link] = dict()

        #request for inter-link transfer (demand for node model)
        s.incoming_vehicles: list[Vehicle] = []

        #vertical queue for vehicle generation
        s.generation_queue: deque[Vehicle] = deque()

        #signal settings
        #If this node does not have a signal, set `signal=[0]`
        #If this node has a signal, set `signal=[green time for group0, green time for group1. ...]`
        s.signal = signal
        s.cycle_length = sum(s.signal)
        s.signal_phase = 0
        s.signal_t = 0
        s.signal_offset = signal_offset
        if signal_offset_old != None:
            s.signal_offset = s.cycle_length-signal_offset_old
        
        offset = s.cycle_length-s.signal_offset
        if s.signal != [0]:
            i = 0
            while 1:
                if offset < s.signal[i]:
                    s.signal_phase = i
                    s.signal_t = offset
                    break
                offset -= s.signal[i]

                i += 1
                if i >= len(s.signal):
                    i = 0

        s.signal_log = []

        #flow capacity (macroscopic/continuous representation for signal)
        s.flag_lanes_automatically_determined = False
        s.number_of_lanes = number_of_lanes
        if flow_capacity != None:
            s.flow_capacity = flow_capacity
            s.flow_capacity_remain = flow_capacity*s.W.DELTAT
            if number_of_lanes != None:
                s.number_of_lanes = number_of_lanes
            else:
                s.number_of_lanes = math.ceil(flow_capacity/0.8) #the number of lanes is determined by assuming 0.8 veh/s capacity per lane
                s.flag_lanes_automatically_determined = True
        else:
            s.flow_capacity = None
            s.flow_capacity_remain = 10e10
            s.number_of_lanes = None

        s.id = len(s.W.NODES)
        s.name = name
        s.auto_rename = auto_rename
        if s.name in s.W.NODES_NAME_DICT.keys():
            if auto_rename:
                s.name = s.name+"_renamed"+"".join(s.W.rng.choice(list(string.ascii_letters + string.digits), size=8))
            else:
                raise ValueError(f"Node name {s.name} already used by another node. Please specify a unique name.")
        s.W.NODES.append(s)
        s.W.NODES_NAME_DICT[s.name] = s
    
    def __repr__(s):
        return f"<Node {s.name}>"

    def is_immediate_u_turn(s, current_inlink, candidate_outlink):
        """
        Return True if candidate_outlink is an immediate U-turn at this node for current_inlink.

        Uses node object identity (``is`` / ``is not``), not link names. Self-loops on
        current_inlink (start and end node both this node) are not immediate U-turns.
        """
        if not s.prohibit_immediate_u_turn:
            return False
        if current_inlink.end_node is not s:
            return False
        if current_inlink.start_node is s:
            return False
        if candidate_outlink.start_node is not s:
            return False
        if candidate_outlink.end_node is not current_inlink.start_node:
            return False
        return True

    def signal_control(s):
        """
        Updates the signal timings for a traffic signal node.
        """
        if s.signal_t > s.signal[s.signal_phase]:
            s.signal_phase += 1
            s.signal_t = 0
            if s.signal_phase >= len(s.signal):
                s.signal_phase = 0
        s.signal_t += s.W.DELTAT
        s.cycle_length = sum(s.signal)

        s.signal_log.append(s.signal_phase)

    def flow_capacity_update(s):
        """
        flow capacity updates.
        """
        if s.flow_capacity != None:
            if s.flow_capacity_remain < s.W.DELTAN*s.number_of_lanes:
                s.flow_capacity_remain += s.flow_capacity*s.W.DELTAT
        else:
            s.flow_capacity_remain = 10e10

    def generate(s):
        """
        Departs vehicles from the waiting queue.

        Notes
        -----
        If there are vehicles in the generation queue of the node, this method attempts to depart a vehicle to one of the outgoing links.
        The choice of the outgoing link is based on the vehicle's route preference for each link. Once a vehicle is departed, it is removed from the generation queue, added to the list of vehicles on the chosen link, and its state is set to "run".
        """
        outlinks0 = list(s.outlinks.values())
        if len(outlinks0):
            for i in range(sum([l.number_of_lanes for l in outlinks0])):
                if len(s.generation_queue) > 0:                    
                    veh = s.generation_queue[0]

                    #consider the link preferences
                    outlinks = list(s.outlinks.values())
                    if veh.specified_route == None:
                        if set(outlinks) & set(veh.links_prefer):
                            outlinks = sorted(set(outlinks) & set(veh.links_prefer), key=lambda l:l.name)
                        if set(outlinks) & set(veh.links_avoid):
                            outlinks = sorted(set(outlinks) - set(veh.links_avoid), key=lambda l:l.name)
                    else:
                        if veh.specified_route[0] in outlinks:
                            outlinks = [veh.specified_route[0]]
                        else:
                            raise ValueError(f"Vehicle {veh.name}: specified route {veh.specified_route} is inconsistent at the origin node {s.name}. Debug info: {outlinks=}")

                    if len(outlinks) == 0:
                        raise ValueError(
                            f"Vehicle {veh.name} at origin node {s.name}: "
                            "no candidate outlink remains after links_prefer and "
                            "links_avoid. This is not a successful origin route "
                            "choice, so origin_route_choice_attempt_count "
                            "is not increased."
                        )

                    # A specified first link is already one candidate. It is
                    # not a probabilistic draw, even when hard deterministic
                    # mode is off. Hard deterministic mode keeps the existing
                    # maximum-preference rule and does not consume an attempt.
                    # One remaining candidate is taken directly. Two or more
                    # candidates in ordinary mode draw one keyed uniform, then
                    # increment the origin attempt before the entry check. A
                    # later capacity rejection does not return that attempt.
                    if veh.specified_route is not None:
                        outlink = outlinks[0]
                    elif s.W.hard_deterministic_mode:
                        preference = np.array(
                            [veh.route_pref[l.id] for l in outlinks],
                            dtype=float,
                        )
                        outlink = max(
                            zip(preference, outlinks),
                            key=lambda item: item[0],
                        )[1]
                    elif len(outlinks) == 1:
                        outlink = outlinks[0]
                    else:
                        preference = np.array(
                            [veh.route_pref[l.id] for l in outlinks],
                            dtype=float,
                        )
                        origin_attempt = veh.origin_route_choice_attempt_count
                        origin_uniform = _keyed_uniform_value(
                            s.W._common_seed_rng_internal_entropy,
                            _ORIGIN_ROUTE_CHOICE_DOMAIN,
                            (veh.name, s.name, origin_attempt),
                        )
                        outlink = _select_route_choice_candidate(
                            outlinks,
                            preference,
                            origin_uniform,
                        )
                        veh.origin_route_choice_attempt_count = origin_attempt + 1

                    if (len(outlink.vehicles) < outlink.number_of_lanes or outlink.vehicles[-outlink.number_of_lanes].x > outlink.delta_per_lane*s.W.DELTAN) and outlink.capacity_in_remain >= s.W.DELTAN:
                        #受け入れ可能な場合，リンク優先度に応じて選択
                        veh = s.generation_queue.popleft()

                        veh.state = "run"
                        veh.link = outlink
                        veh.x = 0
                        veh.v = outlink.u #端部の挙動改善
                        s.W.VEHICLES_RUNNING[veh.name] = veh

                        if len(outlink.vehicles) > 0:
                            veh.lane = (outlink.vehicles[-1].lane + 1)%outlink.number_of_lanes
                        else:
                            veh.lane = 0

                        veh.leader = None
                        if len(outlink.vehicles) >= outlink.number_of_lanes:
                            veh.leader = outlink.vehicles[-outlink.number_of_lanes]
                            veh.leader.follower = veh
                            assert veh.leader.lane == veh.lane

                        outlink.vehicles.append(veh)
                        outlink.vehicles_enter_log[s.W.T*s.W.DELTAT] = veh

                        outlink.cum_arrival[-1] += s.W.DELTAN
                        veh.link_arrival_time = s.W.T*s.W.DELTAT
                        veh.record_successful_physical_link_entry()
                        veh.begin_order_control_visit_on_link_entry()

                        outlink.capacity_in_remain -= s.W.DELTAN
                    else:
                        #受入れ不可能ならこのノードから流入しない
                        break
                else:
                    break

    def get_order_control_batch_trigger_candidates(s):
        """
        Return BATCH trigger candidate vehicles in deterministic order (read-only).

        Returns a new sorted list of vehicles from ``incoming_vehicles`` that satisfy
        BATCH trigger candidate conditions at this node. Non-batch nodes return an empty
        list without raising. Does not mutate any simulation state.
        """
        if not s.order_control_eligible or s.order_control_type != "batch":
            return []

        candidates = [
            veh for veh in s.incoming_vehicles
            if veh.route_next_link is not None
            and not veh.has_order_control_batch_assignment(s)
        ]
        return sorted(
            candidates,
            key=lambda veh: veh.get_order_control_batch_trigger_rank_key(s),
        )

    def _validate_order_control_batch_t_trigger_inputs(s, trigger_vehicle, require_link=False):
        if not s.order_control_eligible:
            raise ValueError(
                f"Node {s.name} is not order-control eligible for BATCH t_trigger estimation."
            )
        if s.order_control_type != "batch":
            raise ValueError(
                f"Node {s.name} has order_control_type={s.order_control_type!r}; "
                "expected 'batch' for BATCH t_trigger estimation."
            )
        if trigger_vehicle not in s.incoming_vehicles:
            raise ValueError(
                f"Vehicle {trigger_vehicle.name} is not in incoming_vehicles of node {s.name}."
            )
        if trigger_vehicle.route_next_link is None:
            raise ValueError(
                f"Vehicle {trigger_vehicle.name} has no route_next_link at node {s.name}."
            )
        trigger_vehicle.get_order_control_batch_trigger_rank_key(s)
        trigger_vehicle.get_order_control_batch_earliest_arrival_timestep(s)
        current_batch_assignment = trigger_vehicle.get_order_control_batch_assignment(s)
        if current_batch_assignment is not None:
            raise ValueError(
                f"Vehicle {trigger_vehicle.name} is already assigned to a batch at node "
                f"{s.name} with current visit batch_assignment={current_batch_assignment}."
            )
        if require_link and trigger_vehicle.link is None:
            raise ValueError(
                f"Vehicle {trigger_vehicle.name} has no current link at node {s.name}."
            )
        if (
            require_link
            and s.last_order_control_inlink is not None
            and s.last_order_control_entry_timestep is None
        ):
            raise ValueError(
                f"Node {s.name} has last_order_control_inlink set but "
                "last_order_control_entry_timestep is None."
            )

    def _compute_order_control_batch_base_trigger_timestep(s, trigger_vehicle):
        trigger_rank_key = trigger_vehicle.get_order_control_batch_trigger_rank_key(s)
        trigger_arrival_time = trigger_rank_key[0]
        arrival_timestep = int(round(trigger_arrival_time / s.W.DELTAT))
        first_transfer_timestep = arrival_timestep + 1
        trigger_earliest_arrival_timestep = (
            trigger_vehicle.get_order_control_batch_earliest_arrival_timestep(s)
        )
        return max(first_transfer_timestep, trigger_earliest_arrival_timestep)

    def estimate_order_control_batch_t_trigger_level_0(s, trigger_vehicle):
        """
        Estimate BATCH trigger timestep at Level 0 (read-only).

        Uses first-transfer and earliest-arrival lower bounds only. Does not consider
        clearance, capacity, or service-queue state. Returns an int timestep.
        """
        s._validate_order_control_batch_t_trigger_inputs(trigger_vehicle)
        return int(s._compute_order_control_batch_base_trigger_timestep(trigger_vehicle))

    def estimate_order_control_batch_t_trigger_level_1(s, trigger_vehicle):
        """
        Estimate BATCH trigger timestep at Level 1 (read-only).

        Uses the Level 0 base timestep and existing clearance state at this node.
        Returns an int timestep. Raises ValueError on inconsistent clearance state.
        """
        s._validate_order_control_batch_t_trigger_inputs(trigger_vehicle, require_link=True)
        base_trigger_timestep = s._compute_order_control_batch_base_trigger_timestep(
            trigger_vehicle
        )

        if s.last_order_control_inlink is None:
            return int(base_trigger_timestep)
        if trigger_vehicle.link == s.last_order_control_inlink:
            return int(base_trigger_timestep)

        clearance_satisfied_timestep = (
            s.last_order_control_entry_timestep
            + s.order_control_clearance_timesteps
            + 1
        )
        return int(max(base_trigger_timestep, clearance_satisfied_timestep))

    def _resolve_order_control_batch_t_trigger(s, trigger_vehicle, t_trigger_level):
        """
        Select and return the BATCH formation t_trigger for the given level.

        Level 2 invokes the mimic-World reference estimator once, using a single
        Level 1 estimate as input and fallback. Does not extract candidates or
        register a BATCH.
        """
        if t_trigger_level == 0:
            return int(s.estimate_order_control_batch_t_trigger_level_0(trigger_vehicle))
        if t_trigger_level == 1:
            return int(s.estimate_order_control_batch_t_trigger_level_1(trigger_vehicle))
        if t_trigger_level == 2:
            from .order_control_batch_level_2_reference import (
                estimate_order_control_batch_t_trigger_level_2_reference,
            )

            t_level_1 = int(
                s.estimate_order_control_batch_t_trigger_level_1(trigger_vehicle)
            )
            W = s.W
            W.order_control_batch_level_2_call_count += 1
            level_2_result = estimate_order_control_batch_t_trigger_level_2_reference(
                s,
                trigger_vehicle,
                t_level_1,
                s.order_control_batch_virtual_horizon,
                mimic_random_seed=0,
            )
            if not isinstance(level_2_result, dict):
                raise ValueError(
                    f"Node {s.name} received invalid Level 2 result type "
                    f"{type(level_2_result).__name__}; expected dict."
                )
            if "resolved" not in level_2_result:
                raise ValueError(
                    f"Node {s.name} received Level 2 result without 'resolved' key."
                )
            resolved = level_2_result["resolved"]
            if not isinstance(resolved, bool):
                raise ValueError(
                    f"Node {s.name} received invalid Level 2 resolved value "
                    f"{resolved!r}; expected bool."
                )
            if resolved:
                t_level_2_candidate = level_2_result.get("t_level_2_candidate")
                if (
                    not isinstance(t_level_2_candidate, int)
                    or isinstance(t_level_2_candidate, bool)
                    or t_level_2_candidate < 0
                ):
                    raise ValueError(
                        f"Node {s.name} received invalid Level 2 "
                        f"t_level_2_candidate={t_level_2_candidate!r}; "
                        "expected a non-bool non-negative int when resolved=True."
                    )
                W.order_control_batch_level_2_resolved_count += 1
                return int(t_level_2_candidate)
            W.order_control_batch_level_2_unresolved_count += 1
            W.order_control_batch_level_2_level_1_fallback_count += 1
            return t_level_1
        raise ValueError(
            f"Node {s.name} received unsupported t_trigger_level={t_trigger_level}; "
            "supported design levels are 0, 1, and 2."
        )

    def get_order_control_batch_candidates_by_inlink(s, t_trigger):
        """
        Return unbatched BATCH candidate vehicles grouped by inlink (read-only).

        Extracts vehicles on all inlinks to this node whose earliest arrival
        timestep at this node is at most ``t_trigger``, grouped by inlink Link
        object. Within each inlink, candidate order matches the physical FIFO
        order of ``inlink.vehicles``. Raises ValueError when node configuration,
        timestep inputs, missing or invalid earliest-arrival records,
        non-decreasing earliest-arrival violations, or batch-assignment prefix
        inconsistencies are detected. Batch assignment is evaluated from the
        current visit ``batch_assignment`` via
        ``veh.has_order_control_batch_assignment(s)``; assigned vehicles must form
        a prefix of each inlink queue. Does not use current speed ``veh.v`` or
        ``route_next_link`` as candidate filters.

        Research scenario assumption: OD demand is between network endpoints;
        order-control nodes are not used as vehicle destinations; trip-end
        service units are not handled.

        Does not mutate any simulation state.
        """
        if not s.order_control_eligible:
            raise ValueError(
                f"Node {s.name} is not order-control eligible for BATCH candidate extraction."
            )
        if s.order_control_type != "batch":
            raise ValueError(
                f"Node {s.name} has order_control_type={s.order_control_type!r}; "
                "expected 'batch' for BATCH candidate extraction."
            )

        if not isinstance(t_trigger, int) or isinstance(t_trigger, bool):
            raise ValueError(
                f"Invalid t_trigger={t_trigger!r} for node {s.name}; "
                "expected a non-negative int timestep."
            )
        if t_trigger < 0:
            raise ValueError(
                f"Invalid t_trigger={t_trigger} for node {s.name}; "
                "expected a non-negative int timestep."
            )

        result = {}

        for inlink in s.inlinks.values():
            if inlink.end_node is not s:
                raise ValueError(
                    f"Node {s.name} has inlink {inlink.name} whose end_node is "
                    f"{inlink.end_node.name}, not {s.name}."
                )

            vehicles = list(inlink.vehicles)

            previous_earliest = None
            in_unassigned_suffix = False

            for veh in vehicles:
                if veh.link is not inlink:
                    raise ValueError(
                        f"Vehicle {veh.name} on inlink {inlink.name} of node {s.name} "
                        f"has veh.link={getattr(veh.link, 'name', veh.link)!r}, "
                        f"not {inlink.name}."
                    )
                if veh.state != "run":
                    raise ValueError(
                        f"Vehicle {veh.name} on inlink {inlink.name} of node {s.name} "
                        f"has state={veh.state!r}; expected 'run'."
                    )
                earliest = veh.get_order_control_batch_earliest_arrival_timestep(s)
                if not isinstance(earliest, int) or isinstance(earliest, bool):
                    raise ValueError(
                        f"Vehicle {veh.name} on inlink {inlink.name} of node {s.name} "
                        f"has invalid earliest arrival timestep={earliest!r}; "
                        "expected a non-negative int."
                    )
                if earliest < 0:
                    raise ValueError(
                        f"Vehicle {veh.name} on inlink {inlink.name} of node {s.name} "
                        f"has invalid earliest arrival timestep={earliest}; "
                        "expected a non-negative int."
                    )

                if previous_earliest is not None and earliest < previous_earliest:
                    raise ValueError(
                        f"Non-decreasing earliest arrival violation on inlink {inlink.name} "
                        f"at node {s.name}: vehicle {veh.name} has earliest={earliest} "
                        f"after previous earliest={previous_earliest}."
                    )
                previous_earliest = earliest

                is_assigned_at_node = veh.has_order_control_batch_assignment(s)
                if in_unassigned_suffix and is_assigned_at_node:
                    raise ValueError(
                        f"Batch assignment prefix violation on inlink {inlink.name} "
                        f"at node {s.name}: assigned vehicle {veh.name} appears after "
                        "an unassigned vehicle."
                    )
                if not is_assigned_at_node:
                    in_unassigned_suffix = True

            candidates = []
            for veh in vehicles:
                if veh.has_order_control_batch_assignment(s):
                    continue
                earliest = veh.get_order_control_batch_earliest_arrival_timestep(s)
                if earliest <= t_trigger:
                    candidates.append(veh)
                else:
                    break

            if candidates:
                result[inlink] = candidates

        return result

    def get_ordered_order_control_batch_candidates_by_inlink(
        s, candidates_by_inlink, trigger_vehicle
    ):
        """
        Order Phase 4-6E inlink-grouped BATCH candidates for processing (read-only).

        Takes the inlink-to-candidate-list dict from Phase 4-6E and returns a list of
        ``(inlink, fifo_candidate_list)`` tuples in BATCH processing order. The trigger
        vehicle's inlink is always first. Other inlinks are ordered by
        ``snapshot_estimated_arrival_timestep`` computed from each group's head vehicle
        current position and link free-flow speed at the trigger vehicle's first-arrival
        timestep; ties break on ``head_vehicle.id``. Intra-inlink FIFO order is unchanged.
        Each returned candidate list is a new ``list(...)`` copy. Does not mutate inputs
        or simulation state.

        Research scenario assumption: OD demand is between network endpoints;
        order-control nodes are not used as vehicle destinations; trip-end service
        units are not handled.
        """
        if not s.order_control_eligible:
            raise ValueError(
                f"Node {s.name} is not order-control eligible for BATCH candidate ordering."
            )
        if s.order_control_type != "batch":
            raise ValueError(
                f"Node {s.name} has order_control_type={s.order_control_type!r}; "
                "expected 'batch' for BATCH candidate ordering."
            )

        if not isinstance(candidates_by_inlink, dict) or not candidates_by_inlink:
            raise ValueError(
                f"Invalid candidates_by_inlink for node {s.name}; "
                "expected a non-empty dict."
            )

        node_inlinks = list(s.inlinks.values())
        seen_vehicles = set()

        for inlink, candidates in candidates_by_inlink.items():
            if inlink not in node_inlinks:
                raise ValueError(
                    f"Inlink {getattr(inlink, 'name', inlink)!r} in candidates_by_inlink "
                    f"is not an inlink of node {s.name}."
                )
            if inlink.end_node is not s:
                raise ValueError(
                    f"Inlink {inlink.name} in candidates_by_inlink has end_node "
                    f"{inlink.end_node.name}, not {s.name}."
                )
            if not isinstance(candidates, list) or not candidates:
                raise ValueError(
                    f"Invalid candidate list for inlink {inlink.name} at node {s.name}; "
                    "expected a non-empty list."
                )

            unassigned_suffix = []
            unassigned_suffix_started = False
            for veh in inlink.vehicles:
                is_assigned_at_node = veh.has_order_control_batch_assignment(s)
                if not is_assigned_at_node:
                    unassigned_suffix_started = True
                    unassigned_suffix.append(veh)
                elif unassigned_suffix_started:
                    raise ValueError(
                        f"Batch assignment prefix violation on inlink {inlink.name} "
                        f"at node {s.name}: assigned vehicle {veh.name} appears after "
                        "an unassigned vehicle."
                    )

            if candidates != unassigned_suffix[: len(candidates)]:
                raise ValueError(
                    f"Candidate list for inlink {inlink.name} at node {s.name} is not a "
                    "contiguous prefix of the unassigned suffix."
                )

            previous_index = None
            for veh in candidates:
                if veh in seen_vehicles:
                    raise ValueError(
                        f"Vehicle {veh.name} appears in multiple candidate lists at "
                        f"node {s.name}."
                    )
                seen_vehicles.add(veh)

                if veh not in inlink.vehicles:
                    raise ValueError(
                        f"Candidate vehicle {veh.name} is not on inlink {inlink.name} "
                        f"at node {s.name}."
                    )
                if veh.link is not inlink:
                    raise ValueError(
                        f"Candidate vehicle {veh.name} has veh.link="
                        f"{getattr(veh.link, 'name', veh.link)!r}, not {inlink.name}."
                    )
                if veh.state != "run":
                    raise ValueError(
                        f"Candidate vehicle {veh.name} on inlink {inlink.name} at node "
                        f"{s.name} has state={veh.state!r}; expected 'run'."
                    )
                if veh.has_order_control_batch_assignment(s):
                    raise ValueError(
                        f"Candidate vehicle {veh.name} is already assigned to a batch "
                        f"at node {s.name}."
                    )

                current_index = list(inlink.vehicles).index(veh)
                if previous_index is not None and current_index <= previous_index:
                    raise ValueError(
                        f"Candidate list for inlink {inlink.name} at node {s.name} "
                        "violates physical FIFO order."
                    )
                previous_index = current_index

        if trigger_vehicle is None:
            raise ValueError(
                f"trigger_vehicle is None for BATCH candidate ordering at node {s.name}."
            )
        if trigger_vehicle.link is None:
            raise ValueError(
                f"trigger_vehicle {trigger_vehicle.name} has no current link at node "
                f"{s.name}."
            )
        if trigger_vehicle.state != "run":
            raise ValueError(
                f"trigger_vehicle {trigger_vehicle.name} has state="
                f"{trigger_vehicle.state!r}; expected 'run' at node {s.name}."
            )
        if trigger_vehicle not in s.incoming_vehicles:
            raise ValueError(
                f"trigger_vehicle {trigger_vehicle.name} is not in incoming_vehicles "
                f"of node {s.name}."
            )
        if trigger_vehicle.has_order_control_batch_assignment(s):
            raise ValueError(
                f"trigger_vehicle {trigger_vehicle.name} is already assigned to a "
                f"batch at node {s.name}."
            )

        trigger_inlink = trigger_vehicle.link
        if trigger_inlink not in candidates_by_inlink:
            raise ValueError(
                f"trigger inlink {trigger_inlink.name} is not in candidates_by_inlink "
                f"at node {s.name}."
            )

        trigger_candidates = candidates_by_inlink[trigger_inlink]
        if not trigger_candidates:
            raise ValueError(
                f"trigger inlink {trigger_inlink.name} has an empty candidate list at "
                f"node {s.name}."
            )
        if trigger_candidates[0] is not trigger_vehicle:
            raise ValueError(
                f"trigger_vehicle {trigger_vehicle.name} is not the first candidate on "
                f"trigger inlink {trigger_inlink.name} at node {s.name}."
            )

        trigger_rank_key = trigger_vehicle.get_order_control_batch_trigger_rank_key(s)
        arrival_seconds = trigger_rank_key[0]
        if (
            not isinstance(arrival_seconds, (int, float))
            or isinstance(arrival_seconds, bool)
            or not math.isfinite(arrival_seconds)
            or arrival_seconds < 0
        ):
            raise ValueError(
                f"Invalid trigger arrival time={arrival_seconds!r} for vehicle "
                f"{trigger_vehicle.name} at node {s.name}."
            )

        deltat = s.W.DELTAT
        if (
            not isinstance(deltat, (int, float))
            or isinstance(deltat, bool)
            or not math.isfinite(deltat)
            or deltat <= 0
        ):
            raise ValueError(
                f"Invalid W.DELTAT={deltat!r} for BATCH candidate ordering at node "
                f"{s.name}."
            )

        trigger_arrival_timestep = int(round(arrival_seconds / deltat))

        sorted_other_groups = []
        for inlink, candidates in candidates_by_inlink.items():
            if inlink is trigger_inlink:
                continue

            head_vehicle = candidates[0]

            link_length = inlink.length
            if (
                not isinstance(link_length, (int, float))
                or isinstance(link_length, bool)
                or not math.isfinite(link_length)
                or link_length < 0
            ):
                raise ValueError(
                    f"Invalid length={link_length!r} for inlink {inlink.name} at node "
                    f"{s.name}."
                )

            link_u = inlink.u
            if (
                not isinstance(link_u, (int, float))
                or isinstance(link_u, bool)
                or not math.isfinite(link_u)
                or link_u <= 0
            ):
                raise ValueError(
                    f"Invalid free-flow speed u={link_u!r} for inlink {inlink.name} "
                    f"at node {s.name}."
                )

            head_x = head_vehicle.x
            if (
                not isinstance(head_x, (int, float))
                or isinstance(head_x, bool)
                or not math.isfinite(head_x)
            ):
                raise ValueError(
                    f"Invalid x={head_x!r} for head vehicle {head_vehicle.name} on "
                    f"inlink {inlink.name} at node {s.name}."
                )

            head_vehicle_id = head_vehicle.id
            if (
                not isinstance(head_vehicle_id, int)
                or isinstance(head_vehicle_id, bool)
                or head_vehicle_id < 0
            ):
                raise ValueError(
                    f"Invalid id={head_vehicle_id!r} for head vehicle {head_vehicle.name} "
                    f"on inlink {inlink.name} at node {s.name}."
                )

            remaining_distance = max(0, link_length - head_x)
            remaining_free_flow_timesteps = math.ceil(
                (remaining_distance / link_u) / deltat
            )
            snapshot_estimated_arrival_timestep = (
                trigger_arrival_timestep + remaining_free_flow_timesteps
            )

            sorted_other_groups.append(
                (
                    inlink,
                    candidates,
                    snapshot_estimated_arrival_timestep,
                    head_vehicle_id,
                )
            )

        sorted_other_groups.sort(
            key=lambda group: (group[2], group[3])
        )

        ordered_groups = [
            (trigger_inlink, list(candidates_by_inlink[trigger_inlink]))
        ]
        for inlink, candidates, _, _ in sorted_other_groups:
            ordered_groups.append((inlink, list(candidates)))

        return ordered_groups

    def apply_order_control_batch_max_size(
        s, ordered_candidates_by_inlink, max_batch_size
    ):
        """
        Apply per-inlink maximum batch size to ordered candidate groups (read-only).

        Takes an ordered list of ``(inlink, fifo_candidate_list)`` tuples and returns
        a new list selecting vehicles for the current single BATCH formation pass.
        ``max_batch_size`` is the maximum number of vehicles per inlink-direction batch,
        not a cap on the total vehicles across all directions. Groups are processed in
        input order. If a group has fewer than ``max_batch_size`` vehicles, all are
        included and processing continues. If a group has at least ``max_batch_size``
        vehicles, the first ``max_batch_size`` vehicles in FIFO order are included and
        the current formation pass ends. Returns ``(inlink, selected_vehicle_list)``
        tuples with new candidate lists. Does not mutate inputs or simulation state.
        """
        if not isinstance(max_batch_size, int) or isinstance(max_batch_size, bool):
            raise ValueError(
                f"Invalid max_batch_size={max_batch_size!r} for node {s.name}; "
                "expected an int >= 1."
            )
        if max_batch_size < 1:
            raise ValueError(
                f"Invalid max_batch_size={max_batch_size} for node {s.name}; "
                "expected an int >= 1."
            )

        if not isinstance(ordered_candidates_by_inlink, list):
            raise ValueError(
                f"Invalid ordered_candidates_by_inlink for node {s.name}; "
                "expected a non-empty list."
            )
        if not ordered_candidates_by_inlink:
            raise ValueError(
                f"Invalid ordered_candidates_by_inlink for node {s.name}; "
                "expected a non-empty list."
            )

        node_inlinks = list(s.inlinks.values())
        seen_inlinks = set()
        result = []

        for item in ordered_candidates_by_inlink:
            if not isinstance(item, tuple) or len(item) != 2:
                raise ValueError(
                    f"Invalid ordered candidate group for node {s.name}; "
                    "expected a 2-tuple (inlink, candidate_list)."
                )

            inlink, candidates = item

            if inlink not in node_inlinks:
                raise ValueError(
                    f"Inlink {getattr(inlink, 'name', inlink)!r} in ordered candidate "
                    f"groups is not an inlink of node {s.name}."
                )
            if inlink.end_node is not s:
                raise ValueError(
                    f"Inlink {inlink.name} in ordered candidate groups has end_node "
                    f"{inlink.end_node.name}, not {s.name}."
                )
            if inlink in seen_inlinks:
                raise ValueError(
                    f"Inlink {inlink.name} appears more than once in ordered candidate "
                    f"groups at node {s.name}."
                )
            seen_inlinks.add(inlink)

            if not isinstance(candidates, list) or not candidates:
                raise ValueError(
                    f"Invalid candidate list for inlink {inlink.name} at node {s.name}; "
                    "expected a non-empty list."
                )

            if len(candidates) < max_batch_size:
                result.append((inlink, list(candidates)))
            else:
                result.append((inlink, list(candidates[:max_batch_size])))
                break

        return result

    def register_order_control_batch_service_units(s, selected_groups_by_inlink):
        """
        Register per-inlink direction batches as formal service units at this node.

        Takes an ordered list of ``(inlink, fifo_vehicle_list)`` tuples and, for each
        group, issues a node-local batch ID, records the current visit
        ``batch_assignment`` and a compatibility first-visit entry in
        ``vehicle.order_control_batch_assignments`` when absent, and appends one
        service-unit dict ``{"batch_id", "inlink", "vehicles", "visit_ids"}`` to
        ``order_control_batch_service_queue``.
        Advances ``order_control_batch_next_id`` by the number of registered batches.
        Supports repeated calls on the same node with continuing IDs and queue state.
        Raises ``ValueError`` on invalid input without mutating state. Rolls back partial
        updates from the current call if an exception occurs during registration.
        Returns ``None`` on success.
        """
        if not s.order_control_eligible:
            raise ValueError(
                f"Node {s.name} is not order-control eligible for BATCH service-unit "
                "registration."
            )
        if s.order_control_type != "batch":
            raise ValueError(
                f"Node {s.name} has order_control_type={s.order_control_type!r}; "
                "expected 'batch' for BATCH service-unit registration."
            )

        if not isinstance(selected_groups_by_inlink, list):
            raise ValueError(
                f"Invalid selected_groups_by_inlink for node {s.name}; "
                "expected a non-empty list."
            )
        if not selected_groups_by_inlink:
            raise ValueError(
                f"Invalid selected_groups_by_inlink for node {s.name}; "
                "expected a non-empty list."
            )

        initial_next_id = s.order_control_batch_next_id
        if (
            not isinstance(initial_next_id, int)
            or isinstance(initial_next_id, bool)
            or initial_next_id < 0
        ):
            raise ValueError(
                f"Node {s.name} has invalid order_control_batch_next_id="
                f"{initial_next_id!r}; expected a non-negative int."
            )

        if not isinstance(s.order_control_batch_service_queue, deque):
            raise ValueError(
                f"Node {s.name} has invalid order_control_batch_service_queue="
                f"{type(s.order_control_batch_service_queue).__name__!r}; "
                "expected a deque."
            )

        node_inlinks = list(s.inlinks.values())
        seen_inlinks = set()
        seen_vehicles = set()
        planned_service_units = []

        for group_index, item in enumerate(selected_groups_by_inlink):
            if not isinstance(item, tuple) or len(item) != 2:
                raise ValueError(
                    f"Invalid selected group at index {group_index} for node {s.name}; "
                    "expected a 2-tuple (inlink, vehicles)."
                )

            inlink, vehicles = item

            if inlink not in node_inlinks:
                raise ValueError(
                    f"Inlink {getattr(inlink, 'name', inlink)!r} in selected groups "
                    f"is not an inlink of node {s.name}."
                )
            if inlink.end_node is not s:
                raise ValueError(
                    f"Inlink {inlink.name} in selected groups has end_node "
                    f"{inlink.end_node.name}, not {s.name}."
                )
            if inlink in seen_inlinks:
                raise ValueError(
                    f"Inlink {inlink.name} appears more than once in selected groups "
                    f"at node {s.name}."
                )
            seen_inlinks.add(inlink)

            if not isinstance(vehicles, list) or not vehicles:
                raise ValueError(
                    f"Invalid vehicle list for inlink {inlink.name} at node {s.name}; "
                    "expected a non-empty list."
                )

            for veh in vehicles:
                if veh in seen_vehicles:
                    raise ValueError(
                        f"Vehicle {veh.name} appears in multiple selected groups at "
                        f"node {s.name}."
                    )
                seen_vehicles.add(veh)

                if veh.link is not inlink:
                    raise ValueError(
                        f"Vehicle {veh.name} has veh.link="
                        f"{getattr(veh.link, 'name', veh.link)!r}, not {inlink.name} "
                        f"at node {s.name}."
                    )
                if veh.state != "run":
                    raise ValueError(
                        f"Vehicle {veh.name} on inlink {inlink.name} at node {s.name} "
                        f"has state={veh.state!r}; expected 'run'."
                    )
                current_visit = veh._require_order_control_current_visit_for_batch(s)
                if current_visit["inlink"] is not inlink:
                    raise ValueError(
                        f"Vehicle {veh.name} at node {s.name} has current visit inlink "
                        f"{getattr(current_visit['inlink'], 'name', current_visit['inlink'])!r}, "
                        f"not {inlink.name}."
                    )
                visit_id = current_visit["visit_id"]
                if (
                    not isinstance(visit_id, int)
                    or isinstance(visit_id, bool)
                    or visit_id < 1
                ):
                    raise ValueError(
                        f"Vehicle {veh.name} at node {s.name} has invalid current visit "
                        f"visit_id={visit_id!r}; expected a positive int."
                    )
                current_batch_assignment = veh.get_order_control_batch_assignment(s)
                if current_batch_assignment is not None:
                    raise ValueError(
                        f"Vehicle {veh.name} is already assigned at node {s.name} "
                        f"with current visit batch_assignment={current_batch_assignment}."
                    )

            batch_id = initial_next_id + group_index
            visit_ids = [
                veh._require_order_control_current_visit_for_batch(s)["visit_id"]
                for veh in vehicles
            ]
            planned_service_units.append(
                {
                    "batch_id": batch_id,
                    "inlink": inlink,
                    "vehicles": list(vehicles),
                    "visit_ids": list(visit_ids),
                }
            )

        assigned_states = []
        legacy_keys_added = []
        appended_service_unit_count = 0
        try:
            for service_unit in planned_service_units:
                batch_id = service_unit["batch_id"]
                for veh in service_unit["vehicles"]:
                    visit = veh.order_control_current_visit
                    previous_assignment = visit["batch_assignment"]
                    assigned_states.append((veh, visit, previous_assignment))
                    veh.assign_order_control_batch_to_current_visit(s, batch_id)
                    if s.name not in veh.order_control_batch_assignments:
                        veh.order_control_batch_assignments[s.name] = batch_id
                        legacy_keys_added.append((veh, s.name))
                s.order_control_batch_service_queue.append(service_unit)
                appended_service_unit_count += 1
            s.order_control_batch_next_id = initial_next_id + len(planned_service_units)
        except Exception:
            for veh, visit, previous_assignment in reversed(assigned_states):
                visit["batch_assignment"] = previous_assignment
            for veh, node_name in reversed(legacy_keys_added):
                del veh.order_control_batch_assignments[node_name]
            for _ in range(appended_service_unit_count):
                s.order_control_batch_service_queue.pop()
            s.order_control_batch_next_id = initial_next_id
            raise

    def _build_batch_trigger_snapshot_keys(s):
        snapshot_keys = set()
        for veh in s.incoming_vehicles:
            if veh.route_next_link is None:
                continue
            if veh.has_order_control_batch_assignment(s):
                continue
            current_visit = veh.order_control_current_visit
            if current_visit is None:
                continue
            if current_visit["node"] is not s:
                continue
            if current_visit["inlink"] is not veh.link:
                continue
            snapshot_keys.add((veh.id, current_visit["visit_id"]))
        return snapshot_keys

    def _filter_batch_trigger_candidates_for_reformation(
        s, trigger_candidates, trigger_snapshot_keys=None, blocked_inlinks=None
    ):
        filtered = []
        for veh in trigger_candidates:
            current_visit = veh.order_control_current_visit
            if trigger_snapshot_keys is not None:
                if current_visit is None:
                    continue
                snapshot_key = (veh.id, current_visit["visit_id"])
                if snapshot_key not in trigger_snapshot_keys:
                    continue
            if blocked_inlinks and veh.link in blocked_inlinks:
                continue
            filtered.append(veh)
        return filtered

    def _get_reformation_eligible_trigger_candidates(
        s, trigger_snapshot_keys, blocked_inlinks
    ):
        return s._filter_batch_trigger_candidates_for_reformation(
            s.get_order_control_batch_trigger_candidates(),
            trigger_snapshot_keys,
            blocked_inlinks,
        )

    def _batch_reformation_clearance_stop(s, trigger_snapshot_keys, blocked_inlinks):
        eligible = s._get_reformation_eligible_trigger_candidates(
            trigger_snapshot_keys, blocked_inlinks
        )
        if not eligible:
            return False
        trigger_vehicle = eligible[0]
        current_inlink = trigger_vehicle.link
        if current_inlink is None:
            return False
        clearance_required = (
            s.last_order_control_inlink is not None
            and current_inlink != s.last_order_control_inlink
        )
        if not clearance_required:
            return False
        if s.last_order_control_entry_timestep is None:
            return True
        return not (
            s.W.T - s.last_order_control_entry_timestep
            > s.order_control_clearance_timesteps
        )

    def _count_snapshot_batch_assignments(s, trigger_snapshot_keys):
        assignment_count = 0
        for veh in s.incoming_vehicles:
            current_visit = veh.order_control_current_visit
            if current_visit is None:
                continue
            snapshot_key = (veh.id, current_visit["visit_id"])
            if snapshot_key not in trigger_snapshot_keys:
                continue
            if veh.has_order_control_batch_assignment(s):
                assignment_count += 1
        return assignment_count

    def form_order_control_batch(
        s,
        t_trigger_level,
        max_batch_size,
        *,
        blocked_inlinks=None,
        trigger_snapshot_keys=None,
    ):
        """
        Run one BATCH formation and formal registration cycle at this node.

        Intended for repeated calls on the same node; each call performs at most one
        BATCH formation using the current trigger-candidate list. Selects the first
        trigger candidate, estimates ``t_trigger`` via the existing level-specific
        estimator, then delegates candidate extraction, inlink ordering, max-size
        application, and service-unit registration to the existing helper methods.
        Returns ``"no_trigger_candidate"`` when no trigger candidate exists, or
        ``"batch_formed"`` when registration completes. Propagates exceptions from
        helper methods without modification.
        """
        if not s.order_control_eligible:
            raise ValueError(
                f"Node {s.name} is not order-control eligible for BATCH formation."
            )
        if s.order_control_type != "batch":
            raise ValueError(
                f"Node {s.name} has order_control_type={s.order_control_type!r}; "
                "expected 'batch' for BATCH formation."
            )

        if not isinstance(t_trigger_level, int) or isinstance(t_trigger_level, bool):
            raise ValueError(
                f"Invalid t_trigger_level={t_trigger_level!r} for node {s.name}; "
                "expected a non-bool int."
            )

        if t_trigger_level not in (0, 1, 2):
            raise ValueError(
                f"Node {s.name} received unsupported t_trigger_level={t_trigger_level}; "
                "supported design levels are 0, 1, and 2."
            )

        trigger_candidates = s.get_order_control_batch_trigger_candidates()
        if blocked_inlinks is not None or trigger_snapshot_keys is not None:
            trigger_candidates = s._filter_batch_trigger_candidates_for_reformation(
                trigger_candidates,
                trigger_snapshot_keys,
                blocked_inlinks,
            )
        if not trigger_candidates:
            return "no_trigger_candidate"

        trigger_vehicle = trigger_candidates[0]

        t_trigger = s._resolve_order_control_batch_t_trigger(
            trigger_vehicle,
            t_trigger_level,
        )

        candidates_by_inlink = s.get_order_control_batch_candidates_by_inlink(t_trigger)
        if not candidates_by_inlink:
            raise ValueError(
                f"Node {s.name} has trigger vehicle {trigger_vehicle.name} with "
                f"t_trigger={t_trigger}, but candidate extraction returned an empty dict."
            )

        ordered_candidates_by_inlink = (
            s.get_ordered_order_control_batch_candidates_by_inlink(
                candidates_by_inlink,
                trigger_vehicle,
            )
        )

        selected_groups_by_inlink = s.apply_order_control_batch_max_size(
            ordered_candidates_by_inlink,
            max_batch_size,
        )
        if not selected_groups_by_inlink:
            raise ValueError(
                f"Node {s.name} has trigger vehicle {trigger_vehicle.name} with "
                f"max_batch_size={max_batch_size}, but max-size application returned "
                "an empty list."
            )

        s.register_order_control_batch_service_units(selected_groups_by_inlink)
        return "batch_formed"

    def _serve_order_control_batch_service_queue_internal(s, shared_blocked_inlinks):
        """
        Internal BATCH service-queue transfer with detailed results.

        ``shared_blocked_inlinks`` is updated in place when a service unit is
        blocked by non-clearance transfer conditions with zero transfers so far in
        this call. The same set is shared across multiple serve calls within one
        ``transfer_batch()`` invocation.
        """
        if (s.last_order_control_inlink is None) != (
            s.last_order_control_entry_timestep is None
        ):
            raise ValueError(
                f"Node {s.name} has inconsistent order-control clearance history: "
                f"last_order_control_inlink={s.last_order_control_inlink!r}, "
                f"last_order_control_entry_timestep="
                f"{s.last_order_control_entry_timestep!r}."
            )

        if not s.order_control_batch_service_queue:
            return {
                "transferred_vehicle_count": 0,
                "clearance_stop": False,
                "arrival_wait_stop": False,
                "blocked_inlinks": set(shared_blocked_inlinks),
            }

        service_units_to_check = list(s.order_control_batch_service_queue)
        transferred_vehicle_count = 0
        clearance_stop = False
        active_inlink = None
        baseline_collector = s.W._order_control_baseline_collector
        pending_baseline_passage_records = (
            [] if baseline_collector is not None else None
        )

        def _finalize_service_queue():
            s.order_control_batch_service_queue.clear()
            for service_unit in service_units_to_check:
                if service_unit["vehicles"]:
                    s.order_control_batch_service_queue.append(service_unit)

        def _finalize_service_queue_and_apply_pending_baseline_passages():
            _finalize_service_queue()
            if baseline_collector is not None:
                for pending_record, pending_outlink_name in pending_baseline_passage_records:
                    baseline_collector.apply_baseline_passage_result(
                        pending_record,
                        s.W.T,
                        pending_outlink_name,
                    )

        def _clearance_satisfied(inlink):
            clearance_required = (
                s.last_order_control_inlink is not None
                and inlink != s.last_order_control_inlink
            )
            if not clearance_required:
                return True
            return (
                s.W.T - s.last_order_control_entry_timestep
                > s.order_control_clearance_timesteps
            )

        def _validate_service_unit_visit(veh, service_unit):
            for required_key in ("batch_id", "inlink", "vehicles", "visit_ids"):
                if required_key not in service_unit:
                    raise ValueError(
                        f"Node {s.name}: service unit is missing required key "
                        f"{required_key!r}."
                    )
            batch_id = service_unit["batch_id"]
            if (
                isinstance(batch_id, bool)
                or not isinstance(batch_id, int)
                or batch_id < 0
            ):
                raise ValueError(
                    f"Node {s.name}: service unit has invalid batch_id={batch_id!r}; "
                    "expected a non-negative int."
                )
            unit_vehicles = service_unit["vehicles"]
            unit_visit_ids = service_unit["visit_ids"]
            if not isinstance(unit_vehicles, list) or not isinstance(unit_visit_ids, list):
                raise ValueError(
                    f"Node {s.name}: service unit batch_id={batch_id} has invalid "
                    f"vehicles={unit_vehicles!r} or visit_ids={unit_visit_ids!r}; "
                    "expected lists."
                )
            if len(unit_vehicles) != len(unit_visit_ids):
                raise ValueError(
                    f"Node {s.name}: service unit batch_id={batch_id} has "
                    f"len(vehicles)={len(unit_vehicles)} and "
                    f"len(visit_ids)={len(unit_visit_ids)}; expected equal lengths."
                )
            if not unit_vehicles:
                raise ValueError(
                    f"Node {s.name}: service unit batch_id={batch_id} has an empty "
                    "vehicles list during service."
                )
            registered_visit_id = unit_visit_ids[0]
            if (
                isinstance(registered_visit_id, bool)
                or not isinstance(registered_visit_id, int)
                or registered_visit_id < 1
            ):
                raise ValueError(
                    f"Node {s.name}: service unit batch_id={batch_id} has invalid "
                    f"registered_visit_id={registered_visit_id!r}; expected a positive int."
                )
            current_visit = veh.order_control_current_visit
            if current_visit is None:
                raise ValueError(
                    f"Vehicle {veh.name} at node {s.name}: order_control_current_visit "
                    f"is None for service unit batch_id={batch_id}, "
                    f"registered visit_id={registered_visit_id}."
                )
            if current_visit["node"] is not s:
                raise ValueError(
                    f"Vehicle {veh.name} at node {s.name}: current visit node "
                    f"{current_visit['node'].name!r} does not match service node "
                    f"{s.name!r} for service unit batch_id={batch_id}, "
                    f"registered visit_id={registered_visit_id}, "
                    f"current visit_id={current_visit['visit_id']}."
                )
            current_visit_id = current_visit["visit_id"]
            if current_visit_id != registered_visit_id:
                raise ValueError(
                    f"Vehicle {veh.name} at node {s.name}: visit_id mismatch for "
                    f"service unit batch_id={batch_id}: registered visit_id="
                    f"{registered_visit_id}, current visit_id={current_visit_id}, "
                    f"current batch_assignment="
                    f"{current_visit.get('batch_assignment')!r}."
                )
            current_batch_assignment = veh.get_order_control_batch_assignment(s)
            if current_batch_assignment is None:
                raise ValueError(
                    f"Vehicle {veh.name} at node {s.name}: current visit "
                    f"batch_assignment is None for service unit batch_id={batch_id}, "
                    f"registered visit_id={registered_visit_id}, "
                    f"current visit_id={current_visit_id}."
                )
            if current_batch_assignment != batch_id:
                raise ValueError(
                    f"Vehicle {veh.name} at node {s.name}: batch_assignment mismatch "
                    f"for service unit batch_id={batch_id}: current "
                    f"batch_assignment={current_batch_assignment}, registered "
                    f"visit_id={registered_visit_id}, current visit_id="
                    f"{current_visit_id}."
                )

        def _validate_service_unit_arrived_vehicle(veh, service_unit):
            batch_id = service_unit["batch_id"]
            inlink = service_unit["inlink"]
            if veh.link is not inlink:
                raise ValueError(
                    f"Vehicle {veh.name} at node {s.name} has veh.link="
                    f"{getattr(veh.link, 'name', veh.link)!r}, expected "
                    f"{inlink.name} for service unit batch_id={batch_id}."
                )
            if veh.route_next_link is None:
                raise ValueError(
                    f"Vehicle {veh.name} at node {s.name} has route_next_link=None "
                    f"for service unit batch_id={batch_id}."
                )

        def _can_transfer(veh, inlink, outlink):
            return (
                outlink is not None
                and len(inlink.vehicles) > 0
                and veh == inlink.vehicles[0]
                and (
                    len(outlink.vehicles) < outlink.number_of_lanes
                    or outlink.vehicles[-outlink.number_of_lanes].x
                    > outlink.delta_per_lane * s.W.DELTAN
                )
                and outlink.capacity_in_remain >= s.W.DELTAN
                and inlink.capacity_out_remain >= s.W.DELTAN
                and s.flow_capacity_remain >= s.W.DELTAN
            )

        def _transfer_vehicle(veh, inlink, outlink):
            s._require_final_transfer_not_prohibited_immediate_u_turn(
                veh,
                inlink,
                outlink,
                "BATCH service queue",
            )
            inlink.cum_departure[-1] += s.W.DELTAN
            outlink.cum_arrival[-1] += s.W.DELTAN
            inlink.traveltime_actual[
                int(veh.link_arrival_time / s.W.DELTAT) :
            ] = s.W.T * s.W.DELTAT - veh.link_arrival_time

            veh.link_arrival_time = s.W.T * s.W.DELTAT

            inlink.capacity_out_remain -= s.W.DELTAN
            outlink.capacity_in_remain -= s.W.DELTAN
            if s.flow_capacity is not None:
                s.flow_capacity_remain -= s.W.DELTAN

            inlink.vehicles.popleft()
            outlink.vehicles_enter_log[s.W.T * s.W.DELTAT] = veh
            veh.link = outlink
            veh.record_successful_physical_link_entry()
            veh.begin_order_control_visit_on_link_entry()
            veh.x = 0

            if veh.follower is not None:
                veh.follower.leader = None
                veh.follower = None

            if len(outlink.vehicles) > 0:
                veh.lane = (outlink.vehicles[-1].lane + 1) % outlink.number_of_lanes
            else:
                veh.lane = 0

            veh.leader = None
            if len(outlink.vehicles) >= outlink.number_of_lanes:
                veh.leader = outlink.vehicles[-outlink.number_of_lanes]
                veh.leader.follower = veh
                assert veh.leader.lane == veh.lane

            x_next = veh.move_remain * outlink.u / inlink.u
            if veh.leader is not None:
                x_cong = veh.leader.x_old - veh.link.delta_per_lane * veh.W.DELTAN
                if x_cong < veh.x:
                    x_cong = veh.x
                if x_next > x_cong:
                    x_next = x_cong

            if x_next >= outlink.length:
                x_next = outlink.length

            veh.x = x_next
            veh.v += veh.x / s.W.DELTAT
            veh.move_remain = 0

            outlink.vehicles.append(veh)
            s.incoming_vehicles.remove(veh)

            s.last_order_control_inlink = inlink
            s.last_order_control_entry_timestep = s.W.T

        for service_unit in service_units_to_check:
            inlink = service_unit["inlink"]

            if transferred_vehicle_count == 0 and inlink in shared_blocked_inlinks:
                continue

            if (
                transferred_vehicle_count > 0
                and active_inlink is not None
                and inlink != active_inlink
            ):
                break

            while service_unit["vehicles"]:
                veh = service_unit["vehicles"][0]

                _validate_service_unit_visit(veh, service_unit)

                if veh not in s.incoming_vehicles:
                    _finalize_service_queue_and_apply_pending_baseline_passages()
                    return {
                        "transferred_vehicle_count": transferred_vehicle_count,
                        "clearance_stop": False,
                        "arrival_wait_stop": True,
                        "blocked_inlinks": set(shared_blocked_inlinks),
                    }

                _validate_service_unit_arrived_vehicle(veh, service_unit)
                outlink = veh.route_next_link

                # Check the attempted move before clearance, capacity, and
                # baseline passage prepare, so a prohibited U-turn is not a wait.
                s._require_final_transfer_not_prohibited_immediate_u_turn(
                    veh,
                    inlink,
                    outlink,
                    "BATCH service queue",
                )

                if not _clearance_satisfied(inlink):
                    clearance_stop = True
                    _finalize_service_queue_and_apply_pending_baseline_passages()
                    return {
                        "transferred_vehicle_count": transferred_vehicle_count,
                        "clearance_stop": clearance_stop,
                        "arrival_wait_stop": False,
                        "blocked_inlinks": set(shared_blocked_inlinks),
                    }

                if not _can_transfer(veh, inlink, outlink):
                    if transferred_vehicle_count == 0:
                        shared_blocked_inlinks.add(inlink)
                        break
                    _finalize_service_queue_and_apply_pending_baseline_passages()
                    return {
                        "transferred_vehicle_count": transferred_vehicle_count,
                        "clearance_stop": clearance_stop,
                        "arrival_wait_stop": False,
                        "blocked_inlinks": set(shared_blocked_inlinks),
                    }

                pending_passage_record = None
                if baseline_collector is not None:
                    registered_visit_id = service_unit["visit_ids"][0]
                    pending_passage_record = (
                        baseline_collector.prepare_baseline_passage_recording(
                            vehicle_name=veh.name,
                            visit_id=registered_visit_id,
                            node_name=s.name,
                        )
                    )

                _transfer_vehicle(veh, inlink, outlink)
                service_unit["vehicles"].pop(0)
                service_unit["visit_ids"].pop(0)
                transferred_vehicle_count += 1
                active_inlink = inlink
                if pending_passage_record is not None:
                    pending_baseline_passage_records.append(
                        (pending_passage_record, outlink.name)
                    )

        _finalize_service_queue_and_apply_pending_baseline_passages()
        return {
            "transferred_vehicle_count": transferred_vehicle_count,
            "clearance_stop": clearance_stop,
            "arrival_wait_stop": False,
            "blocked_inlinks": set(shared_blocked_inlinks),
        }

    def serve_order_control_batch_service_queue(s) -> int:
        """
        Transfer vehicles through registered BATCH service units at this node.

        Processes the formal ``order_control_batch_service_queue`` in order using a
        working list snapshot. Returns the number of Vehicle objects that completed an
        inlink-to-outlink transfer during this call.

        If the head vehicle of a service unit has not yet arrived at the node
        (``vehicle not in incoming_vehicles``), no vehicle is transferred, later
        service units are not evaluated, and the unfinished unit remains in the queue.

        If clearance is required but not yet satisfied, the method waits in the same
        way: no transfer, no later service units, queue order preserved.

        When no vehicle has been transferred yet in this call and the head vehicle
        has arrived and clearance is satisfied but downstream space and capacity
        conditions are not met, the blocked service unit stays at its original queue
        position, same-inlink later service units are skipped, and different-inlink
        later service units are evaluated in order using the same arrival, clearance,
        and capacity checks.

        After the first vehicle transfers in this call, vehicles in the same inlink
        direction are processed FIFO for as long as arrival, clearance, and downstream
        space and capacity allow. Consecutive same-inlink service units are processed
        in the same timestep without a fixed count limit; the total vehicles served
        across multiple units may exceed ``batch_size``.

        If a later vehicle cannot transfer after one or more vehicles have already
        transferred in this call, processing stops for the entire timestep because
        same-inlink followers cannot overtake and different-inlink units cannot satisfy
        direction-change clearance in the same timestep.

        Reaching a different-inlink service unit after at least one transfer in this
        call also ends processing for the timestep.

        Completed service units (empty ``vehicles`` lists) are removed from the formal
        queue when the method returns, including when processing ends early. Unfinished
        units keep their original relative order.
        """
        serve_details = s._serve_order_control_batch_service_queue_internal(set())
        return serve_details["transferred_vehicle_count"]

    def transfer_batch(s) -> dict:
        """
        Run BATCH formation and service-queue transfer at this node.

        Performs one or more formation-and-serve cycles within a single call when
        service produces zero transfers, clearance does not stop evaluation, and
        unassigned trigger candidates from the start-of-call snapshot remain on
        non-blocked inlinks. On normal completion, clears ``incoming_vehicles``.
        If either step raises, ``incoming_vehicles`` is left unchanged and the
        exception propagates unchanged.

        Returns a dict with ``formation_result`` (``"batch_formed"`` or
        ``"no_trigger_candidate"``) and ``transferred_vehicle_count`` (the total
        number of vehicles that completed an inlink-to-outlink transfer in this call).
        """
        trigger_snapshot_keys = s._build_batch_trigger_snapshot_keys()
        blocked_inlinks = set()
        max_form_iterations = len(trigger_snapshot_keys)
        form_iterations = 0
        transferred_vehicle_count = 0
        formation_result = "no_trigger_candidate"
        served_this_call = False

        while True:
            eligible_for_form = bool(
                s._get_reformation_eligible_trigger_candidates(
                    trigger_snapshot_keys, blocked_inlinks
                )
            )
            clearance_blocks_additional_form = served_this_call and (
                s._batch_reformation_clearance_stop(
                    trigger_snapshot_keys, blocked_inlinks
                )
            )
            head_arrival_wait = False
            if s.order_control_batch_service_queue:
                head_vehicles = s.order_control_batch_service_queue[0]["vehicles"]
                if head_vehicles and head_vehicles[0] not in s.incoming_vehicles:
                    head_arrival_wait = True
            should_form = (
                eligible_for_form
                and form_iterations < max_form_iterations
                and not clearance_blocks_additional_form
                and not head_arrival_wait
            )

            if should_form:
                assignments_before = s._count_snapshot_batch_assignments(
                    trigger_snapshot_keys
                )
                formation_result = s.form_order_control_batch(
                    t_trigger_level=s.order_control_batch_t_trigger_level,
                    max_batch_size=s.batch_size,
                    blocked_inlinks=blocked_inlinks,
                    trigger_snapshot_keys=trigger_snapshot_keys,
                )
                form_iterations += 1
                if formation_result == "no_trigger_candidate":
                    break
                assignments_after = s._count_snapshot_batch_assignments(
                    trigger_snapshot_keys
                )
                if assignments_after <= assignments_before:
                    raise ValueError(
                        f"Node {s.name}: BATCH reformation formed a batch without "
                        "registering a new snapshot assignment."
                    )
            elif served_this_call:
                break
            elif not s.order_control_batch_service_queue:
                break

            serve_details = s._serve_order_control_batch_service_queue_internal(
                blocked_inlinks
            )
            served_this_call = True
            transferred_vehicle_count += serve_details["transferred_vehicle_count"]

            if serve_details["clearance_stop"]:
                break
            if serve_details["arrival_wait_stop"]:
                break
            if serve_details["transferred_vehicle_count"] > 0:
                break
            if not eligible_for_form:
                break
            if form_iterations >= max_form_iterations:
                if s._get_reformation_eligible_trigger_candidates(
                    trigger_snapshot_keys, blocked_inlinks
                ):
                    raise ValueError(
                        f"Node {s.name}: BATCH reformation exceeded the snapshot "
                        "iteration limit with remaining eligible trigger candidates."
                    )
                break

        s.incoming_vehicles = []
        return {
            "formation_result": formation_result,
            "transferred_vehicle_count": transferred_vehicle_count,
        }

    # クリアランスなしFCFS。回帰確認・デバッグ用に残す。
    # 本研究で評価対象とする最終的なFCFSモデルとしては使用しない。
    def transfer_fcfs_no_clearance(s):
        """
        FCFS vehicle transfer at an order-control node (clearance-free).

        Retained for regression checks and debugging. Not the final FCFS model used for
        research evaluation. Candidates are ordered by current-visit arrival_time,
        arrival_tiebreaker, and veh.id via ``Vehicle.get_order_control_fcfs_rank_key()``.
        """
        candidates = [
            veh for veh in s.incoming_vehicles
            if veh.route_next_link != None
        ]
        candidates.sort(key=lambda veh: veh.get_order_control_fcfs_rank_key(s))

        for veh in candidates:
            if veh not in s.incoming_vehicles:
                continue
            outlink = veh.route_next_link
            inlink = veh.link
            s._require_final_transfer_not_prohibited_immediate_u_turn(
                veh,
                inlink,
                outlink,
                "FCFS no-clearance",
            )

            if (
                outlink != None
                and len(inlink.vehicles) > 0
                and veh == inlink.vehicles[0]
                and (
                    len(outlink.vehicles) < outlink.number_of_lanes
                    or outlink.vehicles[-outlink.number_of_lanes].x > outlink.delta_per_lane*s.W.DELTAN
                )
                and outlink.capacity_in_remain >= s.W.DELTAN
                and inlink.capacity_out_remain >= s.W.DELTAN
                and s.flow_capacity_remain >= s.W.DELTAN
            ):
                #累積台数関連更新
                inlink.cum_departure[-1] += s.W.DELTAN
                outlink.cum_arrival[-1] += s.W.DELTAN
                inlink.traveltime_actual[int(veh.link_arrival_time/s.W.DELTAT):] = s.W.T*s.W.DELTAT - veh.link_arrival_time

                veh.link_arrival_time = s.W.T*s.W.DELTAT

                inlink.capacity_out_remain -= s.W.DELTAN
                outlink.capacity_in_remain -= s.W.DELTAN
                if s.flow_capacity != None:
                    s.flow_capacity_remain -= s.W.DELTAN

                #リンク間遷移実行
                inlink.vehicles.popleft()
                outlink.vehicles_enter_log[s.W.T*s.W.DELTAT] = veh
                veh.link = outlink
                veh.record_successful_physical_link_entry()
                veh.begin_order_control_visit_on_link_entry()
                veh.x = 0

                if veh.follower != None:
                    veh.follower.leader = None
                    veh.follower = None

                if len(outlink.vehicles) > 0:
                    veh.lane = (outlink.vehicles[-1].lane + 1)%outlink.number_of_lanes
                else:
                    veh.lane = 0

                veh.leader = None
                if len(outlink.vehicles) >= outlink.number_of_lanes:
                    veh.leader = outlink.vehicles[-outlink.number_of_lanes]
                    veh.leader.follower = veh
                    assert veh.leader.lane == veh.lane

                #走り残し処理
                x_next = veh.move_remain*outlink.u/inlink.u
                if veh.leader != None:
                    x_cong = veh.leader.x_old - veh.link.delta_per_lane*veh.W.DELTAN
                    if x_cong < veh.x:
                        x_cong = veh.x
                    if x_next > x_cong:
                        x_next = x_cong

                if x_next >= outlink.length:
                    x_next = outlink.length

                veh.x = x_next
                veh.v += veh.x/s.W.DELTAT
                veh.move_remain = 0

                #今移動した車両の後続車両がトリップ終了待ちの場合，トリップ終了させる
                if len(inlink.vehicles) and inlink.vehicles[0].flag_waiting_for_trip_end:
                    inlink.vehicles[0].end_trip()

                outlink.vehicles.append(veh)
                s.incoming_vehicles.remove(veh)

        #各リンクの先頭のトリップ終了待ち車両をトリップ終了させる
        for link in s.inlinks.values():
            for lane in range(link.number_of_lanes):
                if len(link.vehicles) and link.vehicles[0].flag_waiting_for_trip_end:
                    link.vehicles[0].end_trip()
                else:
                    break

        s.incoming_vehicles = []

    def _fcfs_clearance_passage_judgment(s, veh):
        """
        Judge one arrived FCFS candidate, from top to bottom.

        The return value is the first stage that applies:

        1. ``not_in_incoming``
        2. ``not_physical_head``
        3. ``clearance_not_satisfied``
        4. ``inlink_outflow_capacity_unavailable``
        5. ``node_flow_capacity_unavailable``
        6. ``outlink_missing``
        7. ``outlink_inflow_capacity_unavailable``
        8. ``outlink_entry_space_unavailable``
        9. ``pass``

        Clearance uses the existing direction-change rule. A different inlink
        from the most recent entry must wait until
        ``W.T - last_order_control_entry_timestep`` is greater than
        ``order_control_clearance_timesteps``. This method does not move the
        vehicle and does not update clearance history.
        """
        if veh not in s.incoming_vehicles:
            return "not_in_incoming"

        inlink = veh.link
        outlink = veh.route_next_link
        is_physical_head = (
            len(inlink.vehicles) > 0
            and veh == inlink.vehicles[0]
        )
        if not is_physical_head:
            return "not_physical_head"

        clearance_required = (
            s.last_order_control_inlink is not None
            and inlink != s.last_order_control_inlink
        )
        if clearance_required:
            clearance_ok = (
                s.W.T - s.last_order_control_entry_timestep
                > s.order_control_clearance_timesteps
            )
            if not clearance_ok:
                return "clearance_not_satisfied"

        if inlink.capacity_out_remain < s.W.DELTAN:
            return "inlink_outflow_capacity_unavailable"
        if s.flow_capacity_remain < s.W.DELTAN:
            return "node_flow_capacity_unavailable"
        if outlink == None:
            return "outlink_missing"
        if outlink.capacity_in_remain < s.W.DELTAN:
            return "outlink_inflow_capacity_unavailable"

        entry_has_room = (
            len(outlink.vehicles) < outlink.number_of_lanes
            or outlink.vehicles[-outlink.number_of_lanes].x > outlink.delta_per_lane*s.W.DELTAN
        )
        if not entry_has_room:
            return "outlink_entry_space_unavailable"
        return "pass"

    def transfer_fcfs_clearance(s):
        """
        FCFS vehicle transfer at an order-control node with direction-change clearance.

        Candidates are evaluated in order of current-visit (arrival_time, tiebreaker,
        veh.id) via ``Vehicle.get_order_control_fcfs_rank_key()``. Each candidate is
        then judged from top to bottom: still incoming, inlink physical head,
        clearance, inlink outflow, node flow, outlink inflow, and outlink entry
        space. A vehicle that is not the physical head is skipped, and the next
        candidate is tried. Unmet clearance stops this node scan. An ordinary
        physical-limit shortage skips only that vehicle. On successful transfer,
        last_order_control_inlink is updated with the inlink recorded before
        transfer, and last_order_control_entry_timestep is updated with the
        current timestep.
        """
        candidates = [
            veh for veh in s.incoming_vehicles
            if veh.route_next_link != None
        ]
        candidates.sort(key=lambda veh: veh.get_order_control_fcfs_rank_key(s))

        for veh in candidates:
            if veh not in s.incoming_vehicles:
                continue
            current_inlink = veh.link
            outlink = veh.route_next_link
            inlink = current_inlink
            s._require_final_transfer_not_prohibited_immediate_u_turn(
                veh,
                current_inlink,
                outlink,
                "FCFS clearance",
            )

            judgment = s._fcfs_clearance_passage_judgment(veh)
            if judgment == "not_in_incoming":
                continue
            if judgment == "not_physical_head":
                continue
            if judgment == "clearance_not_satisfied":
                break
            if judgment == "inlink_outflow_capacity_unavailable":
                continue
            if judgment == "node_flow_capacity_unavailable":
                continue
            if judgment == "outlink_missing":
                continue
            if judgment == "outlink_inflow_capacity_unavailable":
                continue
            if judgment == "outlink_entry_space_unavailable":
                continue

            if judgment == "pass":
                baseline_collector = s.W._order_control_baseline_collector
                pending_passage_record = None
                if baseline_collector is not None:
                    current_visit = veh.order_control_current_visit
                    if current_visit is None:
                        passage_visit_id = None
                    else:
                        passage_visit_id = current_visit["visit_id"]
                    pending_passage_record = (
                        baseline_collector.prepare_baseline_passage_recording(
                            vehicle_name=veh.name,
                            visit_id=passage_visit_id,
                            node_name=s.name,
                        )
                    )

                #累積台数関連更新
                inlink.cum_departure[-1] += s.W.DELTAN
                outlink.cum_arrival[-1] += s.W.DELTAN
                inlink.traveltime_actual[int(veh.link_arrival_time/s.W.DELTAT):] = s.W.T*s.W.DELTAT - veh.link_arrival_time

                veh.link_arrival_time = s.W.T*s.W.DELTAT

                inlink.capacity_out_remain -= s.W.DELTAN
                outlink.capacity_in_remain -= s.W.DELTAN
                if s.flow_capacity != None:
                    s.flow_capacity_remain -= s.W.DELTAN

                #リンク間遷移実行
                inlink.vehicles.popleft()
                outlink.vehicles_enter_log[s.W.T*s.W.DELTAT] = veh
                veh.link = outlink
                veh.record_successful_physical_link_entry()
                veh.begin_order_control_visit_on_link_entry()
                veh.x = 0

                if veh.follower != None:
                    veh.follower.leader = None
                    veh.follower = None

                if len(outlink.vehicles) > 0:
                    veh.lane = (outlink.vehicles[-1].lane + 1)%outlink.number_of_lanes
                else:
                    veh.lane = 0

                veh.leader = None
                if len(outlink.vehicles) >= outlink.number_of_lanes:
                    veh.leader = outlink.vehicles[-outlink.number_of_lanes]
                    veh.leader.follower = veh
                    assert veh.leader.lane == veh.lane

                #走り残し処理
                x_next = veh.move_remain*outlink.u/inlink.u
                if veh.leader != None:
                    x_cong = veh.leader.x_old - veh.link.delta_per_lane*veh.W.DELTAN
                    if x_cong < veh.x:
                        x_cong = veh.x
                    if x_next > x_cong:
                        x_next = x_cong

                if x_next >= outlink.length:
                    x_next = outlink.length

                veh.x = x_next
                veh.v += veh.x/s.W.DELTAT
                veh.move_remain = 0

                #今移動した車両の後続車両がトリップ終了待ちの場合，トリップ終了させる
                if len(inlink.vehicles) and inlink.vehicles[0].flag_waiting_for_trip_end:
                    inlink.vehicles[0].end_trip()

                outlink.vehicles.append(veh)
                s.incoming_vehicles.remove(veh)

                s.last_order_control_inlink = current_inlink
                s.last_order_control_entry_timestep = s.W.T

                if baseline_collector is not None and pending_passage_record is not None:
                    baseline_collector.apply_baseline_passage_result(
                        pending_passage_record,
                        s.W.T,
                        outlink.name,
                    )
            else:
                continue

        #各リンクの先頭のトリップ終了待ち車両をトリップ終了させる
        for link in s.inlinks.values():
            for lane in range(link.number_of_lanes):
                if len(link.vehicles) and link.vehicles[0].flag_waiting_for_trip_end:
                    link.vehicles[0].end_trip()
                else:
                    break

        s.incoming_vehicles = []

    def _require_final_transfer_not_prohibited_immediate_u_turn(
        s, vehicle, inlink, outlink, transfer_context
    ):
        """Stop before a final transfer if the move is a prohibited immediate U-turn.

        This is a defense check, not a second route choice. A legal move returns
        without changing state. A prohibited U-turn is not replaced, and
        route_next_link is not rewritten.
        """
        if outlink is None:
            return
        if not s.is_immediate_u_turn(inlink, outlink):
            return
        raise RuntimeError(
            f"final transfer defense ({transfer_context}) at node {s.name!r}: "
            f"Vehicle {vehicle.name!r} from inlink {inlink.name!r} to outlink "
            f"{outlink.name!r} is a prohibited immediate U-turn. "
            "Another outlink is not chosen, and route_next_link is not rewritten."
        )

    def _transfer_one_vehicle_between_links(s, vehicle, inlink, outlink):
        """
        Move one vehicle from inlink to outlink.

        The caller has already decided that this vehicle may pass. This helper
        performs the physical move and, on a baseline fork, collector prepare
        and apply. It does not choose a route, judge clearance, update
        order-control clearance history, or call the downstream observer.
        inlink and outlink are the objects from before the move. They are not
        read again from vehicle.link after vehicle.link changes.
        """
        s._require_final_transfer_not_prohibited_immediate_u_turn(
            vehicle,
            inlink,
            outlink,
            "normal / shared transfer",
        )
        baseline_collector = s.W._order_control_baseline_collector
        pending_passage_record = None
        if baseline_collector is not None:
            current_visit = vehicle.order_control_current_visit
            if current_visit is None:
                passage_visit_id = None
            else:
                passage_visit_id = current_visit["visit_id"]
            pending_passage_record = (
                baseline_collector.prepare_baseline_passage_recording(
                    vehicle_name=vehicle.name,
                    visit_id=passage_visit_id,
                    node_name=s.name,
                )
            )

        inlink.cum_departure[-1] += s.W.DELTAN
        outlink.cum_arrival[-1] += s.W.DELTAN
        inlink.traveltime_actual[int(vehicle.link_arrival_time/s.W.DELTAT):] = s.W.T*s.W.DELTAT - vehicle.link_arrival_time

        vehicle.link_arrival_time = s.W.T*s.W.DELTAT

        inlink.capacity_out_remain -= s.W.DELTAN
        outlink.capacity_in_remain -= s.W.DELTAN
        if s.flow_capacity != None:
            s.flow_capacity_remain -= s.W.DELTAN

        inlink.vehicles.popleft()
        outlink.vehicles_enter_log[s.W.T*s.W.DELTAT] = vehicle
        vehicle.link = outlink
        vehicle.record_successful_physical_link_entry()
        vehicle.begin_order_control_visit_on_link_entry()
        vehicle.x = 0

        if vehicle.follower != None:
            vehicle.follower.leader = None
            vehicle.follower = None

        if len(outlink.vehicles) > 0:
            vehicle.lane = (outlink.vehicles[-1].lane + 1)%outlink.number_of_lanes
        else:
            vehicle.lane = 0

        vehicle.leader = None
        if len(outlink.vehicles) >= outlink.number_of_lanes:
            vehicle.leader = outlink.vehicles[-outlink.number_of_lanes]
            vehicle.leader.follower = vehicle
            assert vehicle.leader.lane == vehicle.lane

        x_next = vehicle.move_remain*outlink.u/inlink.u
        if vehicle.leader != None:
            x_cong = vehicle.leader.x_old - vehicle.link.delta_per_lane*vehicle.W.DELTAN
            if x_cong < vehicle.x:
                x_cong = vehicle.x
            if x_next > x_cong:
                x_next = x_cong

        if x_next >= outlink.length:
            x_next = outlink.length

        vehicle.x = x_next
        vehicle.v += vehicle.x/s.W.DELTAT
        vehicle.move_remain = 0

        if len(inlink.vehicles) and inlink.vehicles[0].flag_waiting_for_trip_end:
            inlink.vehicles[0].end_trip()

        outlink.vehicles.append(vehicle)
        s.incoming_vehicles.remove(vehicle)

        if baseline_collector is not None and pending_passage_record is not None:
            baseline_collector.apply_baseline_passage_result(
                pending_passage_record,
                s.W.T,
                outlink.name,
            )

    def _order_control_clearance_blocks_passage(s, vehicle, inlink):
        """
        Return True when this inlink must wait for order-control clearance.

        One-sided clearance history is RuntimeError. None last inlink, or the
        same inlink, does not wait. A different inlink waits unless
        W.T - last_entry_timestep > order_control_clearance_timesteps.
        """
        last_inlink = s.last_order_control_inlink
        last_timestep = s.last_order_control_entry_timestep
        if (last_inlink is None) != (last_timestep is None):
            raise RuntimeError(
                f"Node {s.name}: vehicle {vehicle.name} has one-sided "
                "order-control clearance history: "
                f"last_order_control_inlink={last_inlink!r}, "
                f"last_order_control_entry_timestep={last_timestep!r}."
            )
        if last_inlink is None:
            return False
        if inlink is last_inlink:
            return False
        clearance_gap = s.W.T - last_timestep
        return not (clearance_gap > s.order_control_clearance_timesteps)

    def _transfer_normal_merge(
        s,
        allowed_vehicles=None,
        enforce_order_control_clearance=False,
    ):
        """
        Run ordinary merge selection without the end-of-transfer cleanup.

        allowed_vehicles is None for standard UXsim merge: every current
        incoming vehicle is a candidate, and order-control clearance is not
        checked or recorded. That does not mean a signalized intersection has
        no safety clearance. All-red time belongs to the signal setting.

        allowed_vehicles as a tuple limits both outlink trials and vehicle
        choice to that fixed set. enforce_order_control_clearance=True checks
        order-control clearance before each selected vehicle moves. If it is
        not satisfied, this helper returns normally and leaves the rest of the
        set for a later timestep. A successful move then updates clearance
        history. This helper does not clear incoming_vehicles.

        When hard_deterministic_mode is False, outlink order is shuffled and
        the vehicle is chosen with W.normal_merge_rng. That Generator is
        sequential and is not a keyed uniform. Hard deterministic mode does
        not shuffle or choose, so it does not consume the Generator.
        """
        outlinks = []
        seen_outlinks = {}
        if allowed_vehicles is None:
            outlink_source = s.incoming_vehicles
        else:
            outlink_source = allowed_vehicles
        for vehicle in outlink_source:
            if allowed_vehicles is not None and vehicle not in s.incoming_vehicles:
                continue
            next_link = vehicle.route_next_link
            if next_link is None:
                continue
            if next_link in seen_outlinks:
                continue
            seen_outlinks[next_link] = True
        for outlink in seen_outlinks:
            lane_index = 0
            while lane_index < outlink.number_of_lanes:
                outlinks.append(outlink)
                lane_index += 1

        if s.W.hard_deterministic_mode == False:
            s.W.normal_merge_rng.shuffle(outlinks)

        for outlink in outlinks:
            if (len(outlink.vehicles) < outlink.number_of_lanes or outlink.vehicles[-outlink.number_of_lanes].x > outlink.delta_per_lane*s.W.DELTAN) and outlink.capacity_in_remain >= s.W.DELTAN and s.flow_capacity_remain >= s.W.DELTAN:
                if allowed_vehicles is None:
                    choice_source = s.incoming_vehicles
                else:
                    choice_source = allowed_vehicles
                vehs = []
                for veh in choice_source:
                    if allowed_vehicles is not None and veh not in s.incoming_vehicles:
                        continue
                    if veh == veh.link.vehicles[0] and veh.route_next_link == outlink and (s.signal_phase in veh.link.signal_group or len(s.signal)<=1) and veh.link.capacity_out_remain >= s.W.DELTAN:
                        vehs.append(veh)
                if len(vehs) == 0:
                    continue
                merge_priorities = np.array([veh.link.merge_priority for veh in vehs], dtype=float)
                if sum(merge_priorities) == 0:
                    merge_priorities = np.ones(len(merge_priorities))
                if s.W.hard_deterministic_mode == False:
                    veh = s.W.normal_merge_rng.choice(vehs, p=merge_priorities/sum(merge_priorities))
                else:
                    veh = max(zip(merge_priorities, vehs), key=lambda x:x[0])[1]

                inlink = veh.link
                if enforce_order_control_clearance is True:
                    clearance_blocks = s._order_control_clearance_blocks_passage(
                        veh,
                        inlink,
                    )
                    if clearance_blocks:
                        return

                s._transfer_one_vehicle_between_links(veh, inlink, outlink)

                if enforce_order_control_clearance is True:
                    s.last_order_control_inlink = inlink
                    s.last_order_control_entry_timestep = s.W.T

    def _finish_node_transfer(s):
        """
        End waiting trips at inlink heads and clear incoming_vehicles.

        Called once from Node.transfer after a normal return. Not called when
        transfer raises. Does not call the downstream observer.
        """
        for link in s.inlinks.values():
            for lane in range(link.number_of_lanes):
                if len(link.vehicles) and link.vehicles[0].flag_waiting_for_trip_end:
                    link.vehicles[0].end_trip()
                else:
                    break

        s.incoming_vehicles = []

    def transfer(s):
        """
        Transfers vehicles between links at the node.

        Notes
        -----
        This method handles the transfer of vehicles from one link to another at the node.
        A vehicle is eligible for transfer if:

        - The next link it intends to move to has space.
        - The vehicle has the right signal phase to proceed.
        - The current link has enough capacity to allow the vehicle to exit.
        - The node capacity is not exceeded.

        FCFS and batch return before ordinary merge. An eligible time_value node
        tries TVT-MP ranks, then the same end-of-transfer cleanup. Other nodes
        use ordinary merge. The downstream observer stays outside this method.
        """
        if s.order_control_eligible and s.order_control_type == "fcfs":
            s.transfer_fcfs_clearance()
            return

        if s.order_control_eligible and s.order_control_type == "batch":
            s.transfer_batch()
            return

        if s.order_control_eligible is True and s.order_control_type == "time_value":
            from uxsim.order_control_tvt_mp_physical_transfer import (
                transfer_tvt_mp_passage_attempts,
            )
            transfer_tvt_mp_passage_attempts(s)
            s._finish_node_transfer()
            return

        s._transfer_normal_merge()
        s._finish_node_transfer()

    def update(s):
        """
        Make necessary updates when the timestep is incremented.
        """
        s.signal_control()
        s.flow_capacity_update()
        if s.user_function is not None:
            s.user_function(s)


class Link:
    """
    Link in a network.
    """
    def __init__(s, W: "World", name: str, start_node: Node|str, end_node: Node|str, length: float, free_flow_speed: float=20, jam_density: float=0.2, jam_density_per_lane: float|None=None, number_of_lanes: int=1, merge_priority: float=1, signal_group: list[int]=[0], capacity_out: float|None=None, capacity_in: float|None=None, eular_dx=None, attribute=None, user_attribute=None, user_function=None, auto_rename=False):
        """
        Create a link.

        Parameters
        ----------
        W : object
            The world to which the link belongs.
        name : str | None
            The name of the link. If None, the name is automatically generated as "{start_node.name}-{end_node.name}".
        start_node : str | Node
            The name of the start node of the link.
        end_node : str | Node
            The name of the end node of the link.
        length : float
            The length of the link.
        free_flow_speed : float, optional
            The free flow speed on the link, default is 20.
        jam_density : float, optional  
            The jam density on the link, default is 0.2. If jam_density_per_lane is specified, this value is ignored.
        jam_density_per_lane : float, optional
            The jam density per lane on the link. If specified, it overrides the jam_density value.
        number_of_lanes : int, optional
            The number of lanes on the link, default is 1.
        merge_priority : float, optional
            The priority of the link when merging at the downstream node, default is 1.
        signal_group : int or list, optional
            The signal group(s) to which the link belongs, default is 0. If `signal_group` is int, say 0, it becomes green if `end_node.signal_phase` is 0. If `signal_group` is list, say [0,1], it becomes green if the `end_node.signal_phase` is 0 or 1.
        capacity_out : float, optional
            The capacity out of the link, default is calculated based on other parameters.
        capacity_in : float, optional
            The capacity into the link, default is calculated based on other parameters.
        eular_dx : float, optional
            The space aggregation size for link traffic state computation, default is 1/10 of link length or free flow distance per simulation step, whichever is larger.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        user_attribute : any, optional
            Additional (meta) attributes defined by users. Same functionality to `attribute`, but with more understandable name.
        user_function : func, optional
            User-defined custom function that is automatically called when the timestep is incremented (more precisely, when `update()` is called). It takes only one argument: the Link object itself. Example: The following code prints the current number of vehicles on the link at each timestep. If user_function=None (default), no functions will be executed.

            >>> def user_function(link):
            >>>     print(len(link.vehicles))
            >>> W = World(...)
            >>> W.addLink("link", "node1", "node2, 1000, user_function=user_function)
            >>> ... #define your scenario
            >>> W.exec_simulation()

        auto_rename : bool, optional
            Whether to automatically rename the link if the name is already used. Default is False (raise an exception).

        Attributes
        ----------
        speed : float
            Average speed of traffic on the link.
        density : float
            Density of traffic on the link.
        flow : float
            Flow of traffic on the link.
        num_vehicles : float
            Number of vehicles on the link.
        num_vehicles_queue : float
            Number of slow vehicles (due to congestion) on the link.
        free_flow_speed : float
            Free flow speed of the link.
        jam_density : float
            Jam density of the link.
        capacity_out : float
            Capacity for outflow from the link.
        capacity_in : float
            Capacity for inflow to the link.
        merge_priority : float
            The priority of the link when merging at the downstream node.
        """

        s.W = W
        #起点・終点ノード
        s.start_node = s.W.get_node(start_node)
        s.end_node = s.W.get_node(end_node)

        #リンク長
        s.length = length

        #車線数
        s.number_of_lanes = int(number_of_lanes)
        if s.number_of_lanes != number_of_lanes:
            raise ValueError(f"number_of_lanes must be an integer. Got {number_of_lanes} at {s}.")
        

        #フローモデルパラメータ:per link

        s.u = free_flow_speed
        s.kappa = jam_density
        if jam_density == 0.2 and jam_density_per_lane != None:
            s.kappa = jam_density_per_lane*number_of_lanes
        if jam_density != 0.2 and jam_density_per_lane != None:
            s.kappa = jam_density_per_lane*number_of_lanes
            warnings.warn(f"{s}: jam_density is ignored because jam_density_per_lane is set.", UserWarning)
        s.tau = s.W.REACTION_TIME/s.number_of_lanes
        s.w = 1/s.tau/s.kappa
        s.capacity = s.u*s.w*s.kappa/(s.u+s.w)
        s.delta = 1/s.kappa
        s.delta_per_lane = s.delta*s.number_of_lanes #m/veh for each lane. used for car-following model per lane
        s.q_star = s.capacity   #flow capacity
        s.k_star = s.capacity/s.u   #critical density
        
        s.free_flow_speed = free_flow_speed
        s.jam_density = jam_density
        s.jam_density_per_lane = jam_density_per_lane


        #合流時優先度
        s.merge_priority = merge_priority

        #リンク内車両一覧
        s.vehicles = deque()

        #流入した車両一覧．t: Vehicle
        s.vehicles_enter_log = {}

        #旅行時間
        s.traveltime_instant = []

        #経路選択補正
        s.route_choice_penalty = 0

        #累積図関係
        s.cum_arrival = []
        s.cum_departure = []
        s.traveltime_actual = []

        #信号関係
        s.signal_group = signal_group
        if type(s.signal_group) == int:
            s.signal_group = [s.signal_group]

        #流出容量
        s.capacity_out = capacity_out
        if capacity_out == None:
            s.capacity_out = s.capacity*2
            #todo_later: capacity_outは微妙にバグがあるらしい（多分離散化誤差）．少なくとも未設定時にはバグが顕在化しないように2倍にしている
        s.capacity_out_remain = s.capacity_out*s.W.DELTAT

        #流入容量
        s.capacity_in = capacity_in
        if capacity_in == None:
            s.capacity_in = s.capacity*2
            s.capacity_in_remain = s.capacity*2
        else:
            s.capacity_in_remain = s.capacity_in*s.W.DELTAT

        s.id = len(s.W.LINKS)
        s.name = name
        if s.name == None:
            s.name = s.start_node.name+"-"+s.end_node.name
        s.auto_rename = auto_rename
        if s.name in s.W.LINKS_NAME_DICT.keys():
            if auto_rename:
                s.name = s.name+"_renamed"+"".join(s.W.rng.choice(list(string.ascii_letters + string.digits), size=8))
            else:
                raise ValueError(f"Link name {s.name} already used by another link. Please specify a unique name.")
        s.W.LINKS.append(s)
        s.W.LINKS_NAME_DICT[s.name] = s
        s.start_node.outlinks[s.name] = s
        s.end_node.inlinks[s.name] = s

        s.attribute = attribute
        s.user_attribute = user_attribute
        s.user_function = user_function


        #リアルタイムリンク状態（外部から参照する用）
        s._speed = -1 #リンク全体の平均速度
        s._density = -1
        s._flow = -1
        s._num_vehicles = -1 #車両数
        s._num_vehicles_queue = -1 #自由流速度未満の車両数

        #より正確な車両軌跡
        s.tss = []
        s.xss = []
        s.cs = []
        s.ls = []
        s.names = []

        s.eular_dx = eular_dx
        if eular_dx == None:
            s.edie_dx = s.length/10
            if s.edie_dx < s.u*s.W.DELTAT:
                s.edie_dx = s.u*s.W.DELTAT


    def __repr__(s):
        return f"<Link {s.name}>"

    def init_after_tmax_fix(s):
        """
        Initalization before simulation execution.
        """

        #Euler型交通状態
        s.edie_dt = s.W.EULAR_DT
        s.edie_dx = s.edie_dx
        s.k_mat = np.zeros([int(s.W.TMAX/s.edie_dt)+1, int(s.length/s.edie_dx)])
        s.q_mat = np.zeros(s.k_mat.shape)
        s.v_mat = np.zeros(s.k_mat.shape)
        s.tn_mat = np.zeros(s.k_mat.shape)
        s.dn_mat = np.zeros(s.k_mat.shape)
        s.an = s.edie_dt*s.edie_dx

        #累積
        s.traveltime_actual = np.array([s.length/s.u for t in range(s.W.TSIZE)])

    def update(s):
        """
        Make necessary updates when the timestep is incremented.
        """
        s.in_out_flow_constraint()

        s.set_traveltime_instant()
        s.cum_arrival.append(0)
        s.cum_departure.append(0)
        if len(s.cum_arrival) > 1:
            s.cum_arrival[-1] = s.cum_arrival[-2]
            s.cum_departure[-1] = s.cum_departure[-2]

        if s.user_function is not None:
            s.user_function(s)

        #リアルタイム状態リセット
        s._speed = -1
        s._density = -1
        s._flow = -1
        s._num_vehicles = -1
        s._num_vehicles_queue = -1

    def in_out_flow_constraint(s):
        """
        Link capacity updates.
        """
        #リンク流入出率を流出容量以下にするための処理．一タイムステップ当りに通り抜ける最大数を確保する
        if s.capacity_in != None:
            if s.capacity_out_remain < s.W.DELTAN*s.number_of_lanes:
                s.capacity_out_remain += s.capacity_out*s.W.DELTAT
            if s.capacity_in_remain < s.W.DELTAN*s.number_of_lanes:
                s.capacity_in_remain += s.capacity_in*s.W.DELTAT
        else:
            s.capacity_out_remain = 10e10
            s.capacity_in_remain = 10e10

    def set_traveltime_instant(s):
        """
        Compute instantaneous travel time.
        """
        if s.W.T%s.W.instantaneous_TT_timestep_interval == 0:
            if s.speed > 0:
                s.traveltime_instant.append(s.length/s.speed)
            else:
                s.traveltime_instant.append(s.length/(s.u/100))
        else:
            s.traveltime_instant.append(s.traveltime_instant[-1])


    def arrival_count(s, t: float) -> float:
        """
        Get cumulative vehicle count of arrival to this link on time t.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The cumulative arrival vehicle count.
        """
        tt = int(t//s.W.DELTAT)
        if tt >= len(s.cum_arrival):
            return s.cum_arrival[-1]
        if tt < 0:
            return s.cum_arrival[0]
        return s.cum_arrival[tt]

    def departure_count(s, t: float) -> float:
        """
        Get cumulative vehicle count of departure from this link on time t.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The cumulative departure vehicle count.
        """
        tt = int(t//s.W.DELTAT)
        if tt >= len(s.cum_departure):
            return s.cum_departure[-1]
        if tt < 0:
            return s.cum_departure[0]
        return s.cum_departure[tt]
    
    def num_vehicles_t(s, t: float) -> float:
        """
        Get number of vehicles on this link on time t.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The number of vehicles.
        """
        return s.arrival_count(t)-s.departure_count(t)
   
    def average_density(s, t: float) -> float:
        """
        Get average density of this link on time t.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The average density.
        """
        return float(s.num_vehicles_t(t)/s.length)

    def instant_travel_time(s, t: float) -> float:
        """
        Get instantaneous travel time of this link on time t.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The instantaneous travel time.
        """
        tt = int(t//s.W.DELTAT)
        if tt >= len(s.traveltime_instant):
            return s.traveltime_instant[-1]
        if tt < 0:
            return s.traveltime_instant[0]
        return s.traveltime_instant[tt]
    
    def actual_travel_time(s, t: float) -> float:
        """
        Get actual travel time of vehicle who enters this link on time t. Note that small error may occur due to fractional processing.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The actual travel time.
        """
        tt = int(t//s.W.DELTAT)
        if tt >= len(s.traveltime_actual):
            return s.traveltime_actual[-1]
        if tt < 0:
            return s.traveltime_actual[0]
        return s.traveltime_actual[tt]

    def average_speed(s, t: float) -> float:
        """
        Get average speed (=inverse of instantaneous travel time) of this link on time t.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The instantaneous travel time.
        """
        return float(s.length/s.instant_travel_time(t))

    def average_flow(s, t: float) -> float:
        """
        Get average flow of this link on time t.

        Parameters
        ----------
        t : float
            Time in seconds.

        Returns
        -------
        float
            The average flow.
        """
        return float(s.average_speed(t)*s.average_density(t))

    #getter/setter
    @property
    def speed(s):
        if s._speed == -1:
            if len(s.vehicles):
                s._speed = np.average([veh.v for veh in s.vehicles])
            else:
                s._speed = s.u
        return s._speed

    @property
    def density(s):
        if s._density == -1:
            s._density = s.num_vehicles/s.length
        return s._density

    @property
    def flow(s):
        if s._flow == -1:
            s._flow = s.density*s.speed
        return s._flow

    @property
    def num_vehicles(s):
        if s._num_vehicles == -1:
            s._num_vehicles = len(s.vehicles)*s.W.DELTAN
        return s._num_vehicles

    @property
    def num_vehicles_queue(s):
        if s._num_vehicles_queue == -1:
            s._num_vehicles_queue = sum([veh.v < s.u for veh in s.vehicles])*s.W.DELTAN
        return s._num_vehicles_queue

    #Disabled temporally to avoid cirtical bugs related to scenario writer/reader. Instead, change_*() are added
    # @property
    # def free_flow_speed(s):
    #     return s.u

    # @free_flow_speed.setter
    # def free_flow_speed(s, new_value):
    #     if new_value >= 0:
    #         s.u = new_value
    #         s.w = 1/s.tau/s.kappa
    #         s.capacity = s.u*s.w*s.kappa/(s.u+s.w)
    #         s.delta = 1/s.kappa
    #     else:
    #         warnings.warn(f"ignored negative free_flow_speed at {s}", UserWarning)

    # @property
    # def jam_density(s):
    #     return s.kappa

    # @jam_density.setter
    # def jam_density(s, new_value):
    #     if new_value >= 0:
    #         s.kappa = new_value
    #         s.w = 1/s.tau/s.kappa
    #         s.capacity = s.u*s.w*s.kappa/(s.u+s.w)
    #         s.delta = 1/s.kappa
    #     else:
    #         warnings.warn(f"ignored negative jam_density at {s}", UserWarning)

    def change_free_flow_speed(s, new_value):
        if new_value >= 0:
            s.free_flow_speed = new_value
            s.u = new_value
            s.w = 1/s.tau/s.kappa
            s.capacity = s.u*s.w*s.kappa/(s.u+s.w)
            s.delta = 1/s.kappa
        else:
            warnings.warn(f"ignored negative free_flow_speed at {s}", UserWarning)

    def change_jam_density(s, new_value):
        if new_value >= 0:
            s.free_jam_density = new_value
            s.kappa = new_value
            s.w = 1/s.tau/s.kappa
            s.capacity = s.u*s.w*s.kappa/(s.u+s.w)
            s.delta = 1/s.kappa
            s.delta_per_lane = s.delta*s.number_of_lanes
        else:
            warnings.warn(f"ignored negative jam_density at {s}", UserWarning)




class Vehicle:
    """
    Vehicle or platoon in a network.

    Optional research attributes for order-exchange studies: vot_true, vot_declared, payment_paid, payment_received, order_exchange_log, participates_in_order_exchange, order_control_node_arrival_times, order_control_node_arrival_tiebreakers, order_control_earliest_arrival_timesteps, order_control_batch_assignments.
    """
    def __init__(s, W: "World", orig: Node|str, dest: Node|str, departure_time:int|float, name: str|None=None, route_pref: dict=None, route_choice_principle=None, mode: str="single_trip", links_prefer: list=[], links_avoid: list=[], trip_abort: int=1, departure_time_is_time_step: int=0, attribute=None, user_attribute=None, user_function=None, auto_rename=False, vot_true=None, vot_declared=None, payment_paid=0, payment_received=0, order_exchange_log=None, participates_in_order_exchange=False):
        """
        Create a vehicle (more precisely, platoon).

        Parameters
        ----------
        W : object
            The world to which the vehicle belongs.
        orig : str | Node
            The origin node.
        dest : str | Node
            The destination node.
        departure_time : int | float
            The departure time of the vehicle. This can be timestep or time in second.
        name : str, optional
            The name of the vehicle, default is the id of the vehicle.
        route_pref : dict, optional
            The preference weights for links, default is 0 for all links.
        route_choice_principle : str, optional
            The route choice principle of the vehicle, default is the network's route choice principle.
        mode : str, optional
            The mode of the vehicle. Available options are "single_trip" and "taxi", default is "single_trip".
            "single_trip": The vehicle makes a single trip from the origin to the destination.
            "taxi": The vehicle serves multiple trips by specifying sequence of destinations. The destination list `Vehicle.dest_list` can be dynamically updated externaly.
        links_prefer : list of str, optional
            The names of the links the vehicle prefers, default is empty list.
        links_avoid : list of str, optional
            The names of the links the vehicle avoids, default is empty list.
        trip_abort : int, optional
            Whether to abort the trip if a dead end is reached, default is 1.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        user_attribute : any, optional
            Additional (meta) attributes defined by users. Same functionality to `attribute`, but with more understandable name.
        user_function : func, optional
            User-defined custom function that is automatically called when the timestep is incremented (more precisely, when `update()` is called). It takes only one argument: the Vehicle object itself. Example: The following code prints the current speed of vehicle at each timestep. If user_function=None (default), no functions will be executed.

            >>> def user_function(veh):
            >>>     print(veh.speed))
            >>> W = World(...)
            >>> ... #define your scenario
            >>> W.addVehicle("orig", "dest", 100, user_function=user_function)
            >>> W.exec_simulation()

        auto_rename : bool, optional
            Whether to automatically rename the vehicle if the name is already used. Default is False.
        vot_true : float, optional
            True value of time (VOT) for research use. Default is None.
        vot_declared : float, optional
            VOT declared to an intersection control system for research use. Default is None.
        payment_paid : float, optional
            Cumulative payment made by the vehicle for research use. Default is 0.
        payment_received : float, optional
            Cumulative payment received by the vehicle for research use. Default is 0.
        order_exchange_log : list, optional
            Log of order-exchange events involving this vehicle for research use. Default is None (initialized to an empty list).
        participates_in_order_exchange : bool, optional
            Whether this vehicle participates in order-exchange control for research use. Default is False.

        Attributes
        ----------
        order_control_node_arrival_times : dict
            Legacy compatibility record of this vehicle's first arrival time, in seconds, at each
            order-control node. Keys are node names. A later visit to the same node does not overwrite
            this dict. It is not the record of the current visit. The current visit's arrival time is
            stored on ``order_control_current_visit``. Initialized to an empty dict.
        order_control_node_arrival_tiebreakers : dict
            Legacy compatibility record of this vehicle's first-arrival tiebreaker at each order-control
            node. Keys are node names. A later visit to the same node does not overwrite this dict. It is
            not the record of the current visit. The current visit's tiebreaker is stored on
            ``order_control_current_visit``. The stored value is one fixed uniform in ``[0, 1)``. Its
            domain is ``arrival_tiebreaker``. Its key is the vehicle's formal name, the node's formal
            name, and the node visit number. The first visit and a later visit use that same domain and
            key shape, and the node visit number separates the events. ``W.rng`` and
            ``W.order_control_rng`` are not used. Initialized to an empty dict.
        order_control_earliest_arrival_timesteps : dict
            BATCH research attribute mapping each downstream node name to the earliest arrival timestep
            (timestep units) estimated at link entry under free-flow conditions. Initialized to an empty dict.
        order_control_batch_assignments : dict
            Legacy compatibility record mapping each order-control node name to the batch_id
            assigned on this vehicle's first visit at that node. On revisit to the same node,
            the first-visit value in this dict is not overwritten. Not used for current BATCH
            assignment control; candidate selection, prefix checks, t_trigger input validation,
            and service-unit serving consult ``order_control_current_visit["batch_assignment"]``
            instead. For the current visit, ``None`` means unassigned and a non-negative int means
            an assigned batch_id. This dict is not a formal record of assignment across all visits.
            Initialized to an empty dict at this stage; no entries are written yet.
        order_control_visit_id : int
            Last issued visit number for order-control target nodes on this vehicle. ``0`` means no such
            visit has started yet. Initialized to ``0``.
        order_control_current_visit : dict or None
            Current visit state for the order-control target node this vehicle is approaching, or ``None``
            when not approaching such a node. Initialized to ``None``. When present, ``arrival_time`` holds
            the simulation time in seconds when this visit was first registered in the node's
            ``incoming_vehicles`` list. ``arrival_tiebreaker`` stays ``None`` until that arrival is
            recorded, and the same visit does not generate it again. The recorded value is one fixed
            uniform in ``[0, 1)``. Its domain is ``arrival_tiebreaker``. Its key is the vehicle's formal
            name, the node's formal name, and the node visit number. The first visit and a later visit
            use that same domain and key shape, and the node visit number separates the events.
            ``W.rng`` and ``W.order_control_rng`` are not used.
        """

        s.W = W
        #出発・目的地ノード
        s.orig = s.W.get_node(orig)
        s.dest = s.W.get_node(dest)

        #出発・到着時刻
        if departure_time_is_time_step:#互換性のため，departure_timeは常にタイムステップ表記 -> TODO: 要訂正！
            s.departure_time: int = departure_time
        else:
            s.departure_time: int = int(departure_time/s.W.DELTAT)
        s.departure_time_in_second: float = departure_time*s.W.DELTAT  #TODO: temporal workaround
        s.arrival_time: int = -1
        s.link_arrival_time: float = -1
        s.travel_time: float = -1

        #状態：home, wait, run，end
        s.state: str = "home"

        #リンク内位置
        s.link: Link|None = None
        s.x: float = 0
        s.x_next: float = 0
        s.x_old: float = 0
        s.v: float = 0

        #走行車線
        s.lane: int = 0

        #先行・後行車
        s.leader: Vehicle|None = None
        s.follower: Vehicle|None = None

        #トリップ終了準備フラグ
        s.flag_waiting_for_trip_end = 0

        #リンク端部の走り残し処理
        s.move_remain = 0   #リンク移動後に走り続ける余力

        #経路選択
        if route_choice_principle == None:
            s.route_choice_principle = s.W.route_choice_principle
        else:
            s.route_choice_principle = route_choice_principle

        #private vehicle or taxi
        s.mode = mode
        s.dest_list: list[Node] = []

        #dict of events that are triggered when this vehicle reaches a certain node {Node: func}
        s.node_event = dict()

        #希望リンク重み：{link.id:重み}
        if route_pref == None:
            if s.W.route_pref_for_vehs == None:
                s.W.route_pref_for_vehs = {l.id:0 for l in s.W.LINKS}
            s.route_pref = copy.copy(s.W.route_pref_for_vehs)
        else:
            s.route_pref = {l.id:route_pref[l] for l in route_pref.keys()}

        #these links will be always chosen or not chosen when choosing next link at each node. This is not used anymore. keeping for backward compatibility
        s.links_prefer = [s.W.get_link(l) for l in links_prefer]
        s.links_avoid = [s.W.get_link(l) for l in links_avoid]

        s.specified_route = None

        #行き止まりに行ってしまったときにトリップを止める
        s.trip_abort = trip_abort
        s.flag_trip_aborted = 0

        #log
        s.log_t = [] #時刻
        s.log_state = [] #状態
        s.log_link = [] #リンク
        s.log_x = [] #位置
        s.log_s = [] #車頭距離
        s.log_v = [] #現在速度
        s.log_lane = [] #車線
        s.color = (s.W.rng.random(), s.W.rng.random(), s.W.rng.random())

        s.log_t_link = [[int(s.departure_time*s.W.DELTAT), "home"]] #route-level log. It records the time and link when the vehicle entered new link
        s.link_old = None
        
        s.distance_traveled = 0

        s.attribute = attribute
        s.user_attribute = user_attribute
        s.user_function = user_function

        s.vot_true = vot_true
        s.vot_declared = vot_declared
        s.payment_paid = payment_paid
        s.payment_received = payment_received
        s.order_exchange_log = [] if order_exchange_log is None else order_exchange_log
        s.participates_in_order_exchange = participates_in_order_exchange
        s.order_control_node_arrival_times = {}
        s.order_control_node_arrival_tiebreakers = {}
        s.order_control_earliest_arrival_timesteps = {}
        s.order_control_batch_assignments = {}
        s.order_control_visit_id = 0
        s.order_control_current_visit = None
        # Route-choice identity. These counters do not themselves choose a
        # link. Link entry counts accumulate for the life of the vehicle.
        # The in-trip attempt is the number of probabilistic choices at the
        # end of the link the vehicle is on now. The origin attempt is the
        # number of probabilistic choices before the first link.
        # Node.generate increments the origin attempt, and
        # route_next_link_choice increments the in-trip attempt, only after
        # an ordinary choice among two or more candidates succeeds. Zero
        # candidates, one candidate, hard deterministic mode, and a specified
        # route do not increment either attempt. Entering a new link resets
        # only the in-trip attempt. The origin attempt is not reset on entry.
        s.link_entry_count_by_link_name = {}
        s.current_link_route_choice_attempt_count = 0
        s.origin_route_choice_attempt_count = 0

        s.id = len(s.W.VEHICLES)
        if name != None:
            s.name = name
        else:
            s.name = str(s.id)
        if s.name in s.W.VEHICLES.keys():
            if auto_rename:
                s.name = s.name+"_renamed"+"".join(s.W.rng.choice(list(string.ascii_letters + string.digits), size=8))
            else:
                raise ValueError(f"Vehicle name {s.name} already used by another vehicle. Please specify a unique name.")
        s.W.VEHICLES[s.name] = s
        s.W.VEHICLES_LIVING[s.name] = s

    def __repr__(s):
        return f"<Vehicle {s.name}: {s.state}, x={s.x}, link={s.link}>"

    def update(s):
        """
        Updates the vehicle's state and position.

        Notes
        -----
        This method updates the state and position of the vehicle based on its current situation.

        - If the vehicle is at "home", it checks if the current time matches its departure time. If so, the vehicle's state is set to "wait" and it is added to the generation queue of its origin node.
        - If the vehicle is in the "wait" state, it remains waiting at its departure node.
        - If the vehicle is in the "run" state, it updates its speed and position. If the vehicle reaches the end of its current link, it either ends its trip if it has reached its destination, or requests a transfer to the next link.
        - If the vehicle's state is "end" or "abort", no further actions are taken.
        """
        s.record_log()

        if s.state == "home":
            #depart
            if s.W.T >= s.departure_time:
                s.state = "wait"
                s.orig.generation_queue.append(s)
        if s.state == "wait":
            #wait at the vertical queue at the origin node
            if s.W.route_choice_update_gradual:
                s.route_pref_update()
            pass
        if s.state == "run":
            #drive within the link
            s.v = (s.x_next-s.x)/s.W.DELTAT
            s.x_old = s.x
            s.x = s.x_next

            #at the end of the link
            if s.x == s.link.length:
                if s.link.end_node in s.node_event.keys():
                    s.node_event[s.link.end_node]()
                
                if s.W.route_choice_update_gradual:
                    s.route_pref_update()
                
                if s.link.end_node == s.dest:
                    if s.mode == "single_trip":
                        #prepare for trip end
                        s.flag_waiting_for_trip_end = 1
                        if s.link.vehicles[0] == s:
                            s.end_trip()
                    elif s.mode == "taxi":
                        #proceed to next destination
                        if len(s.dest_list) > 0:
                            s.dest = s.dest_list.pop(0)
                        else:
                            s.dest = None
                            s.dest_list = []
                        s.route_pref_update(weight=1)
                        s.route_next_link_choice()
                        node = s.link.end_node
                        node.incoming_vehicles.append(s)
                        s.record_order_control_node_arrival(node)

                elif len(s.link.end_node.outlinks.values()) == 0 and s.trip_abort == 1:
                    #prepare for trip abort due to dead end
                    s.flag_trip_aborted = 1
                    s.route_next_link = None
                    s.flag_waiting_for_trip_end = 1
                    if s.link.vehicles[0] == s:
                        s.end_trip()

                else:
                    #request link transfer
                    s.route_next_link_choice()
                    node = s.link.end_node
                    node.incoming_vehicles.append(s)
                    s.record_order_control_node_arrival(node)
        
        if s.state in ["end", "abort"] :
            #ended the trip
            pass

        if s.user_function is not None:
            s.user_function(s)

    def end_trip(s):
        """
        Procedure when the vehicle finishes its trip.
        """
        s.state = "end"

        s.link.cum_departure[-1] += s.W.DELTAN
        s.link.traveltime_actual[int(s.link_arrival_time/s.W.DELTAT):] = (s.W.T+1)*s.W.DELTAT - s.link_arrival_time  #端部の挙動改善 todo: 精査

        if s.follower != None:
            s.follower.leader = None

        s.link.vehicles.popleft()
        s.link = None
        s.x = 0
        s.arrival_time = s.W.T  #TODO: arrival_timeもタイムステップ表記．要修正
        s.travel_time = (s.arrival_time - s.departure_time)*s.W.DELTAT
        s.W.VEHICLES_RUNNING.pop(s.name)
        s.W.VEHICLES_LIVING.pop(s.name)

        if s.flag_trip_aborted:
            s.state = "abort"
            s.arrival_time = -1
            s.travel_time = -1

        s.record_log(enforce_log=1)

        if s.W.reduce_memory_delete_vehicle_route_pref:
            s.route_pref = None

    def carfollow(s):
        """
        Drive withing a link.
        """
        s.x_next = s.x + s.link.u*s.W.DELTAT
        if s.leader != None:
            x_cong = s.leader.x - s.link.delta_per_lane*s.W.DELTAN
            if x_cong < s.x:
                x_cong = s.x
            if s.x_next > x_cong:
                s.x_next = x_cong

        if s.x_next > s.link.length:
            s.move_remain = s.x_next - s.link.length
            s.x_next = s.link.length
    
    def enforce_route(s, route, set_avoid=False):
        """
        Enforce the vehicle to use the specified route. The route should connect the origin to the destination. TODO: add consistency check.

        Parameters
        ----------
        route : List of Link
            The route for this vehicle.
        set_avoid : bool
            If True, the vehicle only travel the links in `route` argument. This is very strict. If the route is not consistent (e.g., the route does not completely connect between the origin and the destination), it will raise an exception.
        """
        route = [s.W.get_link(l) for l in route]

        s.specified_route = route

        #for backward compatibility
        s.links_prefer = [s.W.get_link(l) for l in route]
        if set_avoid:
            s.links_avoid = [s.W.get_link(l) for l in s.W.LINKS if l not in s.links_prefer]

    def route_pref_update(s, weight=1):
        """
        Updates the vehicle's link preferences for route choice.

        Parameters
        ----------
        weight : float
            The weight for updating the link preferences based on the recent travel time.
            Should be in the range [0, 1], where 0 means the old preferences are fully retained and 1 means the preferences are completely updated. THIS IS DISABLED FOR NOW.

        Notes
        -----
        This method updates the link preferences used by the vehicle to select its route based on its current understanding of the system.

        - If the vehicle's route choice principle is "homogeneous_DUO", it will update its preferences based on a global, homogenous dynamic user optimization (DUO) model.
        - If the route choice principle is "heterogeneous_DUO", it will update its preferences based on a heterogeneous DUO model, considering both its past preferences and the system's current state. This is imcomplete feature. Not recommended.

        The updated preferences guide the vehicle's decisions in subsequent route choices.
        """
        if s.route_choice_principle == "homogeneous_DUO":
            if s.dest != None:
                s.route_pref = s.W.ROUTECHOICE.route_pref[s.dest.id]
            else:
                s.route_pref = {l.id:0 for l in s.W.LINKS}
        elif s.route_choice_principle == "heterogeneous_DUO":
            route_pref_new = {l.id:0 for l in s.W.LINKS}
            k = s.dest.id
            for l in s.W.LINKS:
                i = l.start_node.id
                j = l.end_node.id
                if j == s.W.ROUTECHOICE.next[i,k]:
                    route_pref_new[l.id] = 1

            if sum(list(s.route_pref.values())) == 0:
                #最初にpreferenceが空なら確定的に初期化
                weight = 1
            for l in s.route_pref.keys():
                s.route_pref[l] = (1-weight)*s.route_pref[l] + weight*route_pref_new[l]

    def record_order_control_node_first_arrival(s, node):
        """
        Record the first arrival time at an order-control node.

        Notes
        -----
        Helper that records when this vehicle first enters a node's ``incoming_vehicles`` list.
        The arrival time is the simulation time in seconds at that timestep, ``W.T * W.DELTAT``.

        Only nodes with ``order_control_eligible=True`` and ``order_control_type != "none"`` are
        recorded. If an arrival time for ``node.name`` is already stored, it is not overwritten.
        The tiebreaker is the keyed uniform for this vehicle, this node, and the node visit
        number. It is not drawn from ``W.rng``. This helper has no production caller.
        ``record_order_control_node_arrival`` is the arrival recorder used by the simulation.
        """
        if not node.order_control_eligible:
            return
        if node.order_control_type == "none":
            return
        if node.name in s.order_control_node_arrival_times:
            return
        node_visit_number = _node_visit_number_from_link_entries(s, node)
        if node_visit_number < 1:
            raise ValueError(
                f"Vehicle {s.name} at node {node.name}: node visit number is "
                f"{node_visit_number}. Arrival tiebreaker is not recorded when "
                "the sum of entries on links that end at this node is below 1. "
                "The total is not corrected upward to 1."
            )
        arrival_key_parts = _arrival_tiebreaker_key_parts(
            s.name,
            node.name,
            node_visit_number,
        )
        arrival_tiebreaker = _keyed_uniform_value(
            s.W._common_seed_rng_internal_entropy,
            _ARRIVAL_TIEBREAKER_DOMAIN,
            arrival_key_parts,
        )
        s.order_control_node_arrival_times[node.name] = s.W.T * s.W.DELTAT
        s.order_control_node_arrival_tiebreakers[node.name] = arrival_tiebreaker

    def get_order_control_fcfs_rank_key(s, node):
        """
        Return the FCFS ordering key for this vehicle at an order-control node.

        Notes
        -----
        Returns ``(arrival_time, arrival_tiebreaker, veh.id)`` from
        ``order_control_current_visit``. Legacy first-visit dictionaries keyed by node
        name (``order_control_node_arrival_times`` /
        ``order_control_node_arrival_tiebreakers``) are not consulted.

        Raises
        ------
        ValueError
            If ``order_control_current_visit`` is ``None``, if the current visit's
            ``node`` is not the given ``node``, or if ``arrival_time`` and/or
            ``arrival_tiebreaker`` are not both recorded (including when both are
            ``None`` at FCFS rank-read time).
        """
        current_visit = s.order_control_current_visit
        if current_visit is None:
            raise ValueError(
                f"Vehicle {s.name}: order_control_current_visit is None at "
                f"order-control node {node.name}."
            )
        if current_visit["node"] is not node:
            raise ValueError(
                f"Vehicle {s.name}: order_control_current_visit node "
                f"{current_visit['node'].name!r} does not match FCFS node "
                f"{node.name!r}."
            )
        arrival_time = current_visit["arrival_time"]
        arrival_tiebreaker = current_visit["arrival_tiebreaker"]
        if arrival_time is None or arrival_tiebreaker is None:
            raise ValueError(
                f"Vehicle {s.name}: incomplete arrival state at node {node.name}: "
                f"arrival_time={arrival_time!r}, "
                f"arrival_tiebreaker={arrival_tiebreaker!r}."
            )
        return (arrival_time, arrival_tiebreaker, s.id)

    def _require_order_control_current_visit_for_batch(s, node):
        """
        Return the current visit dict for BATCH formation reads at an order-control node.

        Notes
        -----
        Internal helper for BATCH current-visit accessors. Raises ``ValueError`` when
        ``order_control_current_visit`` is ``None`` or when the current visit's
        ``node`` is not the given ``node``. Field-specific validation is performed by
        the caller.
        """
        current_visit = s.order_control_current_visit
        if current_visit is None:
            raise ValueError(
                f"Vehicle {s.name}: order_control_current_visit is None at "
                f"order-control node {node.name}."
            )
        if current_visit["node"] is not node:
            raise ValueError(
                f"Vehicle {s.name}: order_control_current_visit node "
                f"{current_visit['node'].name!r} does not match BATCH node "
                f"{node.name!r}."
            )
        return current_visit

    def get_order_control_batch_trigger_rank_key(s, node):
        """
        Return the BATCH trigger-candidate ordering key for this vehicle at a node.

        Notes
        -----
        Returns ``(arrival_time, arrival_tiebreaker, veh.id)`` from
        ``order_control_current_visit`` for arrived trigger candidates. Legacy
        first-visit dictionaries keyed by node name
        (``order_control_node_arrival_times`` /
        ``order_control_node_arrival_tiebreakers``) are not consulted.

        Raises
        ------
        ValueError
            If ``order_control_current_visit`` is ``None``, if the current visit's
            ``node`` is not the given ``node``, or if ``arrival_time`` and/or
            ``arrival_tiebreaker`` are not both recorded (including when both are
            ``None`` at BATCH trigger rank-read time).
        """
        current_visit = s._require_order_control_current_visit_for_batch(node)
        arrival_time = current_visit["arrival_time"]
        arrival_tiebreaker = current_visit["arrival_tiebreaker"]
        if arrival_time is None or arrival_tiebreaker is None:
            raise ValueError(
                f"Vehicle {s.name}: incomplete arrival state at node {node.name}: "
                f"arrival_time={arrival_time!r}, "
                f"arrival_tiebreaker={arrival_tiebreaker!r}."
            )
        return (arrival_time, arrival_tiebreaker, s.id)

    def get_order_control_batch_earliest_arrival_timestep(s, node):
        """
        Return the earliest arrival timestep for BATCH formation from the current visit.

        Notes
        -----
        Reads ``order_control_current_visit["earliest_arrival_timestep"]``. The legacy
        dictionary ``order_control_earliest_arrival_timesteps`` is not consulted.
        For pre-arrival inlink candidates, ``arrival_time`` and ``arrival_tiebreaker``
        may remain ``None``; only ``earliest_arrival_timestep`` must be recorded.

        Raises
        ------
        ValueError
            If ``order_control_current_visit`` is ``None``, if the current visit's
            ``node`` is not the given ``node``, or if ``earliest_arrival_timestep`` is
            ``None``.
        """
        current_visit = s._require_order_control_current_visit_for_batch(node)
        earliest_arrival_timestep = current_visit["earliest_arrival_timestep"]
        if earliest_arrival_timestep is None:
            raise ValueError(
                f"Vehicle {s.name}: earliest_arrival_timestep is None at node "
                f"{node.name}."
            )
        return earliest_arrival_timestep

    def _validate_order_control_batch_assignment_field_value(s, batch_assignment, node):
        if batch_assignment is None:
            return None
        if (
            isinstance(batch_assignment, bool)
            or not isinstance(batch_assignment, int)
            or batch_assignment < 0
        ):
            raise ValueError(
                f"Vehicle {s.name}: invalid batch_assignment={batch_assignment!r} at node "
                f"{node.name}; expected None or a non-negative int."
            )
        return batch_assignment

    def get_order_control_batch_assignment(s, node):
        """
        Return the current visit BATCH assignment for an order-control node.

        Notes
        -----
        Reads ``order_control_current_visit["batch_assignment"]`` for the current
        visit at ``node``. Returns ``None`` when the current visit is unassigned.
        Legacy ``order_control_batch_assignments`` is not consulted.

        Raises
        ------
        ValueError
            If ``order_control_current_visit`` is ``None``, if the current visit's
            ``node`` is not the given ``node``, or if ``batch_assignment`` is an
            invalid type.
        """
        current_visit = s._require_order_control_current_visit_for_batch(node)
        return s._validate_order_control_batch_assignment_field_value(
            current_visit["batch_assignment"], node
        )

    def has_order_control_batch_assignment(s, node):
        """
        Return whether the current visit has a BATCH assignment at an order-control node.

        Notes
        -----
        Equivalent to ``get_order_control_batch_assignment(node) is not None``.
        """
        return s.get_order_control_batch_assignment(node) is not None

    def assign_order_control_batch_to_current_visit(s, node, batch_id):
        """
        Assign a batch ID to the current visit at an order-control node.

        Notes
        -----
        Sets ``order_control_current_visit["batch_assignment"]``. Does not write
        legacy ``order_control_batch_assignments``; compatibility first-visit recording
        is performed by ``Node.register_order_control_batch_service_units()``.

        Raises
        ------
        ValueError
            If ``batch_id`` is invalid, if ``order_control_current_visit`` is
            ``None``, if the current visit's ``node`` is not the given ``node``,
            if the current visit already has a ``batch_assignment``, or if the
            existing ``batch_assignment`` value has an invalid type.
        """
        if (
            isinstance(batch_id, bool)
            or not isinstance(batch_id, int)
            or batch_id < 0
        ):
            raise ValueError(
                f"Vehicle {s.name}: invalid batch_id={batch_id!r} at node {node.name}; "
                "expected a non-negative int."
            )
        current_visit = s._require_order_control_current_visit_for_batch(node)
        existing_assignment = s._validate_order_control_batch_assignment_field_value(
            current_visit["batch_assignment"], node
        )
        if existing_assignment is not None:
            raise ValueError(
                f"Vehicle {s.name} at node {node.name}: current visit already has "
                f"batch_assignment={existing_assignment!r}; cannot assign "
                f"batch_id={batch_id}."
            )
        current_visit["batch_assignment"] = batch_id

    def record_order_control_node_arrival(s, node):
        """
        Record arrival time and tiebreaker for the current visit at an order-control node.

        Notes
        -----
        Called when this vehicle is registered in ``node.incoming_vehicles`` at link end.
        ``arrival_time`` is ``W.T * W.DELTAT`` (seconds). For the current visit, both
        ``arrival_time`` and ``arrival_tiebreaker`` are set once per visit and are not
        overwritten on re-registration within the same visit.

        The tiebreaker is one keyed uniform. The key is the vehicle's formal
        name, the node's formal name, and the node visit number. That number
        is the sum of this vehicle's entries on links that end at the node.
        The first visit and a later visit use the same domain and the same
        key shape. A later visit has a larger visit number. ``W.rng`` and
        ``W.order_control_rng`` are not used.

        On the first arrival at ``node``, the value is stored in the current
        visit and in the legacy first-visit dictionaries. On a later arrival,
        it is stored only in the current visit. The legacy dictionaries are
        not overwritten. A visit that already has both arrival fields returns
        without a new value.

        Only nodes with ``order_control_eligible=True`` and ``order_control_type != "none"``
        are processed. Non-target nodes return immediately without side effects.
        A visit-number total below 1 raises ``ValueError`` and stores nothing.
        """
        if not node.order_control_eligible:
            return
        if node.order_control_type == "none":
            return

        current_visit = s.order_control_current_visit
        if current_visit is None:
            raise ValueError(
                f"Vehicle {s.name}: order_control_current_visit is None at "
                f"order-control node {node.name}."
            )
        if current_visit["node"] is not node:
            raise ValueError(
                f"Vehicle {s.name}: order_control_current_visit node "
                f"{current_visit['node'].name!r} does not match arrival node {node.name!r}."
            )

        current_arrival_time = current_visit["arrival_time"]
        current_arrival_tiebreaker = current_visit["arrival_tiebreaker"]
        if (current_arrival_time is None) != (current_arrival_tiebreaker is None):
            raise ValueError(
                f"Vehicle {s.name}: inconsistent arrival state at node {node.name}: "
                f"arrival_time={current_arrival_time!r}, "
                f"arrival_tiebreaker={current_arrival_tiebreaker!r}."
            )

        if current_arrival_time is not None:
            return

        # The vehicle is already on a link that ends here, so that entry
        # is already in the link-entry counts. Sum every such link. Do not
        # treat a missing total as visit 1.
        node_visit_number = _node_visit_number_from_link_entries(s, node)
        if node_visit_number < 1:
            raise ValueError(
                f"Vehicle {s.name} at node {node.name}: node visit number is "
                f"{node_visit_number}. Arrival tiebreaker is not recorded when "
                "the sum of entries on links that end at this node is below 1. "
                "The total is not corrected upward to 1."
            )
        arrival_key_parts = _arrival_tiebreaker_key_parts(
            s.name,
            node.name,
            node_visit_number,
        )
        arrival_tiebreaker = _keyed_uniform_value(
            s.W._common_seed_rng_internal_entropy,
            _ARRIVAL_TIEBREAKER_DOMAIN,
            arrival_key_parts,
        )
        arrival_time = s.W.T * s.W.DELTAT
        current_visit["arrival_time"] = arrival_time
        current_visit["arrival_tiebreaker"] = arrival_tiebreaker
        if node.name not in s.order_control_node_arrival_times:
            s.order_control_node_arrival_times[node.name] = arrival_time
            s.order_control_node_arrival_tiebreakers[node.name] = arrival_tiebreaker

        baseline_collector = s.W._order_control_baseline_collector
        if baseline_collector is not None:
            route_next_link = s.route_next_link
            route_next_link_name = (
                route_next_link.name if route_next_link is not None else None
            )
            baseline_collector.record_baseline_arrival(
                vehicle_name=s.name,
                visit_id=current_visit["visit_id"],
                node_name=node.name,
                baseline_arrival_timestep=int(round(arrival_time / s.W.DELTAT)),
                arrival_tiebreaker=current_visit["arrival_tiebreaker"],
                route_next_link_name=route_next_link_name,
            )

    def _compute_order_control_earliest_arrival_timestep_for_current_link(s):
        """
        Compute the earliest arrival timestep for the current link's end node.

        Returns
        -------
        int
            Earliest arrival timestep in simulation timestep units.
        """
        link = s.link
        if link is None:
            raise ValueError(
                "Vehicle has no current link for earliest arrival timestep computation."
            )
        if link.u <= 0:
            raise ValueError(
                f"link {link.name} has non-positive free_flow_speed (link.u={link.u})."
            )

        link_entry_timestep = int(round(s.link_arrival_time / s.W.DELTAT))
        free_flow_travel_timesteps = math.ceil((link.length / link.u) / s.W.DELTAT)
        tau_timesteps = s.W.order_control_batch_tau_timesteps
        return link_entry_timestep + free_flow_travel_timesteps + tau_timesteps

    def record_order_control_earliest_arrival_timestep_for_current_link(s):
        """
        Record the earliest arrival timestep for the current link's end node.

        Notes
        -----
        Called immediately after a vehicle enters a link and ``link_arrival_time`` is set.
        The value is stored in ``order_control_earliest_arrival_timesteps`` keyed by
        ``vehicle.link.end_node.name``. Timesteps are used throughout; convert to seconds
        with ``timestep * W.DELTAT`` only when needed for display.

        This method records only the legacy earliest-arrival dictionary on a vehicle's
        first visit to an order-control target node. It does not overwrite an existing
        entry on revisit. It does not update ``order_control_visit_id`` or
        ``order_control_current_visit``.
        """
        if s.link is None:
            return

        node = s.link.end_node
        if not node.order_control_eligible or node.order_control_type == "none":
            return
        if node.name in s.order_control_earliest_arrival_timesteps:
            return

        earliest_arrival_timestep = (
            s._compute_order_control_earliest_arrival_timestep_for_current_link()
        )
        s.order_control_earliest_arrival_timesteps[node.name] = earliest_arrival_timestep

    def record_successful_physical_link_entry(s):
        """
        Record one successful physical entry onto the vehicle's current link.

        Call this once after the caller has set ``vehicle.link`` to the link
        that was actually entered, and before
        ``begin_order_control_visit_on_link_entry``. The two steps are
        separate. Order-control visit state counts eligible node visits.
        This method counts physical link entries for a later route-choice
        key. A second call for the same entry counts a second entry.

        The current link name is the dict key. The same link name increases
        again when the vehicle physically re-enters it. A failed entry must
        not call this method. Leaving the link, including ``end_trip``, does
        not remove past counts.

        This method does not choose a route, does not increment the origin
        attempt or the in-trip attempt, and does not start an order-control
        visit. It resets the in-trip attempt to 0 because a new link visit
        has started. Waiting on the same link must not call this method, so
        that wait does not clear the attempt.
        """
        if s.link is None:
            raise ValueError(
                f"Vehicle {s.name}: record_successful_physical_link_entry "
                "requires vehicle.link to be the entered link. link is None, "
                "so this call is not a successful physical link entry."
            )
        entered_link_name = s.link.name
        previous_entry_count = s.link_entry_count_by_link_name.get(
            entered_link_name,
            0,
        )
        s.link_entry_count_by_link_name[entered_link_name] = (
            previous_entry_count + 1
        )
        s.current_link_route_choice_attempt_count = 0

    def begin_order_control_visit_on_link_entry(s):
        """
        Begin or refresh order-control visit state after entering a link.

        Notes
        -----
        Called once immediately after a vehicle enters a link and ``link_arrival_time``
        is set. On a vehicle's first visit to an order-control target node, records the
        earliest arrival timestep in the legacy first-visit dictionary. On revisit, the
        legacy dictionary is not modified. If the link's ``end_node`` is order-control
        eligible, increments ``order_control_visit_id`` and creates
        ``order_control_current_visit``. Otherwise clears ``order_control_current_visit``
        without incrementing the visit id.
        """
        if s.link is None:
            return

        earliest_arrival_timestep = (
            s._compute_order_control_earliest_arrival_timestep_for_current_link()
        )
        node = s.link.end_node

        if node.order_control_eligible and node.order_control_type != "none":
            if node.name not in s.order_control_earliest_arrival_timesteps:
                s.order_control_earliest_arrival_timesteps[node.name] = (
                    earliest_arrival_timestep
                )
            s.order_control_visit_id += 1
            s.order_control_current_visit = {
                "visit_id": s.order_control_visit_id,
                "node": node,
                "inlink": s.link,
                "earliest_arrival_timestep": earliest_arrival_timestep,
                "arrival_time": None,
                "arrival_tiebreaker": None,
                "batch_assignment": None,
            }
        else:
            s.order_control_current_visit = None

    def route_next_link_choice(s):
        """
        Select a next link from the current link.

        A node with no outgoing link keeps the existing dead-end result
        ``route_next_link = None``. That is not a successful choice and does
        not use an attempt. If prefer or avoid removes every outgoing link,
        the call stops with ``ValueError`` instead of treating the empty
        list as a choice.

        A specified route and hard deterministic mode keep their existing
        rules and do not draw a keyed value. One remaining candidate is
        that link. Two or more candidates in ordinary mode use the current
        link name, the cumulative entry count of that link, and the current
        in-trip attempt. The attempt increases only after the next link is
        stored. Waiting on the same link does not reset it.
        """
        if s.specified_route == None:
            if s.dest != s.link.end_node:
                outlinks = list(s.link.end_node.outlinks.values())

                if len(outlinks) == 0:
                    s.route_next_link = None
                else:
                    current_node = s.link.end_node
                    current_inlink = s.link
                    legal_outlinks = []
                    for candidate_outlink in outlinks:
                        if not current_node.is_immediate_u_turn(
                            current_inlink,
                            candidate_outlink,
                        ):
                            legal_outlinks.append(candidate_outlink)

                    if len(legal_outlinks) == 0:
                        raise ValueError(
                            f"Vehicle {s.name} on link {s.link.name} at node "
                            f"{current_node.name}: immediate U-turn prohibition "
                            "left no legal candidate outlink. This is not a "
                            "successful in-trip route choice, so "
                            "current_link_route_choice_attempt_count is not "
                            "increased."
                        )

                    outlinks = legal_outlinks
                    #if links_prefer is given and available at the node, select only from the links in the list. if links_avoid is given, select links not in the list.
                    if set(outlinks) & set(s.links_prefer):
                        outlinks = sorted(set(outlinks) & set(s.links_prefer), key=lambda l:l.name)
                    if set(outlinks) & set(s.links_avoid):
                        outlinks = sorted(set(outlinks) - set(s.links_avoid), key=lambda l:l.name)

                    if len(outlinks) == 0:
                        raise ValueError(
                            f"Vehicle {s.name} on link {s.link.name}: no "
                            "candidate outlink remains after links_prefer "
                            "and links_avoid. This is not a successful in-trip "
                            "route choice, so "
                            "current_link_route_choice_attempt_count is not "
                            "increased."
                        )
                    if s.W.hard_deterministic_mode:
                        preference = np.array(
                            [s.route_pref[l.id] for l in outlinks],
                            dtype=float,
                        )
                        s.route_next_link = max(
                            zip(preference, outlinks),
                            key=lambda item: item[0],
                        )[1]
                    elif len(outlinks) == 1:
                        s.route_next_link = outlinks[0]
                    else:
                        current_link_name = s.link.name
                        if current_link_name not in s.link_entry_count_by_link_name:
                            raise ValueError(
                                f"Vehicle {s.name} is choosing the next link "
                                f"from {current_link_name}, but that link has no "
                                "entry count. A missing count is not treated as "
                                "the first visit."
                            )
                        link_entry_count = s.link_entry_count_by_link_name[
                            current_link_name
                        ]
                        if type(link_entry_count) is not int or link_entry_count < 1:
                            raise ValueError(
                                f"Vehicle {s.name} on link {current_link_name} "
                                "has link entry count "
                                f"{link_entry_count!r}. In-trip route choice "
                                "requires the cumulative count recorded at "
                                "physical entry, which starts at 1. The count is "
                                "not corrected upward."
                            )
                        preference = np.array(
                            [s.route_pref[l.id] for l in outlinks],
                            dtype=float,
                        )
                        in_trip_attempt = s.current_link_route_choice_attempt_count
                        in_trip_uniform = _keyed_uniform_value(
                            s.W._common_seed_rng_internal_entropy,
                            _IN_TRIP_ROUTE_CHOICE_DOMAIN,
                            (
                                s.name,
                                current_link_name,
                                link_entry_count,
                                in_trip_attempt,
                            ),
                        )
                        chosen_outlink = _select_route_choice_candidate(
                            outlinks,
                            preference,
                            in_trip_uniform,
                        )
                        s.route_next_link = chosen_outlink
                        s.current_link_route_choice_attempt_count = (
                            in_trip_attempt + 1
                        )
        else:
            outlinks = list(s.link.end_node.outlinks.values())
            if len(outlinks):
                number_of_traveled_links = len(s.log_t_link)-1
                specified_next_link = s.specified_route[number_of_traveled_links]
                if specified_next_link in outlinks:
                    current_node = s.link.end_node
                    if current_node.is_immediate_u_turn(s.link, specified_next_link):
                        raise ValueError(
                            f"Vehicle {s.name}: specified_route requires next "
                            f"link {specified_next_link.name}, which is a "
                            f"prohibited immediate U-turn at node "
                            f"{current_node.name} from link {s.link.name}. "
                            "Another outlink is not chosen automatically."
                        )
                    s.route_next_link = specified_next_link
                else:
                    raise ValueError(f"Vehicle {s.name}: specified route {s.specified_route} is inconsistent at the current link {s.link}. Debug info: {number_of_traveled_links=}, {outlinks=}")
            else:
                s.route_next_link = None


    def add_dest(s, dest, order=-1):
        """
        Add a destination to the vehicle's destination list.

        Parameters
        ----------
        dest : str | Node
            The destination node to be added.
        order : int, optional
            The order of the destination in the list. Default is -1, which appends the destination to the end of the list.
        """
        if s.mode == "taxi":
            if s.dest == None:
                s.dest = dest
                s.route_pref_update(weight=1)
            else:
                if order == -1:
                    s.dest_list.append(s.W.get_node(dest))
                else:
                    s.dest_list.insert(order, s.W.get_node(dest))
        else:
            raise ValueError(f"Vehicle {s.name} is not in taxi mode. Cannot add destination.")
    
    def set_links_prefer(s, links):
        """
        Set the links the vehicle prefers.

        Parameters
        ----------
        links : list of str
            The list of link names the vehicle prefers.
        """
        s.links_prefer = [s.W.get_link(l) for l in links]
    
    def set_links_avoid(s, links):
        """
        Set the links the vehicle avoids.

        Parameters
        ----------
        links : list of str
            The list of link names the vehicle avoids.
        """
        s.links_avoid = [s.W.get_link(l) for l in links]

    def add_dests(s, dests):
        """
        Add multiple destinations to the vehicle's destination list.

        Parameters
        ----------
        dests : list of str | Node
            The list of destinations to be added.
        """
        for dest in dests:
            s.add_dest(dest)
    
    def traveled_route(s, include_arrival_time=True, include_departure_time=False):
        """
        Returns the route this vehicle traveled.

        Parameters
        ----------
        include_arrival_time : bool
            If true, return the arrival time to the destination as well.  `-1` means it did not reach the destination.
        include_departure_time : bool
            If true, return the departure time from the origin as well. It will be different from the entering time to the first link if there is congestion (i.e., the vehicle needs to enter the network). 

        Returns
        -------
        Route
            The route this vehicle traveled.
        list
            The time at which the vehicle entered each link. If `include_arrival_time` is true, the last element is the time the vehicle reached the destination. If `include_departure_time` is true, the first element is the time the vehicle departed from the origin. This complexity is actually due to a design failure in the past. These options are added to keep the backward compatibility.
        """
        # link_old = -1
        # t = -1
        # route = []
        # ts = []
        # for i, link in enumerate(s.log_link):
        #     if link_old != link:
        #         route.append(link)
        #         ts.append(s.log_t[i])
        #         link_old = link

        # return Route(s.W, route[:-1]), ts

        route = []
        ts = []

        for log in s.log_t_link:
            t = log[0]
            l = log[1]
            if l == "home" and include_departure_time:
                ts.append(t)
            if type(l) == Link:
                ts.append(t)
                route.append(l)
        
        log = s.log_t_link[-1]
        t = log[0]
        l = log[1]
        if include_arrival_time:
            if l == "end":
                ts.append(t)
            else:
                ts.append(-1)
        
        return Route(s.W, route), ts

    def get_xy_coords(s, t=-1):
        """
        Get the x-y coordinates of the vehicle. If t is given, the position at time t is returned based on the logs.

        Parameters
        ----------
        t : int | float, optional
            Time in seconds. If it is -1, the latest position is returned.
        """
        if t != -1:
            link = s.log_link[int(t/s.W.DELTAT/s.W.vehicle_logging_timestep_interval)]
            xx = s.log_x[int(t/s.W.DELTAT/s.W.vehicle_logging_timestep_interval)]
        else:
            link = s.link
            xx = s.x
        if link == -1:
            return (-1, -1)
        link = s.W.get_link(link)
        x0 = link.start_node.x
        y0 = link.start_node.y
        x1 = link.end_node.x
        y1 = link.end_node.y
        x = x0 + (x1-x0)*xx/link.length
        y = y0 + (y1-y0)*xx/link.length
        return (x, y)

    def record_log(s, enforce_log=0):
        """
        Record travel logs.

        Parameters
        ----------
        enforce_log : bool, optional
            Record log regardless of the logging interval, default is 0.
        """
        if s.W.vehicle_logging_timestep_interval != -1:
            if s.W.vehicle_logging_timestep_interval == 1 or s.W.T%s.W.vehicle_logging_timestep_interval == 0 or enforce_log:
                if s.state != "run":
                    # if s.state == "end" and s.log_t_link[-1][1] != "end":
                    #     s.log_t_link.append([t, "end"])

                    s.log_t.append(s.W.T*s.W.DELTAT)
                    s.log_state.append(s.state)
                    s.log_link.append(-1)
                    s.log_x.append(-1)
                    s.log_s.append(-1)
                    s.log_v.append(-1)
                    s.log_lane.append(-1)

                    if s.state == "wait":
                        s.W.analyzer.average_speed_count += 1
                        s.W.analyzer.average_speed += 0
                else:
                    # if len(s.log_link) == 0 or s.log_link[-1] != s.link:
                    #     s.log_t_link.append([t, s.link])

                    s.log_t.append(s.W.T*s.W.DELTAT)
                    s.log_state.append(s.state)
                    s.log_link.append(s.link)
                    s.log_x.append(s.x)
                    s.log_v.append(s.v)
                    s.log_lane.append(s.lane)
                    if s.leader != None and s.link == s.leader.link:
                        s.log_s.append(s.leader.x-s.x)
                    else:
                        s.log_s.append(-1)

                    s.W.analyzer.average_speed_count += 1
                    s.W.analyzer.average_speed += (s.v - s.W.analyzer.average_speed)/s.W.analyzer.average_speed_count
        
        if s.link != s.link_old:
            if s.state == "run":
                s.log_t_link.append([s.W.T*s.W.DELTAT, s.link])
            elif s.state == "end":
                s.log_t_link.append([s.W.T*s.W.DELTAT, "end"])
            s.link_old = s.link


class RouteChoice:
    """
    Class for computing shortest path for all vehicles.
    """

    def __init__(s, W):
        """
        Create route choice computation object.

        Parameters
        ----------
        W : object
            The world to which this belongs.
        """
        s.W = W
        #リンク旅行時間行列: adjacency matrix whose cost is link travel cost
        s.adj_mat_time = np.zeros([len(s.W.NODES), len(s.W.NODES)])
        #ij間最短距離: the shortest path cost (based on the current instantaneous travel time) from node i to j
        s.dist = np.zeros([len(s.W.NODES), len(s.W.NODES)])
        #iからjに行くために次に進むべきノード: the node to proceed from i when the destination is j
        s.next = np.zeros([len(s.W.NODES), len(s.W.NODES)])
        #iからjに行くために来たノード. This is not used anymore
        s.pred = np.zeros([len(s.W.NODES), len(s.W.NODES)])

        s.dist_record = {}

        #homogeneous DUO用．kに行くための最短経路的上にあれば1: array[dest,link]==1 if link is on the shortest path to dest
        #s.route_pref = {k.id: {l:0 for l in s.W.LINKS} for k in s.W.NODES} #old definition, {node_id: {link: preference}. preference of link is 1 if it is on the shortest path to node_id
        s.route_pref = np.zeros([len(W.NODES), len(W.LINKS)])

    def route_search_all(s, infty=np.inf, noise=0):
        """
        Compute the current shortest path based on instantaneous travel time.

        Parameters
        ----------
        infty : float
            value representing infinity.
        noise : float
            very small noise to slightly randomize route choice. useful to eliminate strange results at an initial stage of simulation where many routes has identical travel time.
        """
        s.adj_mat_time = np.zeros([len(s.W.NODES), len(s.W.NODES)])
        adj_mat_link_count = np.zeros([len(s.W.NODES), len(s.W.NODES)])

        for link in s.W.LINKS:
            i = link.start_node.id
            j = link.end_node.id
            if s.W.ADJ_MAT[i,j]:
                if s.W.hard_deterministic_mode == False:
                    new_link_tt = link.traveltime_instant[-1]*s.W.rng.uniform(1, 1+noise) + link.route_choice_penalty
                else:
                    new_link_tt = link.traveltime_instant[-1] + link.route_choice_penalty
                n = adj_mat_link_count[i,j]
                s.adj_mat_time[i,j] = s.adj_mat_time[i,j]*n/(n+1) + new_link_tt/(n+1) # if there are multiple links between the same nodes, average the travel time
                # s.adj_mat_time[i,j] = new_link_tt #if there is only one link between the nodes, this line is fine, but for generality we use the above line
                adj_mat_link_count[i,j] += 1
                if link.capacity_in == 0: #if the inflow is prohibited, travel time is assumed to be infinite
                    s.adj_mat_time[i,j] = np.inf
            else:
                s.adj_mat_time[i,j] = np.inf
        
        #computes the shortest path from *destination* to *origin*, so that the pred_matrix becomes the next_matrix in the original problem. It is simply achieved by tranposing the matrices twice.
        dist, pred = dijkstra(csr_matrix(s.adj_mat_time).T, return_predecessors=True)
        s.dist = dist.T
        s.next = pred.T

        s.dist_record[s.W.T] = s.dist

    def homogeneous_DUO_update(s):
        """
        Update link preference of all homogeneous travelers based on DUO principle.
        Vectorized by Claude 3.5 Sonnet.
        """
        if s.W.route_choice_update_gradual:
            weight0 = s.W.DUO_UPDATE_WEIGHT * (s.W.DELTAT / s.W.DUO_UPDATE_TIME)
        else:
            weight0 = s.W.DUO_UPDATE_WEIGHT

        num_nodes = len(s.W.NODES)
        num_links = len(s.W.LINKS)

        # Create a mask for empty preferences
        empty_pref_mask = np.sum(s.route_pref, axis=1) == 0

        # Initialize weight array
        weights = np.full(num_nodes, weight0)
        weights[empty_pref_mask] = 1

        # Create arrays for start and end nodes of links
        start_nodes = np.array([l.start_node.id for l in s.W.LINKS])
        end_nodes = np.array([l.end_node.id for l in s.W.LINKS])

        # Create the next_node_mask
        next_node_mask = np.zeros((num_nodes, num_links), dtype=bool)
        for k in range(num_nodes):
            next_node_mask[k] = end_nodes == s.next[start_nodes, k]

        # Update route preferences
        # In-place scaling of all elements
        s.route_pref *= (1 - weights[:, np.newaxis])

        # In-place addition of weights where next_node_mask is True
        s.route_pref += weights[:, np.newaxis] * next_node_mask


class World:
    """
    World (i.e., simulation environment). A World object is consistently referred to as `W` in this code.
    """

    def __init__(W, name: str="", deltan: int=5, reaction_time: float=1, 
                 duo_update_time: float=600, duo_update_weight: float=0.5, duo_noise: float=0.01, route_choice_principle: str="homogeneous_DUO", route_choice_update_gradual: bool=False, instantaneous_TT_timestep_interval: int=5, 
                 eular_dt: float=120, eular_dx: float=100, 
                 random_seed: Any|None=None, 
                 print_mode: bool=1, save_mode: bool=1, show_mode: bool=0, show_progress: bool=1, show_progress_deltat: float=600, 
                 tmax: float|None=None, 
                 vehicle_logging_timestep_interval: int=1, 
                 reduce_memory_delete_vehicle_route_pref: bool=False,
                 hard_deterministic_mode: bool=False, 
                 meta_data: dict={}, user_attribute=None, user_function=None):
        """
        Create a World.

        Parameters
        ----------
        name : str, optional
            The name of the world, default is an empty string.
        deltan : int, optional
            The platoon size, default is 5 vehicles.
        reaction_time : float, optional
            The reaction time, default is 1 second. This is also related to simulation time step width.
        duo_update_time : float, optional
            The time interval for route choice update, default is 600 seconds.
        duo_update_weight : float, optional
            The update weight for route choice, default is 0.5.
        duo_noise : float, optional
            The noise in route choice, default is 0.01.
        route_choice_update_gradual : bool, optional
            Whether to update route choice ratio gradually or not. True is recommended. Default is False for backward compatibility.
        eular_dt : float, optional
            The time aggregation size for eularian traffic state computation, default is 120.
        random_seed : int or None, optional
            The random seed, default is None.
        print_mode : int, optional
            The print mode, whether print the simulation progress or not. Default is 1 (enabled).
        save_mode : int, optional
            The save mode, whether save the simulation results or not.  Default is 1 (enabled).
        show_mode : int, optional
            The show mode, whether show the matplotlib visualization results or not. Default is 0 (disabled).
        route_choice_principle : str, optional
            The route choice principle, default is "homogeneous_DUO".
        show_progress : int, optional
            Whether show network progress, default is 1 (enabled).
        show_progress_deltat : float, optional
            The time interval for showing network progress, default is 600 seconds.
        tmax : float or None, optional
            The simulation duration, default is None (automatically determined).
        vehicle_logging_timestep_interval : int, optional
            The interval for logging vehicle data, default is 1. Logging is off if set to -1.
            Setting a large interval (2 or more) or turning off the logging makes the simulation significantly faster in large-scale scenarios without losing simulation internal accuracy, but outputted vehicle trajectory and other related data will become inaccurate.
        instantaneous_TT_timestep_interval : int, optional
            The interval for computing instantaneous travel time of each link. Default is 5.
            If it is longer than the DUO update timestep interval, it is substituted by DUO update timestep interval to maintain reasonable route choice behavior.
        hard_deterministic_mode : bool, optional
            If True, the simulation will not use any random variables. At a merging node, a link with higher merge_priority will be always prioritized, and vehicles always choose the shortest path. This may be useful for analysis that need strict predictability. Be aware that the simulation results will be significantly different from ones with `hard_deterministic_mode=False`.
        reduce_memory_delete_vehicle_route_pref : bool, optional
            If True, the simulation will delete the route preference of vehicles after its ends. This is useful when the route preference is not needed after the simulation ends.
        meta_data : dict, optional
            Meta data for simulation scenario. Can store arbitrary data, such as licences and simulation explanation.
        user_attribute : any, optional
            Optional meta attributes that can be freely defined by a user.
        user_function : func, optional
            User-defined custom function that is automatically called when the timestep is incremented (more precisely, just before the timestep is incremented). It takes only one argument: the World object itself. Example: The following code prints the current simulation time at each timestep. If user_function=None (default), no functions will be executed.
            
            >>> def user_function(W):
            >>>     print(W.TIME)
            >>> W = World(user_function=user_function)
            >>> ... #define your scenario
            >>> W.exec_simulation()

        Notes
        -----
        A World object must be defined first to initiate simulation.
        """

        ## parameter setting
        
        W.rng = np.random.default_rng(seed=random_seed)
        order_control_seed_sequence = np.random.SeedSequence(random_seed)
        order_control_child_seed_sequence = order_control_seed_sequence.spawn(1)[0]
        W.order_control_rng = np.random.default_rng(
            order_control_child_seed_sequence
        )
        W.random_seed = random_seed
        # One stored entropy for later keyed route choice, arrival
        # tiebreakers, and ordinary-merge derivation. This reads the entropy
        # already drawn for order_control_seed_sequence. It does not call
        # SeedSequence(None) again, does not spawn another child, and does
        # not draw from W.rng. Keyed helpers must use this attribute, not a
        # later read of the public W.random_seed.
        W._common_seed_rng_internal_entropy = _normalize_seed_sequence_entropy(
            order_control_seed_sequence.entropy
        )
        # Sequential Generator for ordinary merge only. This is not a keyed
        # uniform. Route choice, arrival tiebreakers, and order control do
        # not draw from it. The saved entropy is combined with a fixed
        # spawn_key once, here. spawn_key (0,) is already the order-control
        # child, and a SeedSequence of the entropy alone would repeat W.rng
        # when that entropy is the original integer seed. World name, object
        # identity, timestep, and node name are not part of this seed.
        # World.copy pickles the Generator, so the copy keeps the current
        # state as a different object. No extra copy step is added.
        ordinary_merge_seed_sequence = np.random.SeedSequence(
            W._common_seed_rng_internal_entropy,
            spawn_key=(1,),
        )
        W.normal_merge_rng = np.random.default_rng(ordinary_merge_seed_sequence)

        W.TMAX = tmax   #simulation time (s)

        W.DELTAN = deltan         #platoon size (veh)
        W.REACTION_TIME = reaction_time         #reaction time = simulation time step size (s)

        W.DUO_UPDATE_TIME = duo_update_time     #time interval for route choice update (s)
        W.DUO_UPDATE_WEIGHT = duo_update_weight    #weight for route choice update
        W.DUO_NOISE = duo_noise    #very small noise for route choice to avoid singular results
        W.EULAR_DT = eular_dt     #time discretization size for Eular-type data (aggregated traffic state)

        W.DELTAT = W.REACTION_TIME*W.DELTAN
        W.DELTAT_ROUTE = int(W.DUO_UPDATE_TIME/W.DELTAT) #this unit is timestep
        if W.DELTAT_ROUTE == 0:
            W.DELTAT_ROUTE = 1

        ## data storage
        W.VEHICLES: OrderedDict[str,Vehicle] = OrderedDict()            #home, wait, run, end
        W.VEHICLES_LIVING: OrderedDict[str,Vehicle] = OrderedDict()     #home, wait, run
        W.VEHICLES_RUNNING: OrderedDict[str,Vehicle] = OrderedDict()    #run
        W.NODES: list[Node] = []
        W.LINKS: list[Link] = []

        W.NODES_NAME_DICT = {} #map from name to node object
        W.LINKS_NAME_DICT = {}

        W.vehicle_logging_timestep_interval = vehicle_logging_timestep_interval

        W.route_choice_principle = route_choice_principle

        W.route_choice_update_gradual = route_choice_update_gradual

        W.instantaneous_TT_timestep_interval = int(instantaneous_TT_timestep_interval)
        if W.DELTAT_ROUTE < W.instantaneous_TT_timestep_interval:
            W.instantaneous_TT_timestep_interval = W.DELTAT_ROUTE

        W.route_pref_for_vehs = None

        ## progress print setting
        W.show_progress = show_progress
        W.show_progress_deltat_timestep = int(show_progress_deltat/W.DELTAT)

        ## memory setting
        W.reduce_memory_delete_vehicle_route_pref = reduce_memory_delete_vehicle_route_pref

        ## system setting
        W.name = name

        W.hard_deterministic_mode = hard_deterministic_mode

        W.meta_data = meta_data
        W.network_info = ddict(list)
        W.demand_info = ddict(list)

        W.finalized = 0
        W.world_start_time = time.time()

        W.print_mode = print_mode
        if print_mode:
            W.print = print
        else:
            def noprint(*args, **kwargs):
                pass
            W.print = noprint
        W.save_mode = save_mode
        W.show_mode = show_mode

        W.user_attribute = user_attribute
        W.user_function = user_function

        W.order_control_eligibility_prepared = False
        W.order_control_clearance_timesteps = 1
        W.order_control_batch_tau_timesteps = 1
        W.order_control_batch_level_2_call_count = 0
        W.order_control_batch_level_2_resolved_count = 0
        W.order_control_batch_level_2_unresolved_count = 0
        W.order_control_batch_level_2_level_1_fallback_count = 0
        # TVT-MP upper driver state. The driver does not create these attributes.
        W.order_control_tvt_rank_states_by_node_name = {}
        W.order_control_tvt_driver_started_timestep = None
        W.order_control_tvt_baseline_horizon_steps = 6
        W.order_control_tvt_max_candidate_visit_count = None
        W.order_control_tvt_mp_actual_passage_wait_registry = (
            OrderControlTvtMpActualPassageWaitRegistry()
        )
        W.order_control_tvt_mp_actual_node_passage_history_registry = (
            OrderControlTvtMpActualNodePassageHistoryRegistry()
        )
        # Last timestep that still runs real traffic and TVT. None keeps
        # ordinary TSIZE termination and does not auto-start the driver.
        W.order_control_tvt_evaluation_end_timestep = None
        # Fork-only baseline visit collector; real_W keeps None (see design memo §25.11).
        W._order_control_baseline_collector = None
        # Fork-only downstream boundary observer for all-World baseline; real_W keeps None.
        # Baseline driver connection is a later implementation unit.
        W._order_control_baseline_downstream_boundary_observer = None

    def addNode(W, name: str, x: float, y: float, signal: list[float]=[0], signal_offset: float=0, signal_offset_old: float|None=None, flow_capacity: float|None=None, number_of_lanes: int=None, auto_rename=False, attribute=None, user_attribute=None, user_function=None, order_control_type="none", batch_size=1, transaction_case=None, order_control_eligible=False, order_control_batch_t_trigger_level=1, order_control_batch_virtual_horizon=30, prohibit_immediate_u_turn=False) -> Node:
        """
        Add a node to world.

        Parameters
        ----------
        name : str
            The name of the node.
        x : float
            The x-coordinate of the node (for visualization purposes).
        y : float
            The y-coordinate of the node (for visualization purposes).
        signal : list of float, optional
            A list representing the signal at the node. Default is [0], representing no signal.
            If a signal is present, the list contains the green times for each group.
            For example, `signal`=[60, 10, 50, 5] means that this signal has 4 phases, and green time for the 1st group is 60 s.
        signal_offset : float, optional
            The offset of the signal. Default is 0.
        signal_offset_old : float, optional
            The old parameter used to set offset of the signal prior to v1.8.1. This is the opposite of the usual definition of offset. Default is None, meaning `signal_offset` is used.
        flow_capacity : float, optional
            The maximum flow capacity of the node. Default is None, meaning infinite capacity.
        auto_rename : bool, optional
            Whether to automatically rename the node if the name is already used. Default is False.
        number_of_lanes : int, optional
            The number of lanes that can be green simultaneously at the node. Default is None.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        user_attribute : any, optional
            Additional (meta) attributes defined by users. Same functionality to `attribute`, but with more understandable name.
        user_function : func, optional
            User-defined custom function that is automatically called when the timestep is incremented (more precisely, when `update()` is called). It takes only one argument: the Node object itself. Example: The following code prints the current number of incoming vehicles to the node at each timestep. If user_function=None (default), no functions will be executed.

            >>> def user_function(node):
            >>>     print(len(node.incoming_vehicles))
            >>> W = World(...)
            >>> W.addNode("node", 0, 0, user_function=user_function)
            >>> ... #define your scenario
            >>> W.exec_simulation()
        order_control_type : str, optional
            Intersection order control mode for research use: "none", "fcfs", "batch", or "time_value". Default is "none".
        batch_size : int, optional
            Batch size for batch order control (research use). Default is 1.
        transaction_case : str or None, optional
            Transaction case for time-value order control (research use): "I", "II", "III", or None. Default is None.
        order_control_eligible : bool, optional
            Whether this node is eligible for intersection order control (research use). Default is False.
        order_control_batch_t_trigger_level : int, optional
            Estimator level used to calculate the planned trigger-passage timestep when forming a BATCH at this node. Default is 1.
        prohibit_immediate_u_turn : bool, optional
            If True, vehicles may not leave this node on an outlink that immediately returns to the node they entered from (immediate U-turn at this node). Default is False (U-turns allowed, same as legacy UXsim).

        Notes
        -----
        If order_control_type is set directly at node creation, order_control_eligible must be True
        unless order_control_type is "none". The recommended workflow is to create nodes and links first,
        call World.infer_order_control_eligible_nodes(), optionally adjust eligibility with
        World.set_order_control_eligible_flag_for_nodes(...), and then set order_control_type with
        World.set_order_control_for_nodes(...).

        Attributes
        ----------
        signal_phase : int
            The phase of current signal. Links that have the same `signal_group` have a green signal.
        signal_t : float
            The elapsed time since the current signal phase started. When it is larger than `Link.signal[Link.signal_phase]`, the phase changes to the next one.
        """
        return Node(W, name, x, y, signal=signal, signal_offset=signal_offset, signal_offset_old=signal_offset_old, flow_capacity=flow_capacity, number_of_lanes=number_of_lanes, auto_rename=auto_rename, attribute=attribute, user_attribute=user_attribute, user_function=user_function, order_control_type=order_control_type, batch_size=batch_size, transaction_case=transaction_case, order_control_eligible=order_control_eligible, order_control_batch_t_trigger_level=order_control_batch_t_trigger_level, order_control_batch_virtual_horizon=order_control_batch_virtual_horizon, prohibit_immediate_u_turn=prohibit_immediate_u_turn)

    def set_order_control_for_nodes(W, node_names, order_control_type="none", batch_size=1, transaction_case=None, order_control_batch_t_trigger_level=1, order_control_batch_virtual_horizon=30):
        """
        Apply intersection order control settings to multiple nodes for research use.

        Parameters
        ----------
        node_names : list of str
            Names of nodes to configure.
        order_control_type : str, optional
            Intersection order control mode: "none", "fcfs", "batch", or "time_value". Default is "none".
        batch_size : int, optional
            Batch size for batch order control. Default is 1.
        transaction_case : str or None, optional
            Transaction case for time-value order control: "I", "II", "III", or None. Default is None.
        order_control_batch_t_trigger_level : int, optional
            Estimator level used to calculate the planned trigger-passage timestep when forming a BATCH at this node. Default is 1.

        Notes
        -----
        If order_control_type is "fcfs", "batch", or "time_value", each specified node must have
        order_control_eligible=True; otherwise ValueError is raised. If order_control_type is "none",
        settings may be applied even to nodes with order_control_eligible=False, since "none" resets
        control to standard UXsim behavior.

        Returns
        -------
        list of Node
            Nodes whose settings were updated.
        """
        allowed_order_control_types = {"none", "fcfs", "batch", "time_value"}
        if order_control_type not in allowed_order_control_types:
            raise ValueError(
                f"order_control_type must be one of {sorted(allowed_order_control_types)}."
            )

        if not isinstance(batch_size, int) or isinstance(batch_size, bool) or batch_size < 1:
            raise ValueError("batch_size must be an integer greater than or equal to 1.")

        allowed_transaction_cases = {None, "I", "II", "III"}
        if transaction_case not in allowed_transaction_cases:
            raise ValueError('transaction_case must be None, "I", "II", or "III".')

        _validate_order_control_batch_t_trigger_level(order_control_batch_t_trigger_level)
        _validate_order_control_batch_virtual_horizon(order_control_batch_virtual_horizon)

        if order_control_type != "none":
            _validate_order_control_deltan(W.DELTAN)

        nodes_to_configure = []
        for node_name in node_names:
            node = W.get_node(node_name)
            if order_control_type != "none" and not node.order_control_eligible:
                raise ValueError(
                    f"Node '{node.name}' is not eligible for intersection order control "
                    f"(order_control_eligible=False)."
                )
            nodes_to_configure.append(node)

        for node in nodes_to_configure:
            node.order_control_type = order_control_type
            node.batch_size = batch_size
            node.transaction_case = transaction_case
            node.order_control_batch_t_trigger_level = order_control_batch_t_trigger_level
            node.order_control_batch_virtual_horizon = order_control_batch_virtual_horizon

        return nodes_to_configure

    def set_order_control_clearance_timesteps(W, clearance_timesteps):
        """
        Set the world-wide direction-change clearance interval for order-control nodes.

        Parameters
        ----------
        clearance_timesteps : int
            Number of timesteps required before a vehicle from a different inlink may enter
            after the most recent entry at an order-control node. Must be a non-negative
            integer. Shared across FCFS, Batch Processing, and Time-value Transaction.

        Notes
        -----
        Updates W.order_control_clearance_timesteps and assigns the same value to every
        existing node. New nodes created via addNode(...) inherit the current world value
        at creation time. This setter only updates clearance configuration values.
        """
        if not isinstance(clearance_timesteps, int) or isinstance(clearance_timesteps, bool):
            raise ValueError("order_control_clearance_timesteps must be a non-negative integer.")
        if clearance_timesteps < 0:
            raise ValueError("order_control_clearance_timesteps must be a non-negative integer.")

        W.order_control_clearance_timesteps = clearance_timesteps
        for node in W.NODES:
            node.order_control_clearance_timesteps = clearance_timesteps

    def set_order_control_batch_tau_timesteps(W, tau_timesteps):
        """
        Set the world-wide tau interval used when recording earliest arrival timesteps for BATCH.

        Parameters
        ----------
        tau_timesteps : int
            Additional timesteps added to the free-flow link travel time when computing
            ``earliest_arrival_timestep`` at link entry. Must be a non-negative integer.

        Notes
        -----
        Updates W.order_control_batch_tau_timesteps only. This setter does not change
        traffic behavior; it affects BATCH preparation data recorded at link entry.
        """
        if not isinstance(tau_timesteps, int) or isinstance(tau_timesteps, bool):
            raise ValueError("order_control_batch_tau_timesteps must be a non-negative integer.")
        if tau_timesteps < 0:
            raise ValueError("order_control_batch_tau_timesteps must be a non-negative integer.")

        W.order_control_batch_tau_timesteps = tau_timesteps

    def infer_order_control_eligible_nodes(W):
        """
        Infer and set order_control_eligible for all nodes based on network topology.

        A node is eligible when it has at least two incoming links and at least one
        outgoing link, where order-control methods such as FCFS, Batch Processing, and
        Time-value Transaction are meaningful for comparison.
        Intended to be called after the network is built.

        Returns
        -------
        list of Node
            Nodes set to order_control_eligible=True.
        """
        eligible_nodes = []
        for node in W.NODES:
            if len(node.inlinks) >= 2 and len(node.outlinks) >= 1:
                node.order_control_eligible = True
                eligible_nodes.append(node)
            else:
                node.order_control_eligible = False
        W.order_control_eligibility_prepared = True
        return eligible_nodes

    def set_order_control_eligible_flag_for_nodes(W, node_names, is_eligible):
        """
        Manually set order_control_eligible for specified nodes (research use).

        Parameters
        ----------
        node_names : list of str
            Names of nodes to configure.
        is_eligible : bool
            Value to assign to order_control_eligible.

        Returns
        -------
        list of Node
            Nodes whose eligibility flag was updated.
        """
        if not isinstance(is_eligible, bool):
            raise ValueError("is_eligible must be a bool.")

        configured_nodes = []
        for node_name in node_names:
            node = W.get_node(node_name)
            node.order_control_eligible = is_eligible
            configured_nodes.append(node)
        return configured_nodes

    def set_order_control_for_randomly_selected_eligible_nodes(
        W,
        fraction,
        order_control_type="none",
        batch_size=1,
        transaction_case=None,
        random_seed=None,
        order_control_batch_t_trigger_level=1,
        order_control_batch_virtual_horizon=30,
    ):
        """
        Randomly select a fraction of order_control_eligible nodes and apply order control settings.

        Intended to be called after infer_order_control_eligible_nodes(). If auxiliary nodes
        should be excluded from random selection, call set_order_control_eligible_flag_for_nodes(...)
        beforehand to set node.order_control_eligible=False. This function does not auto-detect
        auxiliary nodes and does not support temporary exclusion arguments such as
        exclude_node_names.

        Only nodes with order_control_eligible=True at call time are used as the candidate pool.
        The number of selected nodes is n_select = int(floor(n_candidates * fraction + 0.5)),
        and n_select nodes are chosen without replacement from the candidate pool.

        Parameters
        ----------
        fraction : float
            Fraction of eligible nodes to select, between 0 and 1 inclusive.
        order_control_type : str, optional
            Intersection order control mode: "none", "fcfs", "batch", or "time_value". Default is "none".
        batch_size : int, optional
            Batch size for batch order control. Default is 1.
        transaction_case : str or None, optional
            Transaction case for time-value order control: "I", "II", "III", or None. Default is None.
        random_seed : int or None, optional
            Random seed for node selection. Default is None.
        order_control_batch_t_trigger_level : int, optional
            Estimator level used to calculate the planned trigger-passage timestep when forming a BATCH at this node. Default is 1.

        Returns
        -------
        list of Node
            Nodes whose settings were updated.
        """
        if not W.order_control_eligibility_prepared:
            raise ValueError(
                "infer_order_control_eligible_nodes() must be called before random eligible-node selection."
            )

        candidate_nodes = [node for node in W.NODES if node.order_control_eligible is True]
        n_candidates = len(candidate_nodes)
        if n_candidates == 0:
            raise ValueError(
                "No order_control_eligible=True nodes are available. "
                "Check the network, run infer_order_control_eligible_nodes(), or manually set eligibility if appropriate."
            )

        if isinstance(fraction, bool) or not isinstance(fraction, (int, float)):
            raise ValueError("fraction must be a number between 0 and 1.")
        if fraction < 0 or fraction > 1:
            raise ValueError("fraction must be between 0 and 1.")

        n_select = int(math.floor(n_candidates * fraction + 0.5))
        if n_select == 0:
            return []

        rng = np.random.default_rng(random_seed)
        selected_indices = rng.choice(n_candidates, size=n_select, replace=False)
        selected_node_names = [candidate_nodes[i].name for i in selected_indices]

        return W.set_order_control_for_nodes(
            selected_node_names,
            order_control_type=order_control_type,
            batch_size=batch_size,
            transaction_case=transaction_case,
            order_control_batch_t_trigger_level=order_control_batch_t_trigger_level,
            order_control_batch_virtual_horizon=order_control_batch_virtual_horizon,
        )

    def addLink(W, name: str, start_node: Node|str, end_node: Node|str, length: float, free_flow_speed: float=20, jam_density: float=0.2, jam_density_per_lane: float|None=None, number_of_lanes: int=1, merge_priority: float=1, signal_group: list[int]=[0], capacity_out: float|None=None, capacity_in: float|None=None, eular_dx=None, attribute=None, user_attribute=None, user_function=None, auto_rename=False) -> Link:
        """
        Create a link.

        Parameters
        ----------
        W : object
            The world to which the link belongs.
        name : str | None
            The name of the link. If None, the name is automatically generated as "{start_node.name}-{end_node.name}".
        start_node : str | Node
            The name of the start node of the link.
        end_node : str | Node
            The name of the end node of the link.
        length : float
            The length of the link.
        free_flow_speed : float, optional
            The free flow speed on the link, default is 20.
        jam_density : float, optional  
            The jam density on the link, default is 0.2. If jam_density_per_lane is specified, this value is ignored.
        jam_density_per_lane : float, optional
            The jam density per lane on the link. If specified, it overrides the jam_density value.
        number_of_lanes : int, optional
            The number of lanes on the link, default is 1.
        merge_priority : float, optional
            The priority of the link when merging at the downstream node, default is 1.
        signal_group : int or list, optional
            The signal group(s) to which the link belongs, default is 0. If `signal_group` is int, say 0, it becomes green if `end_node.signal_phase` is 0. If `signal_group` is list, say [0,1], it becomes green if the `end_node.signal_phase` is 0 or 1.
        capacity_out : float, optional
            The capacity out of the link, default is calculated based on other parameters.
        capacity_in : float, optional
            The capacity into the link, default is calculated based on other parameters.
        eular_dx : float, optional
            The space aggregation size for link traffic state computation, default is 1/10 of link length or free flow distance per simulation step, whichever is larger.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        user_attribute : any, optional
            Additional (meta) attributes defined by users. Same functionality to `attribute`, but with more understandable name.
        user_function : func, optional
            User-defined custom function that is automatically called when the timestep is incremented (more precisely, when `update()` is called). It takes only one argument: the Link object itself. Example: The following code prints the current number of vehicles on the link at each timestep. If user_function=None (default), no functions will be executed.

            >>> def user_function(link):
            >>>     print(len(link.vehicles))
            >>> W = World(...)
            >>> W.addLink("link", "node1", "node2, 1000, user_function=user_function)
            >>> ... #define your scenario
            >>> W.exec_simulation()

        auto_rename : bool, optional
            Whether to automatically rename the link if the name is already used. Default is False (raise an exception).

        Attributes
        ----------
        speed : float
            Average speed of traffic on the link.
        density : float
            Density of traffic on the link.
        flow : float
            Flow of traffic on the link.
        num_vehicles : float
            Number of vehicles on the link.
        num_vehicles_queue : float
            Number of slow vehicles (due to congestion) on the link.
        free_flow_speed : float
            Free flow speed of the link.
        jam_density : float
            Jam density of the link.
        capacity_out : float
            Capacity for outflow from the link.
        capacity_in : float
            Capacity for inflow to the link.
        merge_priority : float
            The priority of the link when merging at the downstream node.
        """
        return Link(W, name, start_node, end_node, length, free_flow_speed=free_flow_speed, jam_density=jam_density, jam_density_per_lane=jam_density_per_lane, number_of_lanes=number_of_lanes, merge_priority=merge_priority, signal_group=signal_group, capacity_out=capacity_out, capacity_in=capacity_in, eular_dx=eular_dx, attribute=attribute, user_attribute=user_attribute, user_function=user_function, auto_rename=auto_rename)

    def addVehicle(W, *args, direct_call=True, **kwargs) -> Vehicle:
        """
        Add a vehicle to world.

        Parameters
        ----------
        orig : str | Node
            The origin node.
        dest : str | Node
            The destination node.
        departure_time : int
            The departure time of the vehicle.
        name : str, optional
            The name of the vehicle, default is the id of the vehicle.
        route_pref : dict, optional
            The preference weights for links, default is 0 for all links.
        route_choice_principle : str, optional
            The route choice principle of the vehicle, default is the network's route choice principle.
        mode : str, optional
            The mode of the vehicle. Available options are "single_trip" and "taxi", default is "single_trip".
            "single_trip": The vehicle makes a single trip from the origin to the destination.
            "taxi": The vehicle serves multiple trips by specifying sequence of destinations. The destination list `Vehicle.dest_list` can be dynamically updated externaly.
        links_prefer : list of str, optional
            The names of the links the vehicle prefers, default is empty list.
        links_avoid : list of str, optional
            The names of the links the vehicle avoids, default is empty list.
        trip_abort : int, optional
            Whether to abort the trip if a dead end is reached, default is 1.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        auto_rename : bool, optional
            Whether to automatically rename the vehicle if the name is already used. Default is False.

        Returns
        -------
        object
            the added Vehicle object.

        Notes
        -----
        This function acts as a wrapper for creating a Vehicle object and adding it to the network.
        It passes all given arguments and keyword arguments to the Vehicle class initialization.
        """
        return Vehicle(W, *args, **kwargs)

    @demand_info_record
    def adddemand(W, orig: str|Node, dest: str|Node, t_start: float, t_end: float, flow: float =-1, volume: float =-1, attribute=None, direct_call=True):
        """
        Generate vehicles by specifying time-dependent origin-destination demand.

        Parameters
        ----------
        orig : str | Node
            The name or object of the origin node.
        dest : str | Node
            The name or object of the destination node.
        t_start : float
            The start time for the demand in seconds.
        t_end : float
            The end time for the demand in seconds.
        flow : float, optional
            The flow rate from the origin to the destination in vehicles per second.
        volume: float, optional
            The demand volume from the origin to the destination. If volume is specified, the flow is ignored.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        """

        if volume > 0:
            flow = volume/(t_end-t_start)

        f = 0

        for t in range(int(t_start/W.DELTAT), int(t_end/W.DELTAT)):
            f += flow*W.DELTAT
            while f >= W.DELTAN:
                W.addVehicle(orig, dest, t, departure_time_is_time_step=1, attribute=attribute, direct_call=False)
                f -= W.DELTAN

        

    @demand_info_record
    def adddemand_point2point(W, x_orig, y_orig, x_dest, y_dest, t_start, t_end, flow=-1, volume=-1, attribute=None, direct_call=True):
        """
        Generate vehicles by specifying time-dependent origin-destination demand using coordinates.

        Parameters
        ----------
        x_orig : float
            The x-coordinate of the origin.
        y_orig : float
            The y-coordinate of the origin.
        x_dest : float
            The x-coordinate of the destination.
        y_dest : float
            The y-coordinate of the destination.
        t_start : float
            The start time for the demand in seconds.
        t_end : float
            The end time for the demand in seconds.
        flow : float, optional
            The flow rate from the origin to the destination in vehicles per second.
        volume: float, optional
            The demand volume from the origin to the destination. If volume is specified, the flow is ignored.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        """
        orig = W.get_nearest_node(x_orig, y_orig)
        dest = W.get_nearest_node(x_dest, y_dest)
        W.adddemand(orig, dest, t_start, t_end, flow, volume, attribute, direct_call=False)

    @demand_info_record
    def adddemand_area2area(W, x_orig, y_orig,  radious_orig, x_dest, y_dest, radious_dest, t_start, t_end, flow=-1, volume=-1, attribute=None, direct_call=True):
        """
        Generate vehicles by specifying time-dependent origin-destination demand by specifying circular areas. `adddemand_area2area()` is not recommended as it may truncate demand. Consider to use new `adddemand_area2area2()` which is more accurate, smooth, and fast.

        Parameters
        ----------
        x_orig : float
            The x-coordinate of the center of the origin area.
        y_orig : float
            The y-coordinate of the center of the origin area.
        radious_orig : float
            The radious of the origin area. Note that too large radious may generate too sparse demand that is rounded to zero.
        x_dest : float
            The x-coordinate of the center of the destination area.
        y_dest : float
            The y-coordinate of the center of the destination area.
        radious_dest : float
            The radious of the destination area.
        t_start : float
            The start time for the demand in seconds.
        t_end : float
            The end time for the demand in seconds.
        flow : float, optional
            The flow rate from the origin to the destination in vehicles per second.
        volume: float, optional
            The demand volume from the origin to the destination. If volume is specified, the flow is ignored.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        """
        warnings.warn(
            "`adddemand_area2area()` is not recommended as it may truncate demand. Consider to use new `adddemand_area2area2()` which is more accurate, smooth, and fast.",
            FutureWarning
        )

        origs = W.get_nodes_in_area(x_orig, y_orig, radious_orig)
        dests = W.get_nodes_in_area(x_dest, y_dest, radious_dest)

        origs_new = []
        dests_new = []
        for o in origs:
            if len(o.outlinks) != 0:
                origs_new.append(o)
        for d in dests:
            if len(d.inlinks) != 0:
                dests_new.append(d)
        origs = origs_new
        dests = dests_new
        if len(origs) == 0:
            origs.append(W.get_nearest_node(x_orig, y_orig))
        if len(dests) == 0:
            dests.append(W.get_nearest_node(x_dest, y_dest))
        
        if flow != -1:
            flow = flow/(len(origs)*len(dests))
        if volume != -1:
            volume = volume/(len(origs)*len(dests))
        for o in origs:
            for d in dests:
                W.adddemand(o, d, t_start, t_end, flow, volume, attribute, direct_call=False)
    
    @demand_info_record
    def adddemand_nodes2nodes(W, origs: list[str|Node], dests: list[str|Node], t_start: float, t_end: float, flow: float=-1, volume: float=-1, attribute=None, direct_call=True):
        """
        Generate vehicles by specifying time-dependent origin-destination demand by specifying origin area (i.e., list of nodes) and destination one. `adddemand_nodes2nodes()` is not recommended as it may truncate demand. Consider to use new `adddemand_nodes2nodes2() which is more accurate, smooth, and fast.

        Parameters
        ----------
        origs : list
            The list of origin nodes. The items can be Node objects or names of Nodes.
        dests : list
            The list of destination nodes. The items can be Node objects or names of Nodes.
        t_start : float
            The start time for the demand in seconds.
        t_end : float
            The end time for the demand in seconds.
        flow : float, optional
            The flow rate from the origin to the destination in vehicles per second.
        volume: float, optional
            The demand volume from the origin to the destination. If volume is specified, the flow is ignored.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        """
        warnings.warn(
            "`adddemand_nodes2nodes()` is not recommended as it may truncate demand. Consider to use new `adddemand_nodes2nodes2() which is more accurate, smooth, and fast.`",
            FutureWarning
        )

        origs_new = []
        dests_new = []
        for oo in origs:
            o = W.get_node(oo)
            if len(o.outlinks) != 0:
                origs_new.append(o)
        for dd in dests:
            d = W.get_node(dd)
            if len(d.inlinks) != 0:
                dests_new.append(d)
        origs = origs_new
        dests = dests_new
        
        if flow != -1:
            flow = flow/(len(origs)*len(dests))
        if volume != -1:
            volume = volume/(len(origs)*len(dests))
        for o in origs:
            for d in dests:
                W.adddemand(o, d, t_start, t_end, flow, volume, attribute, direct_call=False)

    @demand_info_record
    def adddemand_area2area2(W, x_orig:float, y_orig:float,  radious_orig:float, x_dest:float, y_dest:float, radious_dest:float, t_start:float, t_end:float, flow:float=-1, volume:float=-1, attribute=None, direct_call=True):
        """
        Generate vehicles by specifying time-dependent origin-destination demand by specifying circular areas. This is new version of `adddemand_area2area`, more efficient, more smooth, and more accurate. However, it introduces some randomness.

        Parameters
        ----------
        x_orig : float
            The x-coordinate of the center of the origin area.
        y_orig : float
            The y-coordinate of the center of the origin area.
        radious_orig : float
            The radious of the origin area. Note that too large radious may generate too sparse demand that is rounded to zero.
        x_dest : float
            The x-coordinate of the center of the destination area.
        y_dest : float
            The y-coordinate of the center of the destination area.
        radious_dest : float
            The radious of the destination area.
        t_start : float
            The start time for the demand in seconds.
        t_end : float
            The end time for the demand in seconds.
        flow : float, optional
            The flow rate from the origin to the destination in vehicles per second.
        volume: float, optional
            The demand volume from the origin to the destination. If volume is specified, the flow is ignored.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        """
        origs = W.get_nodes_in_area(x_orig, y_orig, radious_orig)
        dests = W.get_nodes_in_area(x_dest, y_dest, radious_dest)

        if flow >= 0 and volume == -1:
            volume = flow*(t_end-t_start)
        size = int(volume/W.DELTAN)

        origs_new = []
        dests_new = []
        for oo in origs:
            o = W.get_node(oo)
            if len(o.outlinks) != 0:
                origs_new.append(o)
        for dd in dests:
            d = W.get_node(dd)
            if len(d.inlinks) != 0:
                dests_new.append(d)
        origs = origs_new
        dests = dests_new
        if len(origs) == 0:
            origs.append(W.get_nearest_node(x_orig, y_orig))
        if len(dests) == 0:
            dests.append(W.get_nearest_node(x_dest, y_dest))

        ts = np.linspace(t_start, t_end, size)
        
        os = W.rng.choice(origs, size=size)
        ds = W.rng.choice(dests, size=size)
        
        for t, o, d, in zip(ts, os, ds):
            d2 = d
            if o == d:
                d2 = W.rng.choice([dd for dd in dests if dd!=d])
            W.addVehicle(o, d2, t, attribute=attribute, direct_call=False)


    @demand_info_record
    def adddemand_nodes2nodes2(W, origs:list[str|Node], dests:list[str|Node], t_start:float, t_end:float, flow:float=-1, volume:float=-1, attribute=None, direct_call=True):
        """
        Generate vehicles by specifying time-dependent origin-destination demand by specifying origin area (i.e., list of nodes) and destination one. This is new version of `adddemand_nodes2nodes`, more efficient, more smooth, and more accurate. However, it introduces some randomness.

        Parameters
        ----------
        origs : list
            The list of origin nodes. The items can be Node objects or names of Nodes.
        dests : list
            The list of destination nodes. The items can be Node objects or names of Nodes.
        t_start : float
            The start time for the demand in seconds.
        t_end : float
            The end time for the demand in seconds.
        flow : float, optional
            The flow rate from the origin to the destination in vehicles per second.
        volume: float, optional
            The demand volume from the origin to the destination. If volume is specified, the flow is ignored.
        attribute : any, optional
            Additional (meta) attributes defined by users.
        """
        
        if flow >= 0 and volume == -1:
            volume = flow*(t_end-t_start)
        size = int(volume/W.DELTAN)

        origs_new = []
        dests_new = []
        for oo in origs:
            o = W.get_node(oo)
            if len(o.outlinks) != 0:
                origs_new.append(o)
        for dd in dests:
            d = W.get_node(dd)
            if len(d.inlinks) != 0:
                dests_new.append(d)
        origs = origs_new
        dests = dests_new
        ts = np.linspace(t_start, t_end, size)
        
        os = W.rng.choice(origs, size=size)
        ds = W.rng.choice(dests, size=size)
        
        for t, o, d, in zip(ts, os, ds):
            d2 = d
            if o == d:
                d2 = W.rng.choice([dd for dd in dests if dd!=d])
            W.addVehicle(o, d2, t, attribute=attribute, direct_call=False)

    def finalize_scenario(W, tmax:float|None=None, *, create_analyzer:bool=True):
        """
        Finalizes the settings and preparations for the simulation scenario execution.

        Parameters
        ----------
        tmax : float, optional
            The maximum simulation time. If not provided, it will be determined based on the departure times of the vehicles.
        create_analyzer : bool, optional
            Whether to create the result Analyzer for this World. Default is True.
            When True, an Analyzer is created as in previous UXsim versions.

            Setting this to False does not merely disable visualization. It skips
            creation of ``W.analyzer`` itself. The normal ``exec_simulation()``
            workflow expects ``W.analyzer`` to exist because vehicle logging and
            other result-recording operations write simulation data to it.
            Therefore, a World finalized with ``create_analyzer=False`` must not
            be executed through the normal ``exec_simulation()`` workflow.

            Use ``create_analyzer=False`` only for an internal virtual World that
            is processed by a dedicated loop known not to access ``W.analyzer``.
            The Level 2 mimic World satisfies this condition. It does not call the
            normal ``exec_simulation()`` method. Instead, it uses a limited virtual
            loop to estimate the trigger Vehicle's passage timestep without
            producing normal analysis or visualization results.

            A World finalized with ``create_analyzer=False`` is not a
            general-purpose simulation World. Use the default value ``True`` for
            normal UXsim simulations and for any workflow that requires Analyzer
            output.

        Notes
        -----
        This function is automatically called by `exec_simulation()` if it has not been called manually.
        """
        if W.TMAX == None:
            if tmax == None:
                tmax = 0
                for veh in W.VEHICLES.values():
                    if veh.departure_time*W.DELTAT > tmax:
                        tmax = veh.departure_time*W.DELTAT
                W.TMAX = (tmax//1800+2)*1800
            else:
                W.TMAX = tmax    #s

        W.T = 0 #timestep
        W.TIME = 0 #s

        W.TSIZE = int(W.TMAX/W.DELTAT)
        W.Q_AREA = ddict(lambda: np.zeros(int(W.TMAX/W.EULAR_DT)))
        W.K_AREA = ddict(lambda: np.zeros(int(W.TMAX/W.EULAR_DT)))
        for l in W.LINKS:
            l.init_after_tmax_fix()

        #generate adjacency matrix
        W.ROUTECHOICE = RouteChoice(W)
        W.ADJ_MAT = np.zeros([len(W.NODES), len(W.NODES)])
        W.ADJ_MAT_LINKS = dict() #リンクオブジェクトが入った隣接行列（的な辞書）
        W.NODE_PAIR_LINKS = dict() #リンクオブジェクトが入った隣接行列（的な辞書）．キーはノード名
        for link in W.LINKS:
            for i,start_node in enumerate(W.NODES):
                if start_node == link.start_node:
                    break
            for j,end_node in enumerate(W.NODES):
                if end_node == link.end_node:
                    break
            W.ADJ_MAT[i,j] = 1
            W.ADJ_MAT_LINKS[i,j] = link
            W.NODE_PAIR_LINKS[start_node.name,end_node.name] = link

        if create_analyzer:
            W.analyzer = Analyzer(W)

        W.finalized = 1

        ## 問題規模表示
        if W.print_mode:
            W.print_scenario_stats()

        W.sim_start_time = time.time()
        W.print("simulating...")

    def print_scenario_stats(W):
        """
        Print scenario stats.
        """
        if W.finalized:
            print("simulation setting:")
        else:
            print("simulation setting (not finalized):")
        print(" scenario name:", W.name)
        print(" simulation duration:\t", W.TMAX, "s")
        print(" number of vehicles:\t", len(W.VEHICLES)*W.DELTAN, "veh")
        print(" total road length:\t", sum([l.length for l in W.LINKS]),"m")
        print(" timestep size:\t", W.DELTAT, "s")
        print(" platoon size:\t\t", W.DELTAN, "veh")
        if W.finalized:
            print(" number of timesteps:\t", W.TSIZE)
        else:
            print(" number of timesteps:\t", W.TMAX/W.DELTAT)
        print(" number of platoons:\t", len(W.VEHICLES))
        print(" number of links:\t", len(W.LINKS))
        print(" number of nodes:\t", len(W.NODES))
        print(" setup time:\t\t", f"{time.time()-W.world_start_time:.2f}", "s")

    def _require_tvt_evaluation_end_timestep(W):
        """
        Return the TVT evaluation end timestep, or None when unset.

        A set value is the last timestep that still runs traffic and TVT.
        It must be a non-bool int in ``0 .. TSIZE-1``. ``TSIZE`` itself is
        not a valid last timestep.
        """
        value = W.order_control_tvt_evaluation_end_timestep
        if value is None:
            return None
        if type(value) is not int or value < 0 or value >= W.TSIZE:
            raise ValueError(
                "order_control_tvt_evaluation_end_timestep must be None or a "
                "Python int greater than or equal to 0 and less than TSIZE; "
                f"got {value!r}, TSIZE={W.TSIZE}."
            )
        return value

    def _tvt_evaluation_has_ended(W, evaluation_end_timestep):
        """
        True after the real World has moved past the last evaluation timestep.

        The evaluation end timestep itself is still inside the evaluation.
        ``World.T == evaluation_end_timestep + 1`` is the first ended state.
        """
        if evaluation_end_timestep is None:
            return False
        return W.T > evaluation_end_timestep

    def _maybe_finalize_tvt_mp_evaluation_end_unobserved_passages(W) -> None:
        """Finalize waiting actual passages when evaluation has just ended."""
        evaluation_end_timestep = W._require_tvt_evaluation_end_timestep()
        if evaluation_end_timestep is None:
            return
        if W.T != evaluation_end_timestep + 1:
            return
        from uxsim.order_control_tvt_mp_actual_passage import (
            commit_tvt_mp_actual_passage_evaluation_end_unobserved_finalization,
            commit_tvt_mp_individual_ex_post_evaluation,
            commit_tvt_mp_trade_ex_post_evaluation,
            prepare_tvt_mp_actual_passage_evaluation_end_unobserved_finalization,
            prepare_tvt_mp_individual_ex_post_evaluation,
            prepare_tvt_mp_trade_ex_post_evaluation,
        )
        unobserved_prepared_update = (
            prepare_tvt_mp_actual_passage_evaluation_end_unobserved_finalization(
                W,
            )
        )
        commit_tvt_mp_actual_passage_evaluation_end_unobserved_finalization(
            unobserved_prepared_update,
        )
        ex_post_prepared_update = prepare_tvt_mp_trade_ex_post_evaluation(W)
        commit_tvt_mp_trade_ex_post_evaluation(ex_post_prepared_update)
        individual_ex_post_prepared_update = (
            prepare_tvt_mp_individual_ex_post_evaluation(W)
        )
        commit_tvt_mp_individual_ex_post_evaluation(
            individual_ex_post_prepared_update,
        )

    def exec_simulation(W, until_t:float|None=None, duration_t:float|None=None, duration_t2:float|None=None):
        """
        Execute the main loop of the simulation.

        Parameters
        ----------
        until_t : float or None, optional
            The time until the simulation is to be executed in seconds. 
            If all of `until_t` and `duration_t` and `duration_t2` are None, the simulation is executed until the end. Default is None.
        duration_t : float or None, optional
            The duration for which the simulation is to be executed in seconds. Simulation runs `duration_t+1` seconds for a technical reason. Old setting, not recommended.
            If all of `until_t` and `duration_t` and `duration_t2` are None, the simulation is executed until the end. Default is None. Recommended. 
        duration_t2 : float or None, optional
            The duration for which the simulation is to be executed in seconds. Simulation runs `duration_t2` seconds.
            If all of `until_t` and `duration_t` and `duration_t2` are None, the simulation is executed until the end. Default is None. 

        Returns
        -------
        int
            Returns 1 if the simulation is finished, 0 otherwise.

        Notes
        -----
        The function executes the main simulation loop that update links, nodes, and vehicles for each time step.
        It also performs route search and updates the route preference for vehicles at specified intervals.
        The simulation is executed until the end time is reached or until the maximum simulation time is exceeded.
        The nodes, links, and vehicles must be defined before calling this function.
        """

        #finalize the scenario if it has not been done
        if W.finalized == 0:
            W.finalize_scenario()

        evaluation_end_timestep = W._require_tvt_evaluation_end_timestep()
        # Already past the last evaluation timestep. Do not simulate the
        # internal baseline margin, and do not analyze again.
        if W._tvt_evaluation_has_ended(evaluation_end_timestep):
            return 1

        #determine the simulation time
        start_ts = W.T
        if until_t != None:
            end_ts = int(until_t/W.DELTAT)
        elif duration_t2 != None:
            end_ts = start_ts + int(duration_t2/W.DELTAT)-1
        elif duration_t != None:
            end_ts = start_ts + int(duration_t/W.DELTAT)
        else:
            end_ts = W.TSIZE
        if end_ts > W.TSIZE:
            end_ts = W.TSIZE
        # Include evaluation_end_timestep itself. The following timesteps
        # belong to the internal baseline margin and stay unsimulated.
        if (
            evaluation_end_timestep is not None
            and end_ts > evaluation_end_timestep
        ):
            end_ts = evaluation_end_timestep

        if start_ts == end_ts == W.TSIZE:
            if W.print_mode and W.show_progress:
                W.analyzer.show_simulation_progress()
            W.simulation_terminated()
            return 1 #end of simulation
        if end_ts < start_ts:
            raise Exception("exec_simulation error: Simulation duration is not positive. Check until_t or duration_t or duration_t2")

        # Local import avoids a cycle: the driver imports World from this
        # module at runtime. Skip it when evaluation end is unset.
        if evaluation_end_timestep is not None:
            from uxsim.order_control_tvt_mp_driver import run_tvt_mp_driver

        #the main loop
        #print("preping:", W.T, start_ts, end_ts, W.check_simulation_ongoing())
        for W.T in range(start_ts, end_ts+1):
            #print("execing:", W.T, start_ts, end_ts, W.check_simulation_ongoing())
            # One TVT decision before Link.update. A baseline fork replays
            # from Link.update, so the real World must not update links first.
            if evaluation_end_timestep is not None:
                run_tvt_mp_driver(W)
            if W.T == 0:
                W.print("      time| # of vehicles| ave speed| computation time", flush=True)
                W.analyzer.show_simulation_progress()

            for link in W.LINKS:
                link.update()

            for node in W.NODES:
                node.generate()
                node.update()
                
            for node in W.NODES:
                downstream_boundary_observer = (
                    W._order_control_baseline_downstream_boundary_observer
                )
                if downstream_boundary_observer is None:
                    node.transfer()
                    continue

                capture_created = False
                try:
                    capture_created = (
                        downstream_boundary_observer.capture_before_transfer(node)
                    )
                    node.transfer()
                    if capture_created:
                        downstream_boundary_observer.commit_after_transfer(node)
                finally:
                    if capture_created:
                        downstream_boundary_observer.clear_pending()

            for veh in W.VEHICLES_RUNNING.values():
                veh.carfollow()

            for name in list(W.VEHICLES_LIVING.keys()):
                W.VEHICLES_LIVING[name].update()

            if W.route_choice_update_gradual == True:
                if W.T % W.DELTAT_ROUTE == 0:
                    W.ROUTECHOICE.route_search_all(noise=W.DUO_NOISE)
                W.ROUTECHOICE.homogeneous_DUO_update()
            else:
                if W.T % W.DELTAT_ROUTE == 0:
                    W.ROUTECHOICE.route_search_all(noise=W.DUO_NOISE)
                    W.ROUTECHOICE.homogeneous_DUO_update()
                    for veh in W.VEHICLES_LIVING.values():
                        veh.route_pref_update(weight=W.DUO_UPDATE_WEIGHT)

            W.TIME = W.T*W.DELTAT

            if W.print_mode and W.show_progress and W.T%W.show_progress_deltat_timestep == 0 and W.T > 0:
                W.analyzer.show_simulation_progress()
            
            if W.user_function is not None:
                W.user_function(W)

            if W.T == W.TSIZE-1:
                #print("break")
                break

        W.T += 1
        W.TIME = W.T*W.DELTAT

        if W.T == W.TSIZE:
            if W.print_mode and W.show_progress:
                W.analyzer.show_simulation_progress()
            W._maybe_finalize_tvt_mp_evaluation_end_unobserved_passages()
            W.simulation_terminated()
            return 1
        # T is evaluation_end_timestep + 1 here, and TSIZE is still ahead.
        # Analyze once. A later call hits the ended check above.
        if (
            evaluation_end_timestep is not None
            and W.T == evaluation_end_timestep + 1
        ):
            W._maybe_finalize_tvt_mp_evaluation_end_unobserved_passages()
            W.simulation_terminated()
            return 1

        return 0 #simulation not yet finished

    def check_simulation_ongoing(W) -> bool:
        """
        Check whether the simulation is has not reached its final time.

        Returns
        -------
        int
            Returns 1 if the simulation is ongoing and has not reached its final time.
        """
        if W.finalized == 0:
            return True
        evaluation_end_timestep = W._require_tvt_evaluation_end_timestep()
        if W._tvt_evaluation_has_ended(evaluation_end_timestep):
            return False
        return W.T <= W.TSIZE-1

    def simulation_terminated(W):
        """
        Postprocessing after simulation finished.
        """
        W.print(" simulation finished")
        W.analyzer.basic_analysis()

    def get_node(W, node:str|Node) -> Node:
        """
        Get a Node instance by name or object.

        Parameters
        ----------
        node : str or Node object
            The name of the node or the Node object itself.

        Returns
        -------
        Node object
            The found Node object.
        """
        if node == None:
            return None
        
        if type(node) is Node:
            if node in W.NODES:
                return node
            else:
                if node.name in W.NODES_NAME_DICT:
                    return W.NODES_NAME_DICT[node.name]
        elif type(node) is str or type(node) is np.str_:
            if node in W.NODES_NAME_DICT:
                return W.NODES_NAME_DICT[node]
        raise Exception(f"'{node}' is not Node in this World")

    def get_link(W, link:str|Link) -> Link:
        """
        Get a Link instance by name or object.

        Parameters
        ----------
        link : str or Link object
            The name of the link or the Link object itself.

        Returns
        -------
        Link object
            The found Link object.
        """
        if link == None:
            return None
        
        if type(link) is Link:
            if link in W.LINKS:
                return link
            else:
                if link.name in W.LINKS_NAME_DICT:
                    return W.LINKS_NAME_DICT[link.name]
        elif type(link) is str or type(link) is np.str_:
            if link in W.LINKS_NAME_DICT:
                return W.LINKS_NAME_DICT[link]
        raise Exception(f"'{link}' is not Link in this World")

    def get_nearest_node(W, x:float, y:float) -> Node|None:
        """
        Get the nearest node to the given coordinates.

        Parameters
        ----------
        x : float
            The x-coordinate.
        y : float
            The y-coordinate.

        Returns
        -------
        object
            The nearest Node object.
        """
        min_dist = 1e10
        nearest_node = None
        for node in W.NODES:
            dist = (node.x-x)**2 + (node.y-y)**2
            if dist < min_dist:
                min_dist = dist
                nearest_node = node
        return nearest_node

    def get_nodes_in_area(W, x:float, y:float, r:float) -> list[Node]:
        """
        Get the nodes in the area defined by the center coordinates and radius.
        
        Parameters
        ----------
        x : float
            The x-coordinate of the center.
        y : float
            The y-coordinate of the center.
        r : float
            The radius of the area.

        Returns
        -------
        list
            A list of Node objects in the area.
        """
        nodes = []
        for node in W.NODES:
            if (node.x-x)**2 + (node.y-y)**2 < r**2:
                nodes.append(node)
        return nodes

    def defRoute(W, links:list[Link|str], name:str="", trust_input:bool=False) -> "Route":
        """
        Define Route object for this World.

        Parameters
        ----------
        links : list
            List of links (Link object or str)
        name : str
            Name of the route.
        trust_input : bool
            True if you trust the `links` in order to reduce the computation cost by omitting verification.
        """

        return Route(W, links, name=name, trust_input=trust_input)


    def load_scenario_from_csv(W, fname_node, fname_link, fname_demand, tmax=None):
        """
        Load a scenario from CSV files.

        Parameters
        ----------
        fname_node : str
            The file name of the CSV file containing node data.
        fname_link : str
            The file name of the CSV file containing link data.
        fname_demand : str
            The file name of the CSV file containing demand data.
        tmax : float or None, optional
            The maximum simulation time in seconds, default is None.
        """
        W.generate_Nodes_from_csv(fname_node)
        W.generate_Links_from_csv(fname_link)
        W.generate_demand_from_csv(fname_demand)

        if tmax != None:
            W.TMAX = tmax

    def generate_Nodes_from_csv(W, fname):
        """
        Generate nodes in the network from a CSV file.

        Parameters
        ----------
        fname : str
            The file name of the CSV file containing node data.
        """

        with open(fname) as f:
            for r in csv.reader(f):
                if r[1] != "x":
                    W.addNode(r[0], float(r[1]), float(r[2]))

    def generate_Links_from_csv(W, fname):
        """
        Generate links in the network from a CSV file.

        Parameters
        ----------
        fname : str
            The file name of the CSV file containing link data.
        """

        with open(fname) as f:
            for r in csv.reader(f):
                if r[3] != "length":
                    W.addLink(r[0], r[1], r[2], length=float(r[3]), free_flow_speed=float(r[4]), jam_density=float(r[5]), merge_priority=float(r[6]))

    def generate_demand_from_csv(W, fname):
        """
        Generate demand in the network from a CSV file.

        Parameters
        ----------
        fname : str
            The file name of the CSV file containing demand data.
        """
        with open(fname) as f:
            for r in csv.reader(f):
                if r[2] != "start_t":
                    try:
                        W.adddemand(r[0], r[1], float(r[2]), float(r[3]), float(r[4]), float(r[5]))
                    except:
                        W.adddemand(r[0], r[1], float(r[2]), float(r[3]), float(r[4]))

    def save_scenario(W, fname, network=True, demand=True):
        """
        Save the scenario (Node, Link, demand) to a file.

        Parameters
        ----------
        fname : str
            The file name to save the scenario.
        network : bool, optional
            Whether to save the network (Node, Link) data, default is True.
        demand : bool, optional
            Whether to save the demand (adddemand, etc.) data, default is True.
        """
        save_scenario(W, fname, network, demand)

    def load_scenario(W, fname, network=True, demand=True):
        """
        Load a scenario from a file.

        Parameters
        ----------
        fname : str
            The file name to load the scenario.
        network : bool, optional
            Whether to load the network data, default is True.
        demand : bool, optional
            Whether to load the demand data, default is True.
        """
        load_scenario(W, fname, network=network, demand=demand)

    def on_time(W, time):
        """
        Check if the current time step is close to the specified time.

        Parameters
        ----------
        time : float
            The specified time in seconds.

        Returns
        -------
        bool
            Returns True if the current time step is close to the specified time, False otherwise.
        """
        if W.T == int(time/W.DELTAT):
            return True
        else:
            return False

    def change_print_mode(W, print_mode):
        """
        Change the print mode.

        Parameters
        ----------
        print_mode : bool
            The print mode. If True, the print function is enabled. If False, the print function is disabled.
        """

        W.print_mode = print_mode
        if print_mode:
            W.print = print
        else:
            def noprint(*args, **kwargs):
                pass
            W.print = noprint

    @catch_exceptions_and_warn()
    def show_network(W, width=1, left_handed=1, figsize=(6,6), network_font_size=10, node_size=6, show_id=True):
        """
        Visualizes the entire transportation network shape.

        Parameters
        ----------
        W : Network
            The transportation network object.
        width : int, optional
            The width of the links in the visualization. Default is 1.
        left_handed : int, optional
            Determines the direction of the links. If 1, the links drawn with left-handed traffic rule. If 0, the links are right-handed. Default is 1.
        figsize : tuple, optional
            The size of the figure in inches. Default is (6, 6).
        network_font_size : int, optional
            The font size of the node and link labels. If 0, no labels will be displayed. Default is 10.
        node_size : int, optional
            The size of the nodes in the visualization. Default is 6.
        """
        import matplotlib.pyplot as plt
        
        os.makedirs(f"out{W.name}", exist_ok=True)

        plt.rcParams["font.family"] = get_font_for_matplotlib()

        plt.figure(figsize=figsize)
        plt.subplot(111, aspect="equal")
        for n in W.NODES:
            plt.plot(n.x, n.y, "o", c="gray", ms=node_size, zorder=10)
            if network_font_size > 0:
                if show_id:
                    label = f"{n.id}: {n.name}"
                else:
                    label = f"{n.name}"
                plt.text(n.x, n.y, label, c="g", horizontalalignment="center", verticalalignment="top", zorder=20, fontsize=network_font_size)
        for l in W.LINKS:
            x1, y1 = l.start_node.x, l.start_node.y
            x2, y2 = l.end_node.x, l.end_node.y
            vx, vy = (y1-y2)*0.05, (x2-x1)*0.05
            if not left_handed:
                vx, vy = -vx, -vy
            #簡略モード
            xmid1, ymid1 = (2*x1+x2)/3+vx, (2*y1+y2)/3+vy
            xmid2, ymid2 = (x1+2*x2)/3+vx, (y1+2*y2)/3+vy
            plt.plot([x1, xmid1, xmid2, x2], [y1, ymid1, ymid2, y2], "gray", lw=width, zorder=6, solid_capstyle="butt")
            if network_font_size > 0:
                if show_id:
                    label = f"{l.id}: {l.name}"
                else:
                    label = f"{l.name}"
                plt.text(xmid1, ymid1, label, c="b", zorder=20, fontsize=network_font_size)
        maxx = max([n.x for n in W.NODES])
        minx = min([n.x for n in W.NODES])
        maxy = max([n.y for n in W.NODES])
        miny = min([n.y for n in W.NODES])
        buffxy = max([(maxx-minx)/10, (maxy-miny)/10])
        plt.xlim([minx-buffxy, maxx+buffxy])
        plt.ylim([miny-buffxy, maxy+buffxy])
        plt.tight_layout()
        if W.save_mode:
            plt.savefig(f"out{W.name}/network.png")
        if W.show_mode:
            plt.show()
        else:
            plt.close("all")
    
    def copy(W):
        """
        Copy the World object.

        Returns
        -------
        World object
            The copied World object.
        """
        return pickle.loads(pickle.dumps(W))

    def save(W, fname):
        """
        Save the World object.

        Notes
        -----
        The World object is saved as a pickle file.
        """
        with open(f"{fname}.pkl", "wb") as f:
            pickle.dump(W, f)


class Route:
    """
    Class for a route that stores consecutive links.
    """
    def __init__(s, W:World, links:list[Link|str], name:str="", trust_input:bool=False):
        """
        Define a route.

        Parameters
        ----------
        W : World
            The World to which this Route belongs
        links : list
            List of links (Link object or str)
        name : str
            Name of the route.
        trust_input : bool
            True if you trust the `links` in order to reduce the computation cost by omitting verification.

        Examples
        --------
        >>> route = Route(W, ["l1", "l2", "l3"])
        ... vehicle_object.links_prefer = route
        This will enforce the vehicle to travel the route if the route covers the entire links between the OD nodes of the vehicle.

        >>> route = Route(W, ["l1", "l2", "l3"])
        ... for link in route:
        ...     print(link)
        This will print the links in the route.
        """
        s.W = W
        s.name = name
        s.links: list[Link] = []
        if trust_input == False:
            #入力データを検査する場合
            for i in range(0, len(links)-1):
                l1 = W.get_link(links[i])
                l2 = W.get_link(links[i+1])
                if l2 in l1.end_node.outlinks.values():
                    s.links.append(l1)
                else:
                    raise Exception(f"route is not defined by consecutive links: {links}, {l1}")
                    #todo: interpolation based on shotest path
            if len(links) >= 2:
                s.links.append(l2)
            elif len(links) >= 1:
                s.links.append(W.get_link(links[0]))
            else:
                s.links = []
        else:
            #検査せずそのまま使用（計算コスト削減）
            s.links = links
        s.links_name = [l.name for l in s.links]

    def __repr__(s):
        return f"<Route {s.name}: {s.links}>"

    def __iter__(s):
        """
        Override `iter()` function. Iterate the links of the route.
        """
        return iter(s.links)
    
    def __len__(s):
        return len(s.links)
    
    def __getitem__(s, index):
        return s.links[index]
    
    def __eq__(self, other):
        """
        Override `==` operator. If the links of two route are the same, then the routes are the same.
        """
        if isinstance(other, Route):
            return [l.name for l in self.links] == [l.name for l in other.links]
        return NotImplemented

    def actual_travel_time(s, t:float, return_details:bool=False):
        """
        Actual travel time for a (hypothetical) vehicle who start traveling this route on time t.

        Parameters
        ----------
        t : float
            Time in seconds.
        return_details : bool
            True if you want travel time per link.

        Returns
        -------
        float
            The actual travel time.
        list (if `return_details` is True)
            List of travel time per link.
        """
        tt = 0
        tts = []

        for l in s.links:
            link_tt = l.actual_travel_time(t)
            tt += link_tt
            t += link_tt
            tts.append(link_tt)

        if return_details:
            return tt, tts
        else:
            return tt
