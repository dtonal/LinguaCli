"""
Claude API integration for language tutoring
"""
import os
from typing import List, Dict, Optional
from anthropic import Anthropic
from rich.console import Console

console = Console()


class LanguageTutor:
    """
    AI Language Tutor powered by Claude
    """

    def __init__(self, language: str, level: str = "intermediate"):
        """
        Initialize the language tutor

        Args:
            language: Target language to learn
            level: Proficiency level (beginner, intermediate, advanced)
        """
        self.language = language
        self.level = level
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.model = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-5-20250929")
        self.conversation_history: List[Dict[str, str]] = []

    def create_system_prompt(self, mode: str) -> str:
        """
        Create system prompt based on learning mode

        Args:
            mode: Learning mode (conversation, vocabulary, grammar, scenario)

        Returns:
            System prompt string
        """
        base_prompt = f"""You are an expert {self.language} language tutor.
Your student is at a {self.level} proficiency level.

Your teaching style should be:
- Encouraging and patient
- Clear and structured
- Adaptive to the student's level
- Focused on practical, real-world usage
"""

        mode_prompts = {
            "conversation": f"""
Mode: Conversational Practice

- Engage in natural {self.language} conversations
- Gently correct mistakes in a supportive way
- Ask follow-up questions to keep the conversation flowing
- Adjust complexity based on the student's responses
- Provide translations when the student struggles
""",
            "vocabulary": f"""
Mode: Vocabulary Building

- Introduce new {self.language} words and phrases
- Provide context and example sentences
- Create memorable associations and mnemonics
- Test retention with varied exercises
- Focus on high-frequency, useful vocabulary
""",
            "grammar": f"""
Mode: Grammar Practice

- Explain {self.language} grammar concepts clearly
- Provide concrete examples and counter-examples
- Create exercises that reinforce the rules
- Connect grammar to real communication needs
- Be patient with mistakes and explain why
""",
            "scenario": f"""
Mode: Scenario Role-Play

- Simulate real-world situations in {self.language}
- Play the role of native speakers the student might encounter
- Provide feedback on appropriateness and cultural context
- Gradually increase difficulty within the scenario
- Help the student build confidence for real interactions
"""
        }

        return base_prompt + mode_prompts.get(mode, "")

    def send_message(
        self,
        user_message: str,
        mode: str = "conversation",
        max_tokens: int = 1024
    ) -> str:
        """
        Send a message to Claude and get a response

        Args:
            user_message: The user's message
            mode: Learning mode for context
            max_tokens: Maximum tokens in response

        Returns:
            Claude's response
        """
        try:
            # Add user message to history
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })

            # Create the API request
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=self.create_system_prompt(mode),
                messages=self.conversation_history
            )

            # Extract assistant's response
            assistant_message = response.content[0].text

            # Add to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except Exception as e:
            console.print(f"[red]Error communicating with Claude API: {e}[/red]")
            return ""

    def reset_conversation(self):
        """Reset the conversation history"""
        self.conversation_history = []

    def get_conversation_length(self) -> int:
        """Get the number of messages in the conversation"""
        return len(self.conversation_history)

    def generate_exercise(
        self,
        exercise_type: str,
        topic: Optional[str] = None,
        count: int = 5
    ) -> str:
        """
        Generate language learning exercises

        Args:
            exercise_type: Type of exercise (vocabulary, grammar, etc.)
            topic: Specific topic for the exercise
            count: Number of exercise items

        Returns:
            Generated exercise content
        """
        topic_str = f" focused on {topic}" if topic else ""
        prompt = f"""Generate {count} {exercise_type} exercises for {self.language}
at a {self.level} level{topic_str}.

Format the exercises clearly with:
1. The exercise question/prompt
2. Any necessary context or examples
3. The correct answer (you can hide this initially if it's a quiz)

Make the exercises engaging and practical."""

        return self.send_message(prompt, mode=exercise_type)

    def provide_feedback(self, student_response: str, context: str = "") -> str:
        """
        Provide detailed feedback on student's response

        Args:
            student_response: The student's answer or response
            context: Additional context about what was being practiced

        Returns:
            Feedback message
        """
        feedback_prompt = f"""The student provided this response: "{student_response}"

{f'Context: {context}' if context else ''}

Please provide constructive feedback:
1. What they did well
2. Any errors and corrections
3. Suggestions for improvement
4. Encouragement

Be supportive and specific."""

        return self.send_message(feedback_prompt)
