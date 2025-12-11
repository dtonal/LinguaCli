"""
Conversation session management
"""
from typing import Optional
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt

from linguacli.tutor import LanguageTutor

console = Console()


class ConversationSession:
    """
    Manages interactive conversation sessions with the AI tutor
    """

    def __init__(self, language: str, level: str = "intermediate"):
        """
        Initialize a conversation session

        Args:
            language: Target language to practice
            level: Proficiency level
        """
        self.language = language
        self.level = level
        self.tutor = LanguageTutor(language, level)
        self.start_time = datetime.now()
        self.message_count = 0

    def start(self):
        """
        Start the interactive conversation session
        """
        console.print(Panel.fit(
            f"[bold green]Conversation Session Started[/bold green]\n"
            f"Language: {self.language} | Level: {self.level}\n\n"
            f"Type your messages in {self.language} or English.\n"
            f"Commands: '/help' for help, '/quit' to exit, '/reset' to restart",
            title="Welcome"
        ))

        # Initial greeting from tutor
        greeting = self.tutor.send_message(
            f"Please greet the student warmly and ask them an engaging opening question "
            f"to start the conversation. Keep it appropriate for a {self.level} level.",
            mode="conversation"
        )

        console.print("\n[bold cyan]Tutor:[/bold cyan]")
        console.print(Markdown(greeting))
        console.print()

        # Main conversation loop
        while True:
            try:
                # Get user input
                user_input = Prompt.ask("[bold yellow]You[/bold yellow]")

                if not user_input.strip():
                    continue

                # Handle commands
                if user_input.startswith("/"):
                    if self._handle_command(user_input.lower()):
                        break
                    continue

                # Send message to tutor
                self.message_count += 1
                response = self.tutor.send_message(user_input, mode="conversation")

                if response:
                    console.print("\n[bold cyan]Tutor:[/bold cyan]")
                    console.print(Markdown(response))
                    console.print()

            except KeyboardInterrupt:
                console.print("\n[yellow]Session interrupted[/yellow]")
                break
            except Exception as e:
                console.print(f"\n[red]Error: {e}[/red]")
                continue

        self._show_summary()

    def _handle_command(self, command: str) -> bool:
        """
        Handle special commands during conversation

        Args:
            command: The command to handle

        Returns:
            True if session should end, False otherwise
        """
        if command == "/quit" or command == "/exit":
            console.print("[yellow]Ending conversation session...[/yellow]")
            return True

        elif command == "/reset":
            self.tutor.reset_conversation()
            self.message_count = 0
            console.print("[green]Conversation reset. Starting fresh![/green]\n")

            # New greeting
            greeting = self.tutor.send_message(
                f"Please greet the student warmly with a fresh opening question.",
                mode="conversation"
            )
            console.print("[bold cyan]Tutor:[/bold cyan]")
            console.print(Markdown(greeting))
            console.print()

        elif command == "/help":
            self._show_help()

        elif command == "/stats":
            self._show_stats()

        else:
            console.print(f"[red]Unknown command: {command}[/red]")
            console.print("Type '/help' for available commands")

        return False

    def _show_help(self):
        """Display help information"""
        help_text = """
**Available Commands:**

- `/quit` or `/exit` - End the conversation session
- `/reset` - Start a fresh conversation
- `/stats` - Show session statistics
- `/help` - Show this help message

**Tips:**

- Try to respond in your target language
- Don't worry about mistakes - the tutor will help!
- Ask for translations if you're stuck
- The tutor adapts to your level
"""
        console.print(Panel(Markdown(help_text), title="Help"))

    def _show_stats(self):
        """Display session statistics"""
        duration = datetime.now() - self.start_time
        minutes = int(duration.total_seconds() / 60)

        stats = f"""
**Session Statistics:**

- Messages sent: {self.message_count}
- Duration: {minutes} minute(s)
- Language: {self.language}
- Level: {self.level}
"""
        console.print(Panel(Markdown(stats), title="Statistics"))

    def _show_summary(self):
        """Show summary at end of session"""
        duration = datetime.now() - self.start_time
        minutes = int(duration.total_seconds() / 60)

        console.print(Panel.fit(
            f"[bold green]Session Complete![/bold green]\n\n"
            f"Messages: {self.message_count}\n"
            f"Duration: {minutes} minute(s)\n"
            f"Great work practicing {self.language}!",
            title="Summary"
        ))
