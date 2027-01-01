"""Tests for CFLClient.get_player_pims (api.stats.cfl.ca/players/{id}/stats)."""

import pytest

from cfl import CFLClient
from cfl.exceptions import CFLAPINotFoundError

from .conftest import SEASON_ID, stub_client


def test_adds_the_photo_url():
    client = stub_client(
        "https://api.stats.cfl.ca/players/156305/stats", {"player_id": 156305}
    )
    assert client.get_player_pims(156305) == {
        "player_id": 156305,
        "photo_url": "https://static.cfl.ca/wp-content/uploads/156305.png",
    }


def test_live_record_has_season_and_game_rows(client: CFLClient):
    player = client.get_player_pims(156305)
    assert player["lastname"] == "HARRIS"
    for rows in (player["seasons"], player["fixtures"]):
        assert any(row["season_id"] == SEASON_ID for row in rows)


def test_live_unknown_player_is_not_found(client: CFLClient):
    with pytest.raises(CFLAPINotFoundError):
        client.get_player_pims(999999999)
