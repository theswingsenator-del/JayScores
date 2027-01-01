"""Tests for the Dixon-Coles predictor — pure math, no DB."""
import math
from datetime import datetime, timedelta

import numpy as np

from app.predictor.dixon_coles import DixonColesPredictor, _dc_correction
from app.predictor.base import MatchResult


def _make_results(n=40):
    """Synthetic results: team 1 strong at home, team 2 average, team 3 weak."""
    rng = np.random.default_rng(42)
    teams = [1, 2, 3]
    results = []
    base = datetime(2024, 1, 1)
    for i in range(n):
        h, a = teams[i % 3], teams[(i + 1) % 3]
        hg = int(rng.poisson(1.8 if h == 1 else 1.2))
        ag = int(rng.poisson(0.8 if a == 3 else 1.1))
        results.append(MatchResult(
            home_id=h, away_id=a,
            home_goals=min(hg, 10), away_goals=min(ag, 10),
            date=base + timedelta(days=i),
        ))
    return results


def test_dc_correction_values():
    lh, la, rho = 1.5, 1.0, -0.05
    assert _dc_correction(0, 0, lh, la, rho) == 1 - lh * la * rho
    assert _dc_correction(0, 1, lh, la, rho) == 1 + lh * rho
    assert _dc_correction(1, 0, lh, la, rho) == 1 + la * rho
    assert _dc_correction(1, 1, lh, la, rho) == 1 - rho
    assert _dc_correction(2, 3, lh, la, rho) == 1.0


def test_fit_returns_params():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    results = _make_results()
    params = dc.fit(results, as_of=datetime(2024, 3, 1))
    assert "attack" in params
    assert "defense" in params
    assert "home_adv" in params
    assert "rho" in params
    assert params["converged"] is True


def test_predict_probabilities_sum_to_one():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    pred = dc.predict(1, 2)
    total = pred.p_home_win + pred.p_draw + pred.p_away_win
    assert abs(total - 1.0) < 0.01


def test_predict_lambdas_positive():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    pred = dc.predict(1, 3)
    assert pred.lambda_home > 0
    assert pred.lambda_away > 0


def test_goals_matrix_shape():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    lh, la = dc.lambdas(1, 2)
    m = dc.goals_matrix(lh, la)
    assert m.shape == (7, 7)
    assert abs(m.sum() - 1.0) < 1e-6


def test_load_params_roundtrip():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    params = dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    dc2 = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc2.load_params(params)
    p1 = dc.predict(1, 2)
    p2 = dc2.predict(1, 2)
    assert abs(p1.p_home_win - p2.p_home_win) < 1e-6


def test_unknown_team_gets_neutral():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    pred = dc.predict(999, 998)
    assert pred.lambda_home > 0
    assert abs(pred.p_home_win + pred.p_draw + pred.p_away_win - 1.0) < 0.01


def test_likely_scoreline_format():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    pred = dc.predict(1, 2)
    parts = pred.likely_scoreline.split("-")
    assert len(parts) == 2
    assert all(p.isdigit() for p in parts)


def test_over25_btts_range():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    pred = dc.predict(1, 2)
    assert 0 <= pred.p_over25 <= 1
    assert 0 <= pred.p_btts <= 1


def test_home_advantage_positive():
    dc = DixonColesPredictor(half_life_days=180, max_goals=6)
    dc.fit(_make_results(), as_of=datetime(2024, 3, 1))
    assert dc.home_adv > 0


def test_fit_empty_raises():
    dc = DixonColesPredictor()
    try:
        dc.fit([])
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
