from frugal_tclab.tclab_sim import simulate_tclab_pi


def test_tclab_tracks_setpoint():
    r = simulate_tclab_pi(t_end_s=500.0, sp_c=50.0)
    assert r["final_err_C"] < 2.5
