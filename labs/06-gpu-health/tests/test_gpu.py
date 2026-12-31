import unittest
from unittest.mock import patch
import subprocess
from gpu_health import inspect, main
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO

class GPU(unittest.TestCase):
    def test_healthy(self): self.assertEqual(inspect('0,u,g,60,10,100,20')[0]['alerts'], [])
    def test_hot(self): self.assertEqual(inspect('0,u,g,85,10,100,20')[0]['alerts'], ['high_temperature'])
    def test_memory(self): self.assertEqual(inspect('0,u,g,60,90,100,20')[0]['alerts'], ['high_memory'])
    def test_empty(self):
        with self.assertRaises(ValueError): inspect('')
    def test_zero_total(self):
        with self.assertRaises(ValueError): inspect('0,u,g,60,0,0,20')
    def test_nan(self):
        with self.assertRaises(ValueError): inspect('0,u,g,nan,0,100,20')
    def test_duplicate(self):
        with self.assertRaises(ValueError): inspect('0,u,g,60,0,100,20\n1,u,g,60,0,100,20')
    def test_incident_cli(self):
        with redirect_stdout(StringIO()): self.assertEqual(main(['--file','fixtures/incident.csv']),1)
    @patch('gpu_health.subprocess.run', side_effect=subprocess.TimeoutExpired('nvidia-smi',10))
    def test_timeout(self, run):
        with redirect_stderr(StringIO()): self.assertEqual(main([]),2)
    @patch('gpu_health.subprocess.run')
    def test_live_mock(self, run):
        run.return_value.stdout='0,u,g,60,0,100,20'
        with redirect_stdout(StringIO()): self.assertEqual(main([]),0)
        self.assertTrue(run.call_args.kwargs['check'])

    def test_large_finite_memory_ratio(self):
        device = inspect('0,u,g,60,1e308,1e308,20')[0]
        self.assertEqual(device['memory_percent'], 100.0)
        self.assertEqual(device['alerts'], ['high_memory'])
