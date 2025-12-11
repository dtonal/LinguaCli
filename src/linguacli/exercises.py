"""
Exercise generators for vocabulary, grammar, and other practice modes
"""
from typing import List, Dict, Optional
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown

from linguacli.tutor import LanguageTutor

console = Console()


class ExerciseSession:
    """
    Base class for exercise sessions
    """

    def __init__(self, language: str, level: str = "intermediate"):
        self.language = language
        self.level = level
        self.tutor = LanguageTutor(language, level)
        self.score = 0
        self.total_questions = 0

    def show_results(self):
        """Display final results"""
        if self.total_questions > 0:
            percentage = (self.score / self.total_questions) * 100
            console.print(Panel.fit(
                f"[bold green]Exercise Complete![/bold green]\n\n"
                f"Score: {self.score}/{self.total_questions} ({percentage:.1f}%)\n"
                f"Great practice!",
                title="Results"
            ))
        else:
            console.print("[yellow]No exercises completed[/yellow]")


class VocabularyExercise(ExerciseSession):
    """
    Vocabulary practice exercises
    """

    def __init__(
        self,
        language: str,
        level: str = "intermediate",
        topic: Optional[str] = None,
        count: int = 10
    ):
        super().__init__(language, level)
        self.topic = topic
        self.count = count

    def start(self):
        """Start vocabulary practice"""
        console.print(Panel.fit(
            f"[bold cyan]Vocabulary Practice[/bold cyan]\n"
            f"Language: {self.language}\n"
            f"Topic: {self.topic or 'General'}\n"
            f"Items: {self.count}",
            title="Get Ready!"
        ))

        # Generate vocabulary list
        topic_str = f" related to {self.topic}" if self.topic else ""
        prompt = f"""Generate {self.count} useful {self.language} vocabulary words{topic_str}
for a {self.level} learner.

For each word, provide:
1. The word in {self.language}
2. The English translation
3. An example sentence in {self.language}
4. The sentence translation

Format it clearly and make it engaging."""

        vocab_list = self.tutor.send_message(prompt, mode="vocabulary")

        if vocab_list:
            console.print("\n[bold cyan]Vocabulary List:[/bold cyan]")
            console.print(Markdown(vocab_list))
            console.print()

            # Ask if they want to practice
            if Prompt.ask("Ready to practice?", choices=["yes", "no"], default="yes") == "yes":
                self._practice_quiz()

    def _practice_quiz(self):
        """Interactive vocabulary quiz"""
        console.print("\n[bold yellow]Quiz Mode![/bold yellow]")
        console.print("Type '/skip' to skip a question, '/quit' to exit\n")

        quiz_prompt = f"""Create {min(5, self.count)} quiz questions based on the vocabulary
we just learned. Mix up the question types:
- Translate from {self.language} to English
- Translate from English to {self.language}
- Fill in the blank
- Multiple choice

Present ONE question at a time, numbered. After I answer, tell me if I'm correct
and provide the right answer if I'm wrong."""

        self.tutor.send_message(quiz_prompt, mode="vocabulary")

        # This is a placeholder - full implementation would be interactive
        console.print("[yellow]Interactive quiz mode will be fully implemented soon![/yellow]")


class GrammarExercise(ExerciseSession):
    """
    Grammar practice exercises
    """

    def __init__(
        self,
        language: str,
        level: str = "intermediate",
        topic: Optional[str] = None
    ):
        super().__init__(language, level)
        self.topic = topic

    def start(self):
        """Start grammar practice"""
        console.print(Panel.fit(
            f"[bold cyan]Grammar Practice[/bold cyan]\n"
            f"Language: {self.language}\n"
            f"Topic: {self.topic or 'Mixed'}",
            title="Get Ready!"
        ))

        # Get grammar explanation
        if self.topic:
            prompt = f"""Explain the grammar topic '{self.topic}' in {self.language}
for a {self.level} learner.

Include:
1. Clear explanation of the rule
2. Common patterns and structures
3. 3-4 example sentences
4. Common mistakes to avoid

Be clear and concise."""
        else:
            prompt = f"""Choose an important grammar topic for {self.language} at the
{self.level} level and explain it thoroughly with examples."""

        explanation = self.tutor.send_message(prompt, mode="grammar")

        if explanation:
            console.print("\n[bold cyan]Grammar Lesson:[/bold cyan]")
            console.print(Markdown(explanation))
            console.print()

            # Offer practice exercises
            if Prompt.ask("Practice with exercises?", choices=["yes", "no"], default="yes") == "yes":
                self._practice_exercises()

    def _practice_exercises(self):
        """Grammar practice exercises"""
        console.print("\n[bold yellow]Practice Exercises![/bold yellow]\n")

        exercise_prompt = """Create 5 practice exercises for the grammar we just covered.
Include different types:
- Sentence completion
- Error correction
- Sentence transformation
- Translation

Present them clearly with numbered questions."""

        exercises = self.tutor.send_message(exercise_prompt, mode="grammar")

        if exercises:
            console.print(Markdown(exercises))
            console.print("\n[yellow]Full interactive exercise mode coming soon![/yellow]")


class ScenarioExercise(ExerciseSession):
    """
    Real-world scenario role-playing
    """

    def __init__(
        self,
        language: str,
        level: str = "intermediate",
        scenario_type: Optional[str] = None
    ):
        super().__init__(language, level)
        self.scenario_type = scenario_type

    def start(self):
        """Start scenario role-play"""
        console.print(Panel.fit(
            f"[bold cyan]Scenario Practice[/bold cyan]\n"
            f"Language: {self.language}\n"
            f"Scenario: {self.scenario_type or 'Random'}",
            title="Role-Play"
        ))

        # Set up the scenario
        if self.scenario_type:
            setup_prompt = f"""Set up a {self.scenario_type} scenario in {self.language}.
Describe the situation and your role. Then start the role-play by speaking first.
Keep it appropriate for a {self.level} level learner."""
        else:
            setup_prompt = f"""Choose an interesting real-world scenario for practicing
{self.language} at a {self.level} level. Set it up and start the role-play."""

        setup = self.tutor.send_message(setup_prompt, mode="scenario")

        if setup:
            console.print("\n[bold cyan]Scenario Setup:[/bold cyan]")
            console.print(Markdown(setup))
            console.print()

            console.print("[yellow]Full interactive scenario mode coming soon![/yellow]")
            console.print("This will let you have back-and-forth conversations in realistic situations.\n")
