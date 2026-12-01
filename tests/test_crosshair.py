import pytest
import web.crosshair as mod

CASES = [
    ("crs_time_align", (1,)),
    ("crs_hysteresis", (1,)),
    ("crs_shared_viewport", (1,)),
    ("crs_visible_set", (1,)),
    ("crs_label_thin", (1,)),
    ("crs_resize_redraw", (1,)),
    ("load_crosshair", (1,)),
    ("build_crosshair", (1,)),
    ("render_crosshair", (1,)),
    ("validate_crosshair", (1,)),
    ("metrics_crosshair", (1,)),
    ("audit_crosshair", (1,)),
    ("fallback_crosshair", (1,)),
    ("determinism_crosshair", (1,)),
    ("replay_crosshair", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
