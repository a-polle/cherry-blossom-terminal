import fcntl
import os
import pty
import select
import struct
import subprocess
import sys
import termios
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMANDS = [("cherry_blossom.py",), ("themes.py", "snow"), ("themes.py", "words")]


class Terminal(unittest.TestCase):
    def test_no_output_on_pipe(self):
        for cmd in COMMANDS:
            with self.subTest(cmd=cmd):
                result = subprocess.run([sys.executable, *cmd], input=b"", capture_output=True,
                                        cwd=HERE, timeout=5, check=True)
                self.assertEqual((result.stdout, result.stderr), (b"", b""))

    def test_key_restores_terminal(self):
        for cmd in COMMANDS:
            with self.subTest(cmd=cmd):
                self.exercise(cmd)

    def exercise(self, cmd):
        master, slave = pty.openpty()
        self.addCleanup(os.close, master)
        self.addCleanup(os.close, slave)
        fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 24, 90, 0, 0))
        before = termios.tcgetattr(slave)
        proc = subprocess.Popen([sys.executable, *cmd], cwd=HERE, stdin=slave,
                                stdout=slave, stderr=slave)
        try:
            output = b""
            deadline = time.monotonic() + 5
            while b"\033[?25l" not in output and time.monotonic() < deadline:
                if select.select([master], [], [], 0.1)[0]:
                    output += os.read(master, 8192)
            self.assertIn(b"\033[?25l", output)
            os.write(master, b"q")
            self.assertEqual(proc.wait(timeout=3), 0)
            while select.select([master], [], [], 0)[0]:
                output += os.read(master, 8192)
            self.assertIn(b"\033[?25h", output)
            self.assertNotIn(b"Error:", output)
            self.assertEqual(before, termios.tcgetattr(slave))
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()


if __name__ == "__main__":
    unittest.main()
