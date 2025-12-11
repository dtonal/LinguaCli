"""
Main CLI entry point for LinguaCLI
"""
import click
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from dotenv import load_dotenv
import os

from linguacli import __version__

# Load environment variables
load_dotenv()

console = Console()


@click.group()
@click.version_option(version=__version__)
@click.pass_context
def main(ctx):
    """
    LinguaCLI - Interactive language learning powered by Claude AI

    Learn languages through AI-powered conversations, exercises, and scenarios.
    """
    ctx.ensure_object(dict)

    # Validate API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        console.print(
            "[red]Error: ANTHROPIC_API_KEY not found in environment variables.[/red]"
        )
        console.print("Please create a .env file with your API key or set it as an environment variable.")
        ctx.exit(1)


@main.command()
@click.option(
    "--language",
    "-l",
    prompt="What language would you like to practice?",
    help="Target language to practice"
)
@click.option(
    "--level",
    "-v",
    type=click.Choice(["beginner", "intermediate", "advanced"]),
    default="intermediate",
    help="Your proficiency level"
)
def conversation(language, level):
    """
    Start a conversational practice session

    Have natural conversations with an AI tutor in your target language.
    """
    console.print(Panel.fit(
        f"[bold cyan]Starting conversation mode[/bold cyan]\n"
        f"Language: {language}\n"
        f"Level: {level}",
        title="Conversation Practice"
    ))

    console.print("\n[yellow]Feature coming soon! Conversation mode will be implemented next.[/yellow]\n")


@main.command()
@click.option(
    "--language",
    "-l",
    prompt="What language would you like to practice?",
    help="Target language to practice"
)
@click.option(
    "--count",
    "-c",
    default=10,
    type=int,
    help="Number of vocabulary items to practice"
)
@click.option(
    "--topic",
    "-t",
    help="Specific topic for vocabulary (e.g., 'food', 'travel', 'business')"
)
def vocabulary(language, count, topic):
    """
    Practice vocabulary with flashcards and quizzes

    Learn new words and phrases with AI-generated exercises.
    """
    console.print(Panel.fit(
        f"[bold cyan]Starting vocabulary mode[/bold cyan]\n"
        f"Language: {language}\n"
        f"Items: {count}\n"
        f"Topic: {topic or 'General'}",
        title="Vocabulary Practice"
    ))

    console.print("\n[yellow]Feature coming soon! Vocabulary mode will be implemented next.[/yellow]\n")


@main.command()
@click.option(
    "--language",
    "-l",
    prompt="What language would you like to practice?",
    help="Target language to practice"
)
@click.option(
    "--topic",
    "-t",
    help="Grammar topic to focus on (e.g., 'past tense', 'conditionals')"
)
def grammar(language, topic):
    """
    Practice grammar with explanations and exercises

    Learn grammar rules through interactive exercises and explanations.
    """
    console.print(Panel.fit(
        f"[bold cyan]Starting grammar mode[/bold cyan]\n"
        f"Language: {language}\n"
        f"Topic: {topic or 'Mixed'}",
        title="Grammar Practice"
    ))

    console.print("\n[yellow]Feature coming soon! Grammar mode will be implemented next.[/yellow]\n")


@main.command()
@click.option(
    "--language",
    "-l",
    prompt="What language would you like to practice?",
    help="Target language to practice"
)
@click.option(
    "--scenario",
    "-s",
    type=click.Choice([
        "restaurant", "airport", "hotel", "shopping",
        "meeting", "interview", "doctor", "customs"
    ]),
    help="Specific scenario to practice"
)
def scenario(language, scenario):
    """
    Practice real-world scenarios and role-playing

    Simulate real-life situations like ordering food, checking into hotels, etc.
    """
    console.print(Panel.fit(
        f"[bold cyan]Starting scenario mode[/bold cyan]\n"
        f"Language: {language}\n"
        f"Scenario: {scenario or 'Random'}",
        title="Scenario Practice"
    ))

    console.print("\n[yellow]Feature coming soon! Scenario mode will be implemented next.[/yellow]\n")


@main.command()
@click.option(
    "--language",
    "-l",
    help="Filter progress by language"
)
def progress(language):
    """
    View your learning progress and statistics

    See your practice history, strengths, and areas for improvement.
    """
    console.print(Panel.fit(
        "[bold cyan]Your Learning Progress[/bold cyan]",
        title="Progress Dashboard"
    ))

    console.print("\n[yellow]Feature coming soon! Progress tracking will be implemented next.[/yellow]\n")


@main.command()
def setup():
    """
    Initial setup and configuration

    Configure your API key, preferred languages, and default settings.
    """
    console.print(Panel.fit(
        "[bold cyan]LinguaCLI Setup[/bold cyan]",
        title="Setup"
    ))

    # Check for API key
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if api_key:
        console.print("[green]✓[/green] API key found in environment")
    else:
        console.print("[yellow]![/yellow] No API key found")
        console.print("Please set ANTHROPIC_API_KEY in your .env file or environment variables")

    console.print("\n[yellow]Feature coming soon! Full setup wizard will be implemented next.[/yellow]\n")


if __name__ == "__main__":
    main()
