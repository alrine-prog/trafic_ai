from traffic_ai.deployment.traffic_controller import apply_simulated_action, choose_phase


def test_choose_phase_returns_longest_queue():
    assert choose_phase([2, 7]) == 1


def test_choose_phase_rejects_invalid_state():
    try:
        choose_phase([-1, 2])
    except ValueError:
        pass
    else:
        raise AssertionError("Negative queue lengths must be rejected")


def test_apply_simulated_action_is_marked_simulation_only():
    result = apply_simulated_action([5, 3])
    assert result == {"phase": 0, "simulation_only": True}
