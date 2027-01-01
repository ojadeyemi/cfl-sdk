"""Tests for CFLClient team records (api.stats.cfl.ca/stats/teams).

Except for the live checks at the end, these run offline on a canned response.
"""

import pytest

from cfl import CFLClient
from cfl.exceptions import CFLAPINotFoundError

from .conftest import SEASON, SEASON_ID, stub_client

TEAMS = [{"ID": 122345, "team_id": 19}, {"ID": 83579, "team_id": 8}]


def test_all_seasons():
    client = stub_client("https://api.stats.cfl.ca/stats/teams", TEAMS)
    assert client.get_team_stats() == TEAMS


def test_one_season():
    client = stub_client("https://api.stats.cfl.ca/stats/teams?season=2026", TEAMS)
    assert client.get_team_stats(season=2026) == TEAMS


def test_single_team():
    client = stub_client("https://api.stats.cfl.ca/stats/teams?season=2026", TEAMS)
    assert client.get_team_stat(83579, season=2026) == TEAMS[1]


def test_unknown_team_is_not_found():
    client = stub_client("https://api.stats.cfl.ca/stats/teams", TEAMS)
    with pytest.raises(CFLAPINotFoundError, match="Team stats 1 not found"):
        client.get_team_stat(1)


def test_live_feed_has_only_the_requested_season(client: CFLClient):
    teams = client.get_team_stats(season=SEASON)
    assert len(teams) == 9
    for team in teams:
        assert [season["season_id"] for season in team["seasons"]] == [SEASON_ID]
