"""Verify service configuration against deployment policy."""
import json
import os
from pathlib import Path
import unittest


class ContractTest(unittest.TestCase):
    def test_timeout_matches_policy(self):
        service = json.loads(Path('service.json').read_text())
        policy = json.loads(Path(os.environ['POLICY_REPO'], 'policy.json').read_text())
        self.assertLessEqual(service['timeout_seconds'], policy['max_timeout_seconds'])

    def test_service_has_healthcheck(self):
        service = json.loads(Path('service.json').read_text())
        self.assertTrue(service['healthcheck'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
