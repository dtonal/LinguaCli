"""
Progress tracking and database management
"""
import os
from datetime import datetime
from typing import List, Dict, Optional
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from rich.console import Console
from rich.table import Table

console = Console()
Base = declarative_base()


class Session(Base):
    """Database model for practice sessions"""
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True)
    language = Column(String, nullable=False)
    mode = Column(String, nullable=False)  # conversation, vocabulary, grammar, scenario
    level = Column(String, nullable=False)
    duration_minutes = Column(Integer)
    message_count = Column(Integer, default=0)
    score = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.now)


class VocabularyItem(Base):
    """Database model for learned vocabulary"""
    __tablename__ = "vocabulary"

    id = Column(Integer, primary_key=True)
    language = Column(String, nullable=False)
    word = Column(String, nullable=False)
    translation = Column(String, nullable=False)
    topic = Column(String, nullable=True)
    times_practiced = Column(Integer, default=0)
    last_practiced = Column(DateTime, nullable=True)
    mastery_level = Column(Float, default=0.0)  # 0.0 to 1.0
    created_at = Column(DateTime, default=datetime.now)


class ProgressTracker:
    """
    Manages progress tracking and database operations
    """

    def __init__(self, db_url: Optional[str] = None):
        """
        Initialize progress tracker

        Args:
            db_url: Database URL (defaults to SQLite in current directory)
        """
        if db_url is None:
            db_url = os.getenv("DATABASE_URL", "sqlite:///linguacli.db")

        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        self.SessionLocal = sessionmaker(bind=self.engine)

    def log_session(
        self,
        language: str,
        mode: str,
        level: str,
        duration_minutes: int,
        message_count: int = 0,
        score: Optional[float] = None
    ) -> int:
        """
        Log a practice session

        Args:
            language: Target language
            mode: Practice mode
            level: Proficiency level
            duration_minutes: Session duration
            message_count: Number of messages/interactions
            score: Optional score (0.0 to 1.0)

        Returns:
            Session ID
        """
        db = self.SessionLocal()
        try:
            session = Session(
                language=language,
                mode=mode,
                level=level,
                duration_minutes=duration_minutes,
                message_count=message_count,
                score=score
            )
            db.add(session)
            db.commit()
            db.refresh(session)
            return session.id
        finally:
            db.close()

    def add_vocabulary(
        self,
        language: str,
        word: str,
        translation: str,
        topic: Optional[str] = None
    ) -> int:
        """
        Add a vocabulary item

        Args:
            language: Target language
            word: The word in target language
            translation: English translation
            topic: Optional topic category

        Returns:
            Vocabulary item ID
        """
        db = self.SessionLocal()
        try:
            vocab = VocabularyItem(
                language=language,
                word=word,
                translation=translation,
                topic=topic
            )
            db.add(vocab)
            db.commit()
            db.refresh(vocab)
            return vocab.id
        finally:
            db.close()

    def update_vocabulary_practice(self, vocab_id: int, correct: bool):
        """
        Update vocabulary practice stats

        Args:
            vocab_id: Vocabulary item ID
            correct: Whether the answer was correct
        """
        db = self.SessionLocal()
        try:
            vocab = db.query(VocabularyItem).filter(VocabularyItem.id == vocab_id).first()
            if vocab:
                vocab.times_practiced += 1
                vocab.last_practiced = datetime.now()

                # Update mastery level (simple algorithm)
                if correct:
                    vocab.mastery_level = min(1.0, vocab.mastery_level + 0.1)
                else:
                    vocab.mastery_level = max(0.0, vocab.mastery_level - 0.05)

                db.commit()
        finally:
            db.close()

    def get_sessions(
        self,
        language: Optional[str] = None,
        limit: int = 10
    ) -> List[Dict]:
        """
        Get recent practice sessions

        Args:
            language: Filter by language
            limit: Maximum number of sessions to return

        Returns:
            List of session dictionaries
        """
        db = self.SessionLocal()
        try:
            query = db.query(Session)
            if language:
                query = query.filter(Session.language == language)

            sessions = query.order_by(Session.created_at.desc()).limit(limit).all()

            return [
                {
                    "id": s.id,
                    "language": s.language,
                    "mode": s.mode,
                    "level": s.level,
                    "duration": s.duration_minutes,
                    "messages": s.message_count,
                    "score": s.score,
                    "date": s.created_at
                }
                for s in sessions
            ]
        finally:
            db.close()

    def get_statistics(self, language: Optional[str] = None) -> Dict:
        """
        Get overall learning statistics

        Args:
            language: Filter by language

        Returns:
            Dictionary of statistics
        """
        db = self.SessionLocal()
        try:
            query = db.query(Session)
            if language:
                query = query.filter(Session.language == language)

            sessions = query.all()

            if not sessions:
                return {
                    "total_sessions": 0,
                    "total_minutes": 0,
                    "total_messages": 0,
                    "average_score": 0.0,
                    "languages": []
                }

            total_minutes = sum(s.duration_minutes or 0 for s in sessions)
            total_messages = sum(s.message_count or 0 for s in sessions)
            scores = [s.score for s in sessions if s.score is not None]
            average_score = sum(scores) / len(scores) if scores else 0.0

            # Get unique languages
            all_sessions = db.query(Session).all()
            languages = list(set(s.language for s in all_sessions))

            return {
                "total_sessions": len(sessions),
                "total_minutes": total_minutes,
                "total_messages": total_messages,
                "average_score": average_score,
                "languages": languages
            }
        finally:
            db.close()

    def display_progress(self, language: Optional[str] = None):
        """
        Display progress in a formatted table

        Args:
            language: Filter by language
        """
        stats = self.get_statistics(language)

        # Statistics panel
        console.print("\n[bold cyan]Your Learning Statistics[/bold cyan]\n")
        console.print(f"Total Sessions: {stats['total_sessions']}")
        console.print(f"Total Time: {stats['total_minutes']} minutes")
        console.print(f"Total Interactions: {stats['total_messages']}")
        if stats['average_score'] > 0:
            console.print(f"Average Score: {stats['average_score']:.1%}")
        console.print(f"Languages: {', '.join(stats['languages']) if stats['languages'] else 'None'}")

        # Recent sessions table
        sessions = self.get_sessions(language, limit=10)

        if sessions:
            console.print("\n[bold cyan]Recent Sessions[/bold cyan]\n")
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("Date", style="cyan")
            table.add_column("Language", style="green")
            table.add_column("Mode", style="yellow")
            table.add_column("Duration", justify="right")
            table.add_column("Score", justify="right")

            for session in sessions:
                date_str = session['date'].strftime("%Y-%m-%d %H:%M")
                duration_str = f"{session['duration']}m" if session['duration'] else "-"
                score_str = f"{session['score']:.1%}" if session['score'] else "-"

                table.add_row(
                    date_str,
                    session['language'],
                    session['mode'],
                    duration_str,
                    score_str
                )

            console.print(table)
        else:
            console.print("\n[yellow]No practice sessions yet. Start learning to see your progress![/yellow]")
