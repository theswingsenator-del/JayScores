"""Tests for Pydantic schemas — validation, serialization, edge cases."""
from datetime import datetime

from app.schemas import (
    AccuracyOut, AccuracyPoint, FixtureOut, FormEntry,
    LeagueOut, MarketGroup, MarketItem, MarketsOut,
    PredictionOut, TeamFormOut, TeamOut,
)


def test_team_out_minimal():
    t = TeamOut(id=1, name="Arsenal")
    assert t.logo is None
    assert t.id == 1


def test_team_out_with_logo():
    t = TeamOut(id=2, name="Chelsea", logo="https://example.com/logo.png")
    assert t.logo == "https://example.com/logo.png"


def test_league_out():
    l = LeagueOut(id=39, name="Premier League")
    assert l.id == 39


def test_form_entry_result_values():
    for result in ("W", "D", "L"):
        e = FormEntry(
            fixture_id=1, date=datetime(2024, 1, 1), opponent="City",
            home=True, goals_for=2, goals_against=1, result=result,
        )
        assert e.result == result


def test_team_form_out_no_params():
    t = TeamOut(id=1, name="Arsenal")
    f = TeamFormOut(team=t, recent=[])
    assert f.attack is None
    assert f.defense is None
    assert f.recent == []


def test_prediction_out_round_trip():
    p = PredictionOut(
        fixture_id=100, model_version="dc_v1",
        ts=datetime(2024, 6, 1, 12, 0),
        pred_home_goals=1.5, pred_away_goals=1.1,
        p_home_win=0.45, p_draw=0.28, p_away_win=0.27,
        p_over25=0.55, p_btts=0.48,
        likely_scoreline="1-1", is_live=False, is_locked=False,
    )
    d = p.model_dump()
    p2 = PredictionOut(**d)
    assert p2.fixture_id == 100
    assert p2.likely_scoreline == "1-1"


def test_fixture_out_without_prediction():
    f = FixtureOut(
        id=1, league_id=39, season=2024,
        date=datetime(2024, 9, 14, 15, 0), status="NS",
        minute=None, home_goals=None, away_goals=None,
        is_featured=False,
        home=TeamOut(id=1, name="Arsenal"),
        away=TeamOut(id=2, name="Chelsea"),
    )
    assert f.prediction is None


def test_accuracy_out_empty():
    a = AccuracyOut(total_evaluated=0, overall_outcome_acc=None, points=[])
    assert a.total_evaluated == 0


def test_accuracy_point():
    p = AccuracyPoint(
        period="2024-09", n=30,
        outcome_acc=0.6, scoreline_acc=0.12,
        over25_acc=0.7, btts_acc=0.55, brier=0.22,
    )
    assert 0 <= p.outcome_acc <= 1
    assert p.n == 30


def test_markets_out():
    m = MarketsOut(
        fixture_id=100, model_version="dc_v1",
        groups=[
            MarketGroup(name="Match Result", markets=[
                MarketItem(label="Home", prob=0.45),
                MarketItem(label="Draw", prob=0.28),
                MarketItem(label="Away", prob=0.27),
            ]),
        ],
    )
    assert len(m.groups) == 1
    probs = [i.prob for i in m.groups[0].markets]
    assert abs(sum(probs) - 1.0) < 0.01
