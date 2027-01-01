"""Type definitions for the CFL API SDK."""

from datetime import datetime
from typing import NotRequired, Required, TypedDict


class Metadata(TypedDict):
    """Revision tracking metadata for API entities"""

    created_at: datetime
    revision_at: datetime
    revision: int


class Location(TypedDict, total=False):
    """Address and location information"""

    street1: str | None
    street2: str | None
    city: str | None
    prov_state: str | None
    country: str
    postal_code: str | None


class Genius(TypedDict, total=False):
    """System-specific data and error tracking"""

    id: int
    error: str | None
    messages: list
    last_update: datetime


class Team(TypedDict):
    """CFL team information and branding details"""

    ID: int
    name: str
    region_label: str
    abbreviation: str
    team_zone: str
    time_zone: str
    primary_color: str
    accent_color: str
    text_color: str
    team_order: int
    logo_svg: str
    office_location: Location | None
    clubname: str
    default_venue_id: int
    genius: Genius
    metadata: Metadata


class Venue(TypedDict):
    """Type hint for venue info"""

    ID: int
    name: str
    capacity: int
    grey_cup_capacity: int | None
    time_zone: str
    office_location: Location | None
    metadata: Metadata


class Season(TypedDict, total=False):
    """Important dates for specific season"""

    ID: Required[int]
    year: Required[int]
    preseason_weeks: list[str]
    season_weeks: list[str]
    semi_final_weeks: list[str]
    final_weeks: list[str]
    start_date: str
    end_date: str | None
    grey_cup_final_week: str | None
    metadata: Metadata


class FixtureVenue(TypedDict, total=False):
    """Detailed venue information for game fixtures"""

    ID: int
    name: str
    capacity: int
    grey_cup_capacity: int
    media_entrance_gate: str | None
    press_box: str | None
    home_dressing_room: str | None
    away_dressing_room: str | None
    radio_station: str | None
    time_zone: str
    office_location: Location
    ticket_office_location: Location | None
    genius: Genius
    metadata: Metadata


class College(TypedDict, total=False):
    """CFL college/university information"""

    ID: Required[int]
    name: Required[str]
    location: str
    region: str
    conference: str
    metadata: Metadata


class PlayerLookup(TypedDict):
    """Lightweight player search result from lookup endpoint"""

    ID: int
    name: str


PlayerPosition = TypedDict(
    "PlayerPosition",
    {"value": int, "str": str, "description": str, "order": int, "squad": str},
)
"""Player position enum entry"""

RosterPlayerState = TypedDict(
    "RosterPlayerState",
    {"value": int, "str": str, "description": str, "order": int},
)
"""Roster player state enum entry"""


class Player(TypedDict, total=False):
    """CFL player profile"""

    ID: Required[int]
    firstname: Required[str]
    lastname: Required[str]
    middlenames: str | None
    nationality: str
    position: str
    roster_counter: str
    college_id: int | None
    jersey_no: int | None
    jersey_no_alt: int | None
    height_ft: int | None
    height_in: int | None
    weight_lbs: int | None
    birthdate: str | None
    birthplace: str | None
    draft_year: int | None
    draft_round: int | None
    draft_pick: int | None
    draft_overall_pick: int | None
    draft_team: str | None
    eligibility: str | None
    eligibility_team_id: int | None
    veteran_status: int | None
    current_veteran_status: str | None
    headshot_url: str | None
    circle_headshot_url: str | None
    relations: NotRequired["PlayerRelations"]
    metadata: Metadata


class PlayerRelations(TypedDict, total=False):
    """Related entities embedded on a player"""

    college: College


class RosterPlayerRelations(TypedDict, total=False):
    """Related entities embedded on a roster player"""

    player: Player


class RosterSummaryTeam(TypedDict, total=False):
    """Team reference within a roster summary entry"""

    ID: int
    name: str
    region_label: str


class RosterSummary(TypedDict):
    """Per-team roster state and nationality counts"""

    ID: int
    no_entry_state: int
    game_roster_state: int
    practice_roster_state: int
    negotiation_list_state: int
    injury_state: int
    suspension_state: int
    retired_state: int
    canadian_nationality: int
    canadian_nationality_rostered: int
    american_nationality: int
    american_nationality_rostered: int
    other_nationality: int
    other_nationality_rostered: int
    team: RosterSummaryTeam


class FixtureRelations(TypedDict, total=False):
    """Related entities for game fixtures"""

    venue: FixtureVenue
    season: Season


class Fixture(TypedDict, total=False):
    """Fixture (Games) in  a season"""

    ID: Required[int]
    season_id: Required[int]
    season_game_count: int | None
    home_team_id: int | None
    home_team_score: int | None
    home_game_count: int | None
    away_team_id: int | None
    away_team_score: int | None
    week: Required[int]
    game_type_id: int
    game_clock: str | None
    game_status: str | None
    start_at: Required[str | None]
    start_at_local: Required[str | None]
    venue_id: int | None
    broadcasting_options: list[str] | None
    relations: FixtureRelations
    metadata: Metadata
    genius: Genius


class RosterPlayer(TypedDict):
    """Individual player information and details"""

    ID: int
    player_id: int
    firstname: str
    lastname: str
    jersey_no: int | None
    birthdate: str | None
    height_ft: int | None
    height_in: int | None
    weight_lbs: int | None
    college_id: int | None
    college: str
    position: str
    return_from_injury_date: NotRequired[str | None]
    return_to_practice_date: NotRequired[str | None]
    state: str
    available_roster: bool
    no_set: bool
    team_id: list[int]
    teams: list[str]
    files: list
    relations: NotRequired[RosterPlayerRelations]
    metadata: Metadata


class Roster(TypedDict):
    """Type hint for player roster for a specific team"""

    ID: int
    team_id: int
    name: str
    rosterplayers: list[RosterPlayer]
    metadata: Metadata


class LedgerTransaction(TypedDict):
    """Type hint for ledger transactions"""

    transaction_id: int
    description: str
    accepted_at: NotRequired[str]
    distributed_at: str
    firstname: str
    lastname: str
    position: str
    nationality: str
    college: str | None
    team_abbr: NotRequired[str | None]
    action: str
    is_distributed: bool
    player_id: int
    resource_type: str
    state_change: str | None
    previous_state: str | None


class BaseTeamStats(TypedDict, total=False):
    """Base class for all team statistical data"""

    defensiveExtraPointsBlocked: int | None
    driveGoalToGoSucceeded: int | None
    driveGoalToGoAttempted: int | None
    driveInsideTwentyAttempted: int | None
    driveInsideTwentySucceeded: int | None
    driveInsideTwentySucceededPercentage: float | None
    drives: int | None
    extraPointsAttempted: int | None
    extraPointsSucceeded: int | None
    fieldGoalsAttempted: int | None
    fieldGoalsAverageYards: float | None
    fieldGoalsMissed: int | None
    fieldGoalsMissedReturns: int | None
    fieldGoalsMissedReturnsYards: int | None
    fieldGoalsMissedReturnsYardsAverage: float | None
    fieldGoalsMissedReturnsYardsLongest: int | None
    fieldGoalsSucceeded: int | None
    fieldGoalsSucceededPercentage: float | None
    fieldGoalsSucceededYardsLongest: int | None
    fieldGoalsYards: int | None
    firstDowns: int | None
    firstDownsAttempted: int | None
    firstDownsByPass: int | None
    firstDownsByPenalties: int | None
    firstDownsByRush: int | None
    firstDownsConversions: int | None
    firstDownsConversionsPercentage: float | None
    firstDownsPenalties: int | None
    firstDownsYards: int | None
    firstDownsYardsAverage: float | None
    fourthDownAttempts: int | None
    fourthDownConversions: int | None
    fumbles: int | None
    fumblesForced: int | None
    fumblesLost: int | None
    fumblesOutOfBounds: int | None
    fumblesRecoveries: int | None
    fumblesRecoveriesFromOpponents: int | None
    fumblesRecoveriesOwn: int | None
    fumblesRecoveriesOwnYards: int | None
    fumblesReturnsYards: int | None
    fumblesReturnsYardsLongest: int | None
    interceptions: int | None
    interceptionsReturns: int | None
    interceptionsReturnsYards: int | None
    interceptionsReturnsYardsLongest: int | None
    kickoffs: int | None
    kickoffsInsideEndZone: int | None
    kickoffsInsideTwenty: int | None
    kickoffsKickerReturnsYards: int | None
    kickoffsOutOfBounds: int | None
    kickoffsReturns: int | None
    kickoffsReturnsYards: int | None
    kickoffsReturnsYardsAverage: float | None
    kickoffsReturnsYardsLongest: int | None
    kickoffsYards: int | None
    kickoffsYardsAverage: float | None
    kickoffsYardsLongest: int | None
    kneels: int | None
    kneelsYards: int | None
    largestLead: int | None
    losses: int | None
    lossesYards: int | None
    offenseYards: int | None
    passesAttempted: int | None
    passesAttemptedYardsAverage: float | None
    passesCompleted: int | None
    passesIntercepted: int | None
    passesRating: float | None
    passesSacked: int | None
    passesSackedFirstDown: int | None
    passesSackedLostYards: int | None
    passesSackedSecondDown: int | None
    passesSackedThirdDown: int | None
    passesSucceededPercentage: float | None
    passesSucceededThirtyPlusYards: int | None
    passesSucceededYardsAverage: float | None
    passesSucceededYardsLongest: int | None
    passesTouchdowns: int | None
    passesYards: int | None
    penalties: int | None
    penaltiesDeclined: int | None
    penaltiesYards: int | None
    playYardsAverage: float | None
    plays: int | None
    pointsAllowed: int | None
    pointsAllowedFirstQuarter: int | None
    pointsAllowedFourthQuarter: int | None
    pointsAllowedOvertime: int | None
    pointsAllowedSecondQuarter: int | None
    pointsAllowedThirdQuarter: int | None
    pointsScored: int | None
    pointsScoredFirstQuarter: int | None
    pointsScoredFourthQuarter: int | None
    pointsScoredSecondQuarter: int | None
    pointsScoredThirdQuarter: int | None
    pointsScoredOvertime: int | None
    puntingInsideTen: int | None
    puntingInsideTwenty: int | None
    puntingKickerReturnsYards: int | None
    puntingReturnsYards: int | None
    puntingReturnsYardsAverage: float | None
    puntingReturnsYardsLongest: int | None
    puntingYards: int | None
    puntingYardsGrossAverage: float | None
    puntingYardsLongest: int | None
    puntingYardsNet: int | None
    puntingYardsNetAverage: float | None
    punts: int | None
    puntsBlocked: int | None
    puntsReturns: int | None
    receptions: int | None
    receptionsSecondDownForFirstDown: int | None
    receptionsThirtyPlusYards: int | None
    receptionsYards: int | None
    receptionsYardsAverage: float | None
    receptionsYardsLongest: int | None
    redZoneAppearances: int | None
    redZoneTouchdowns: int | None
    returnsYards: int | None
    rushes: int | None
    rushesAttemptedInsideTwenty: int | None
    rushesSucceededInsideTwenty: int | None
    rushesTenPlusYards: int | None
    rushesTouchdowns: int | None
    rushesTwentyPlusYards: int | None
    rushesYards: int | None
    rushingTacklesForLoss: int | None
    rushingTacklesForLossYards: int | None
    rushingYardsAverage: float | None
    rushingYardsLongest: int | None
    safeties: int | None
    sacks: int | None
    sacksForLossYards: int | None
    sacksYards: int | None
    secondDownsAttempted: int | None
    secondDownsConversions: int | None
    secondDownsConversionsPercentage: float | None
    secondDownsFourToSixYardsAttempted: int | None
    secondDownsFourToSixYardsConversions: int | None
    secondDownsFourToSixYardsConversionsPercentage: float | None
    secondDownsOneToThreeYardsAttempted: int | None
    secondDownsOneToThreeYardsConversions: int | None
    secondDownsOneToThreeYardsConversionsPercentage: float | None
    secondDownsSevenPlusYardsAttempted: int | None
    secondDownsSevenPlusYardsConversions: int | None
    secondDownsSevenPlusYardsConversionsPercentage: float | None
    secondDownsYards: int | None
    secondDownsYardsAverage: float | None
    singles: int | None
    singlesFieldGoals: int | None
    singlesKickoffs: int | None
    singlesPunts: int | None
    tackles: int | None
    tacklesForLoss: int | None
    tacklesForLossYards: int | None
    tacklesSolo: int | None
    tacklesSpecialTeam: int | None
    thirdDownAttempts: int | None
    thirdDownConversions: int | None
    thirdDownsConversionsPercentage: float | None
    thirdDownsYards: int | None
    thirdDownsYardsAverage: float | None
    timeOfPossession: str | None
    timeOfPossessionSeconds: int | None
    touchdowns: int | None
    touchdownsFieldGoalsReturns: int | None
    touchdownsFumblesOwnRecovery: int | None
    touchdownsFumblesReturn: int | None
    touchdownsInterceptionsReturns: int | None
    touchdownsInterceptionsReturnsYardsLongest: int | None
    touchdownsKickoffsOwnRecovery: int | None
    touchdownsKickoffsReturns: int | None
    touchdownsKickoffsReturnsYardsLongest: int | None
    touchdownsPassesYardsLongest: int | None
    touchdownsPuntingOwnRecovery: int | None
    touchdownsPuntingReturns: int | None
    touchdownsPuntingReturnsYardsLongest: int | None
    touchdownsReceptions: int | None
    touchdownsReceptionsYardsLongest: int | None
    touchdownsReturns: int | None
    touchdownsRushing: int | None
    touchdownsRushingYardsLongest: int | None
    turnovers: int | None
    turnoversOnDowns: int | None
    twoPointConversionsDefense: int | None
    twoPointDefensiveConversionsAttempted: int | None
    twoPointDefensiveConversionsSucceeded: int | None
    twoPointPassAttempted: int | None
    twoPointPassSucceeded: int | None
    twoPointReceptionAttempted: int | None
    twoPointReceptionSucceeded: int | None
    twoPointRushAttempted: int | None
    twoPointRushSucceeded: int | None
    yardsAfterCatch: int


class SeasonTeamStats(BaseTeamStats, total=False):
    """Team statistics for an entire season"""

    season: Required[int]
    season_id: Required[int]
    team_id: Required[int]
    team_abbreviation: str
    opponent_team_abbreviation: str
    opponent_team_id: int


class FixtureTeamStats(BaseTeamStats, total=False):
    """Team statistics for a specific game"""

    driveGoalToGoSuccessful: int
    extraPointsBlocked: int
    fieldGoalsBlocked: int


class FixtureTeamStatsWrapper(TypedDict, total=False):
    """Wrapper containing game context and team statistics"""

    fixture_id: Required[int]
    genius_id: int
    season: int
    season_id: Required[int]
    week: int
    start_at: str
    stats: FixtureTeamStats


class TeamStats(TypedDict, total=False):
    """Team statistics"""

    ID: Required[int]
    abbreviation: str
    last_game_id: int | None
    name: str
    region_label: str
    team_id: Required[int]
    seasons: list[SeasonTeamStats]
    fixtures: NotRequired[list[FixtureTeamStatsWrapper]]
    metadata: Metadata


class BasePlayerStats(TypedDict, total=False):
    """Base class for all player statistical data"""

    completionPct: float | None
    efficiencyRating: float | None
    fieldGoalsMissedReturns: int | None
    fieldGoalsMissedReturnsYards: int | None
    fumbles: int | None
    fumblesForced: int | None
    fumblesLost: int | None
    fumblesRecoveries: int | None
    fumblesRecoveriesOwn: int | None
    fumblesRecoveriesOwnYards: int | None
    gamesPlayed: int | None
    gamesPlayedGenius: int | None
    interceptions: int | None
    kickoffs: int | None
    kickoffsInsideEndZone: int | None
    kickoffsInsideTwenty: int | None
    kickoffsKickerReturnsYards: int | None
    kickoffsOutOfBounds: int | None
    kickoffsReturns: int | None
    kickoffsReturnsYards: int | None
    kickoffsReturnsYardsLongest: int | None
    kickoffsYards: int | None
    kickoffsYardsAverage: int | None
    kickoffsYardsLongest: int | None
    kneels: int | None
    kneelsYards: int | None
    losses: int | None
    lossesOther: int | None
    lossesYards: int | None
    passesAttempted: int | None
    passesAttemptedYardsAverage: float | None
    passesDefended: int | None
    passesIntercepted: int | None
    passesInterceptedPercentage: float | None
    passesRating: float | None
    passesSacked: int | None
    passesSackedFirstDown: int | None
    passesSackedLostYards: int | None
    passesSackedSecondDown: int | None
    passesSackedThirdDown: int | None
    passesSucceeded: int | None
    passesSucceededPercentage: float | None
    passesSucceededThirtyPlusYards: int | None
    passesSucceededYards: int | None
    passesSucceededYardsAverage: float | None
    passesSucceededYardsLongest: int | None
    passesTargetedAt: int | None
    penaltiesChargedDefense: int | None
    penaltiesChargedOffense: int | None
    points: int | None
    pointsScored: int | None
    pointsScoredFirstQuarter: int | None
    pointsScoredFourthQuarter: int | None
    pointsScoredSecondQuarter: int | None
    pointsScoredThirdQuarter: int | None
    puntingInsideTen: int | None
    puntingInsideTwenty: int | None
    puntingKickerReturnsYards: int | None
    puntingReturnsYards: int | None
    puntingReturnsYardsLongest: int | None
    puntingYards: int | None
    puntingYardsGrossAverage: float | None
    puntingYardsLongest: int | None
    puntingYardsNet: int | float | None
    puntingYardsNetAverage: float | None
    punts: int | None
    puntsReturns: int | None
    receptions: int | None
    receptionsYards: int | None
    receptionsYardsAverage: float | None
    receptionsYardsLongest: int | None
    rushes: int | None
    rushesTenPlusYards: int | None
    rushesTwentyPlusYards: int | None
    rushingYards: int | None
    rushingYardsAverage: float | None
    rushingYardsLongest: int | None
    sacks: int | None
    singles: int | None
    singlesKickoffs: int | None
    singlesPunts: int | None
    tackles: int | None
    tacklesForLoss: int | None
    tacklesSolo: int | None
    tacklesSpecialTeam: int | None
    tdIntRatio: float | None
    touchdowns: int | None
    touchdownsInterceptionsReturns: int | None
    touchdownsPasses: int | None
    touchdownsPassesYardsLongest: int | None
    touchdownsReceptions: int | None
    touchdownsReceptionsYardsLongest: int | None
    touchdownsRushing: int | None
    touchdownsRushingYardsLongest: int | None
    twoPointPassAttempted: int | None
    twoPointPassSucceeded: int | None
    yardsAfterCatch: int | None
    yardsPerAttempt: float | None


class SeasonPlayerStats(BasePlayerStats):
    """Player statistics for an entire season"""

    hasParticipated: int
    opponent_team_abbreviation: str
    opponent_team_id: int
    season: int
    season_id: int
    team_abbreviation: str
    team_id: int
    wasStarter: int


class FixturePlayerStats(BasePlayerStats):
    """Player statistics for a specific game"""

    hasParticipated: bool
    wasStarter: bool


class FixturePlayerStatsWrapper(TypedDict, total=False):
    """Wrapper containing game context and player statistics"""

    fixture_id: Required[int]
    genius_id: int
    season: int
    season_id: Required[int]
    week: int
    start_at: str
    stats: FixturePlayerStats
    team_id: Required[int]
    team_abbreviation: str
    opponent_team_id: Required[int]
    opponent_team_abbreviation: str


class PlayerStats(TypedDict, total=False):
    """Player statistics"""

    ID: Required[int]
    seasons: list[SeasonPlayerStats]
    fixtures: list[FixturePlayerStatsWrapper]
    player_id: Required[int]
    photo_url: str
    firstname: str
    lastname: str
    team_id: int | None
    team: str | None
    position: str | None
    # Not sent by get_player_pims
    rosterplayer_id: int
    metadata: Metadata


class ErrorResponse(TypedDict):
    """API error response structure"""

    error: str
    message: str
    status_code: int


class StandingsStats(TypedDict):
    """Individual team standings row (from echo.pims.cfl.ca/api/standings)"""

    division_id: int
    division_name: str
    place: int
    place_override: int
    team_id: int
    abbreviation: str
    games_played: int
    wins: int
    losses: int
    ties: int
    points: int
    winning_percentage: float
    points_for: int
    points_against: int
    home_wins: int
    home_losses: int
    home_ties: int
    away_wins: int
    away_losses: int
    away_ties: int
    division_wins: int
    division_losses: int
    division_ties: int
    season: int


class Standings(TypedDict):
    """Season standings, split by division plus a combined ``unified`` table"""

    week: int
    east: list[StandingsStats]
    west: list[StandingsStats]
    unified: list[StandingsStats]


class LeaderEntry(TypedDict):
    """A single player's entry in a league-leaders category"""

    statValue: int | float
    player_id: int
    firstname: str
    lastname: str
    position: str
    team_id: int
    image_url: str


class LeaderCategory(TypedDict):
    """One stat category and its ranked list of player leaders"""

    category: str
    leaders: list[LeaderEntry]


class LeagueLeaders(TypedDict):
    """League leaders grouped by squad (from api.stats.cfl.ca/stats/leaders)"""

    availableSeasons: list[int]
    offence: list[LeaderCategory]
    defence: list[LeaderCategory]
    special_teams: list[LeaderCategory]
