from unittest import TestCase
from unittest.mock import Mock
from click.testing import CliRunner
from habits.__main__ import CRON_TZ, status


class StatusTest(TestCase):
    def test_aliases(self) -> None:
        user = {
            "needsCron": False,
            "lastCron": "2024-07-19T12:00:00+00:00",
            "tasksOrder": {"habits": [], "dailys": [], "rewards": ["a", "b", "c"]},
        }
        tasks = [
            {"id": "a", "type": "reward", "text": "Book", "value": 5},
            {"id": "b", "type": "reward", "text": "Tea", "value": 2},
            {"id": "c", "type": "reward", "text": "Movie", "value": 8},
        ]
        hb = Mock(aliases={"film": "c", "read": "a", "watch": "c"}, cron_tz=CRON_TZ)
        hb.get.side_effect = [
            {"data": user},
            {"data": tasks},
        ] * 2
        runner = CliRunner()
        result = runner.invoke(status, obj=hb)
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(
            result.output.split("REWARDS\n")[1].splitlines(),
            ["$5 Book (read)", "$8 Movie (film, watch)", ""],
        )
        result = runner.invoke(status, ["--all"], obj=hb)
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(
            result.output.split("REWARDS\n")[1].splitlines(),
            ["$5 Book (read)", "$2 Tea", "$8 Movie (film, watch)", ""],
        )
