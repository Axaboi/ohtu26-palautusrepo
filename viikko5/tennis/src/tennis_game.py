from enum import Enum


class Player(Enum):
    PLAYER_1 = "player1"
    PLAYER_2 = "player2"


class PointScore(Enum):
    LOVE = 0
    FIFTEEN = 1
    THIRTY = 2
    FORTY = 3

    @property
    def label(self):
        return self.name.title()


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == Player.PLAYER_1.value:
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self._get_tied_score()
        if self.player1_score >= 4 or self.player2_score >= 4:
            return self._get_advantage_or_winner_score()
        return self._get_regular_score()

    def _get_tied_score(self):
        if self.player1_score == 0:
            return "Love-All"
        if self.player1_score == 1:
            return "Fifteen-All"
        if self.player1_score == 2:
            return "Thirty-All"
        return "Deuce"

    def _get_advantage_or_winner_score(self):
        score_difference = self.player1_score - self.player2_score
        if score_difference == 1:
            return "Advantage player1"
        if score_difference == -1:
            return "Advantage player2"
        if score_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def _get_regular_score(self):
        return (
            f"{self._point_score_name(self.player1_score)}-"
            f"{self._point_score_name(self.player2_score)}"
        )

    @staticmethod
    def _point_score_name(score):
        return PointScore(score).label
