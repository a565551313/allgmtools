import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_discord_colors_defined():
    from ui.theme import DiscordTheme
    assert hasattr(DiscordTheme, 'BACKGROUND_PRIMARY')
    assert DiscordTheme.BACKGROUND_PRIMARY == "#2f3136"
    assert DiscordTheme.ACCENT == "#5865F2"
