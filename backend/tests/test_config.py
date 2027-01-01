"""Tests for config defaults and type coercion."""
import importlib
import os


def test_league_ids_default():
    from app import config
    assert config.LEAGUE_IDS == [39, 140, 1]


def test_league_names_all_present():
    from app import config
    for lid in config.LEAGUE_IDS:
        assert lid in config.LEAGUE_NAMES


def test_league_seasons_match_ids():
    from app import config
    for lid in config.LEAGUE_IDS:
        assert lid in config.LEAGUE_SEASONS


def test_history_seasons_match_ids():
    from app import config
    for lid in config.LEAGUE_IDS:
        assert lid in config.HISTORY_SEASONS
        assert isinstance(config.HISTORY_SEASONS[lid], list)


def test_quota_defaults():
    from app import config
    assert config.DAILY_API_QUOTA == 100
    assert config.QUOTA_SAFETY_MARGIN == 5
    assert config.QUOTA_SAFETY_MARGIN < config.DAILY_API_QUOTA


def test_max_goals_positive():
    from app import config
    assert config.MAX_GOALS > 0


def test_world_cup_slow_decay():
    from app import config
    assert config.LEAGUE_HALF_LIFE[1] > config.DECAY_HALF_LIFE_DAYS
