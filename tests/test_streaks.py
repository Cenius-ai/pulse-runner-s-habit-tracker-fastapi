"""Unit tests for streak calculation utilities."""

from datetime import date, timedelta
from utils.streaks import current_streak, longest_streak, weekly_distance


def _dates(*offsets: int) -> list[date]:
    """Helper: convert day-offsets-from-today into date objects."""
    today = date.today()
    return [today - timedelta(days=d) for d in offsets]


class TestCurrentStreak:
    def test_empty_returns_zero(self):
        assert current_streak([]) == 0

    def test_single_day_today(self):
        # today's offset = 0
        assert current_streak(_dates(0)) == 1

    def test_single_day_yesterday(self):
        assert current_streak(_dates(1)) == 1

    def test_single_day_two_days_ago(self):
        # Gap: latest is 2 days old → streak broken
        assert current_streak(_dates(2)) == 0

    def test_consecutive_from_today(self):
        assert current_streak(_dates(0, 1, 2, 3)) == 4

    def test_consecutive_ending_yesterday(self):
        assert current_streak(_dates(1, 2, 3, 4)) == 4

    def test_gap_breaks_streak(self):
        # Today(0), Yesterday(1), gap, 3, 4
        assert current_streak(_dates(0, 1, 3, 4)) == 2

    def test_no_today_no_yesterday(self):
        assert current_streak(_dates(3, 4, 5, 6)) == 0


class TestLongestStreak:
    def test_empty_returns_zero(self):
        assert longest_streak([]) == 0

    def test_single_date(self):
        assert longest_streak(_dates(5)) == 1

    def test_all_consecutive(self):
        assert longest_streak(_dates(0, 1, 2, 3, 4, 5)) == 6

    def test_multiple_gaps(self):
        # Run of 4, gap, run of 3, gap, run of 5 → longest = 5
        dates_list = _dates(0, 1, 2, 3, 5, 6, 7, 10, 11, 12, 13, 14)
        assert longest_streak(dates_list) == 5

    def test_two_separate_runs(self):
        dates_list = _dates(0, 1, 2, 5, 6, 7, 8)
        assert longest_streak(dates_list) == 4


class TestWeeklyDistance:
    def test_empty(self):
        assert weekly_distance([]) == 0.0

    def test_this_week_only(self):
        today = date.today()
        monday = today - timedelta(days=today.weekday())
        data = [(monday, 5.0), (monday + timedelta(days=1), 3.5), (monday + timedelta(days=2), 7.0)]
        assert weekly_distance(data) == 15.5

    def test_mixed_weeks(self):
        today = date.today()
        monday = today - timedelta(days=today.weekday())
        last_week = monday - timedelta(days=7)
        data = [(last_week, 10.0), (monday, 5.0), (today, 3.0)]
        assert weekly_distance(data) == 8.0
