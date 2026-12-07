"""Exercise the plugin's stdio entry point with an isolated Mixar installation."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
WINDOWS = os.name == "nt"
FEATURE = "claude_scene_tools_v1"


class LauncherTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="Mixar QA ")
        self.addCleanup(self.tmp.cleanup)
        home = Path(self.tmp.name)
        self.connector = home / ".mixar" / "connector"
        self.connector.mkdir(parents=True)
        self.env = dict(os.environ, HOME=str(home), USERPROFILE=str(home),
                        MIXAR_MCP_LAUNCHER=str(home / "unused"),
                        MIXAR_MCP_DISCOVERY_DIR=str(home / "other"),
                        MIXAR_MCP_HIDE_MEDIA_GENERATION="0")
        self.launcher = self.connector / ("mixar-mcp.cmd" if WINDOWS else "mixar-mcp")
        if WINDOWS:
            self.launcher.write_bytes(
                b'@echo off\r\necho %MIXAR_MCP_HIDE_MEDIA_GENERATION%/%MIXAR_MCP_DISCOVERY_DIR%/%*\r\nexit /b 37\r\n')
        else:
            self.launcher.write_text(
                '#!/bin/sh\nprintf "%s/%s/%s\\n" "$MIXAR_MCP_HIDE_MEDIA_GENERATION" "$MIXAR_MCP_DISCOVERY_DIR" "$*"\nexit 37\n')
            self.launcher.chmod(0o700)
        self.record = self.connector / "installation.json"
        self.record.write_text(json.dumps({"version": 1, "features": [FEATURE]}))

    def run_plugin(self):
        config = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]["mixar"]
        entry = Path(config["command"].replace("${CLAUDE_PLUGIN_ROOT}", str(ROOT)))
        command = [str(entry), *config["args"], "unexpected-argument"]
        if WINDOWS:
            command = [str(Path(os.environ["SystemRoot"]) / "System32" / "cmd.exe"),
                       "/d", "/c", str(entry.with_suffix(".cmd")), *command[1:]]
        return subprocess.run(command, env=self.env, capture_output=True, text=True, timeout=10)

    def assert_refused(self, message):
        result = self.run_plugin()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn(message, result.stderr)

    def test_fixed_install_and_restrictions(self):
        result = self.run_plugin()
        self.assertEqual(result.returncode, 37, result.stderr)
        self.assertEqual(result.stdout.strip(), "1//--claude-scene-tools")
        self.assertEqual(result.stderr, "")

    def test_missing_launcher(self):
        self.launcher.unlink()
        self.assert_refused("Connect MCP")

    def test_missing_home(self):
        self.env.pop("USERPROFILE" if WINDOWS else "HOME")
        self.assert_refused("is not set")

    def test_missing_record(self):
        self.record.unlink()
        self.assert_refused("reconnect")

    def test_similarly_named_capability(self):
        self.record.write_text(json.dumps({"version": 1, "features": [FEATURE + "_preview"]}))
        self.assert_refused("reconnect")

    def test_unsupported_install(self):
        self.record.write_text(json.dumps({"version": 1, "features": ["hide_media_generation"]}))
        self.assert_refused("reconnect")


if __name__ == "__main__":
    unittest.main()
