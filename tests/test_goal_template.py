import tempfile
import unittest
from pathlib import Path

from loop.supervise import apply_goal_template

TEMPLATE = """1. Run /jira.
2. [Review] Run /pr-ready-check.
[Deploy, off] Deploying is allowed.
{instructions}
"""


class GoalTemplateSteps(unittest.TestCase):
    def setUp(self):
        self.path = Path(tempfile.mkdtemp()) / 'goal-template.md'
        self.path.write_text(TEMPLATE)

    def test_optional_steps_follow_their_defaults(self):
        self.assertEqual(apply_goal_template('Fix it', self.path),
                         '1. Run /jira.\n2. Run /pr-ready-check.\nFix it\n')

    def test_toggles_override_defaults(self):
        out = apply_goal_template('Fix it', self.path, {'Review': False, 'Deploy': True})
        self.assertEqual(out, '1. Run /jira.\nDeploying is allowed.\nFix it\n')


if __name__ == '__main__':
    unittest.main()
