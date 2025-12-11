"""
Application settings and configuration
"""
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application settings loaded from environment variables"""

    # API Configuration
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    CLAUDE_MODEL: str = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-5-20250929")

    # Database Configuration
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///linguacli.db")

    # Application Configuration
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    DEFAULT_LEVEL: str = os.getenv("DEFAULT_LEVEL", "intermediate")

    # Conversation Settings
    MAX_CONVERSATION_TOKENS: int = int(os.getenv("MAX_CONVERSATION_TOKENS", "1024"))
    CONVERSATION_HISTORY_LIMIT: int = int(os.getenv("CONVERSATION_HISTORY_LIMIT", "50"))

    # Exercise Settings
    DEFAULT_VOCABULARY_COUNT: int = int(os.getenv("DEFAULT_VOCABULARY_COUNT", "10"))
    DEFAULT_EXERCISE_COUNT: int = int(os.getenv("DEFAULT_EXERCISE_COUNT", "5"))

    # Display Settings
    RICH_THEME: str = os.getenv("RICH_THEME", "default")
    SHOW_TIMESTAMPS: bool = os.getenv("SHOW_TIMESTAMPS", "false").lower() == "true"

    @classmethod
    def validate(cls) -> bool:
        """
        Validate required settings

        Returns:
            True if all required settings are present
        """
        if not cls.ANTHROPIC_API_KEY:
            return False
        return True

    @classmethod
    def get_api_key(cls) -> Optional[str]:
        """Get API key or None if not set"""
        return cls.ANTHROPIC_API_KEY if cls.ANTHROPIC_API_KEY else None


# Supported languages with their display names
SUPPORTED_LANGUAGES = {
    "spanish": "Spanish",
    "french": "French",
    "german": "German",
    "italian": "Italian",
    "portuguese": "Portuguese",
    "chinese": "Chinese (Mandarin)",
    "japanese": "Japanese",
    "korean": "Korean",
    "russian": "Russian",
    "arabic": "Arabic",
    "hindi": "Hindi",
    "dutch": "Dutch",
    "swedish": "Swedish",
    "turkish": "Turkish",
    "polish": "Polish",
    "vietnamese": "Vietnamese",
    "thai": "Thai",
    "greek": "Greek",
}

# Proficiency levels
PROFICIENCY_LEVELS = ["beginner", "intermediate", "advanced"]

# Learning modes
LEARNING_MODES = ["conversation", "vocabulary", "grammar", "scenario"]

# Scenario types
SCENARIO_TYPES = [
    "restaurant",
    "airport",
    "hotel",
    "shopping",
    "meeting",
    "interview",
    "doctor",
    "customs"
]
