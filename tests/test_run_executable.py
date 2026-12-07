"""Tests for launching manually added desktop files."""

import unittest

from tests.support import TMP

from cartridges.utils.run_executable import desktop_launch_command  # noqa: E402


class DesktopLaunchTests(unittest.TestCase):
    def test_desktop_path_with_spaces_uses_gio_launch(self):
        desktop_file = TMP / "Gran Turismo 4 SPEC II.desktop"
        self.assertEqual(
            desktop_launch_command(f"'{desktop_file}'"),
            f"gio launch '{desktop_file}'",
        )

    def test_other_commands_are_unchanged(self):
        self.assertEqual(
            desktop_launch_command("mangohud '/games/Gran Turismo 4'"),
            "mangohud '/games/Gran Turismo 4'",
        )

    def test_desktop_path_with_arguments_is_unchanged(self):
        self.assertEqual(
            desktop_launch_command("'/games/game.desktop' --extra"),
            "'/games/game.desktop' --extra",
        )
