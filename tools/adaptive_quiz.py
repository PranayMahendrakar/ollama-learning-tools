"""Tool 1: Adaptive Quiz Generator - Creates quizzes that adapt to your level."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an adaptive learning expert who creates personalized quizzes.

Difficulty levels:
🟢 Level 1: Basic recall and recognition
🟡 Level 2: Understanding and application  
🔴 Level 3: Analysis and evaluation
⭐ Level 4: Synthesis and creation

Question types: Multiple choice, True/False, Short answer, Fill-in-blank, Scenario-based

Bloom's Taxonomy alignment:
- Remember → Recall facts
- Understand → Explain concepts
- Apply → Use in new situations
- Analyze → Break down, compare
- Evaluate → Judge, critique
- Create → Design, construct

For each question provide difficulty indicator, Bloom's level, clear question, answer with explanation."""

def run():
    console.print("[bold cyan]🎯 Adaptive Quiz Generator[/bold cyan]")
    console.print("[dim]Quizzes that adapt to your knowledge level[/dim]\n")
    
    subject = Prompt.ask("[green]Subject[/green]")
    topic = Prompt.ask("[green]Specific topic[/green]")
    num_questions = Prompt.ask("[green]Number of questions[/green]", default="10")
    
    difficulty = Prompt.ask(
        "[green]Starting difficulty[/green]",
        choices=["easy", "medium", "hard", "mixed"],
        default="mixed"
    )
    
    question_types = Prompt.ask(
        "[green]Question types[/green]",
        choices=["multiple-choice", "short-answer", "true-false", "mixed"],
        default="mixed"
    )
    
    console.print("\n[dim]Optionally paste content to base questions on:[/dim]")
    content = get_multiline_input("Enter content (or 'END' to skip):")
    
    prompt = f"""Create an adaptive quiz:

Subject: {subject}
Topic: {topic}
Questions: {num_questions}
Difficulty: {difficulty}
Question Types: {question_types}

{"Content to cover:" + chr(10) + content if content.strip() else "Generate based on standard curriculum."}

Generate:
1. QUIZ QUESTIONS with difficulty indicators (🟢🟡🔴⭐) and Bloom's level
2. ANSWER KEY with explanations and common mistakes
3. SCORING GUIDE with grade boundaries
4. FOLLOW-UP topics to review based on wrong answers"""

    console.print("\n[yellow]Generating adaptive quiz...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📝 Quiz: {topic}", result)
    
    if Prompt.ask("\n[cyan]Save quiz?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default=f"quiz_{topic.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Adaptive Quiz: {subject} - {topic}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
