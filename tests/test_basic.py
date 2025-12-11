"""
Basic tests for LinguaCLI
"""
import pytest
from linguacli import __version__


def test_version():
    """Test that version is defined"""
    assert __version__ == "0.1.0"


def test_imports():
    """Test that main modules can be imported"""
    from linguacli import cli
    from linguacli import tutor
    from linguacli import conversation
    from linguacli import exercises
    from linguacli import progress

    assert cli is not None
    assert tutor is not None
    assert conversation is not None
    assert exercises is not None
    assert progress is not None


# Placeholder for future tests
class TestLanguageTutor:
    """Tests for LanguageTutor class"""

    def test_tutor_initialization(self):
        """Test tutor can be initialized"""
        # This test requires API key setup
        # Will be implemented when testing infrastructure is ready
        pass


class TestProgressTracker:
    """Tests for ProgressTracker class"""

    def test_database_creation(self):
        """Test database can be created"""
        # Will be implemented with test database setup
        pass


class TestCLI:
    """Tests for CLI commands"""

    def test_cli_help(self):
        """Test CLI help command works"""
        # Will be implemented with Click testing utilities
        pass
