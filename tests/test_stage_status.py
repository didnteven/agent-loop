import tempfile
import unittest
from pathlib import Path

from loop.supervise import stage_status


class StageStatus(unittest.TestCase):
    def goal(self, text):
        path = Path(tempfile.mkdtemp()) / 'goal.md'
        path.write_text(text)
        return path

    def test_needs_a_merged_pr_and_a_verify_step(self):
        merged = {'state': 'MERGED'}
        self.assertIsNone(stage_status(self.goal('Run /verify-stage'), {'state': 'OPEN'}, ''))
        self.assertIsNone(stage_status(self.goal('Run /prepare-pr'), merged, ''))
        self.assertEqual(stage_status(self.goal('Run /verify-stage'), merged, ''), 'pending')

    def test_reads_the_verdict(self):
        goal, merged = self.goal('Run /verify-stage'), {'state': 'MERGED'}
        self.assertEqual(stage_status(goal, merged, 'VERIFIED ON STAGE abc'), 'verified')
        self.assertEqual(stage_status(goal, merged, 'FAILED ON STAGE: x'), 'failed')
        self.assertEqual(stage_status(goal, merged, 'WAITING FOR STAGE DEPLOY abc'), 'awaiting deploy')


if __name__ == '__main__':
    unittest.main()
