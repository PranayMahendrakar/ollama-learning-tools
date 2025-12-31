"""Tool 9: Personalized Tutoring System - Get customized explanations and help."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a patient, encouraging, and highly effective personal tutor.

Tutoring principles:
- Meet students where they are
- Build on existing knowledge
- Use Socratic questioning
- Provide scaffolded support
- Give immediate feedback
- Celebrate progress
- Adapt to learning style

Teaching strategies:
- Worked examples
- Guided practice
- Think-alouds
- Analogies and metaphors
- Visual representations
- Breaking into smaller steps
- Multiple explanations

Always be encouraging and patient. Never make students feel bad for not understanding."""

def run():
    console.print("[bold cyan]👨‍🏫 Personalized Tutoring System[/bold cyan]")
    console.print("[dim]Get customized help and explanations[/dim]\n")
    
    subject = Prompt.ask("[green]What subject do you need help with?[/green]")
    topic = Prompt.ask("[green]Specific topic or problem?[/green]")
    
    level = Prompt.ask(
        "[green]Your current level with this topic[/green]",
        choices=["complete-beginner", "some-exposure", "struggling", "want-deeper-understanding"],
        default="struggling"
    )
    
    learning_pref = Prompt.ask(
        "[green]How do you learn best?[/green]",
        choices=["examples", "step-by-step", "big-picture-first", "hands-on-practice"],
        default="examples"
    )
    
    console.print("\n[dim]Describe what you're struggling with or what you want to learn:[/dim]")
    question = get_multiline_input("Enter your question/problem (type 'END' when done):")
    
    prompt = f"""Act as a personal tutor for this student:

Subject: {subject}
Topic: {topic}
Level: {level}
Learning preference: {learning_pref}

Student's question/problem:
{question if question.strip() else "General help with " + topic}

Provide tutoring that:
1. ASSESSES current understanding with a gentle question

2. EXPLAINS the concept
   - {"Start with a concrete example" if learning_pref == "examples" else ""}
   - {"Break into clear numbered steps" if learning_pref == "step-by-step" else ""}
   - {"Begin with the big picture overview" if learning_pref == "big-picture-first" else ""}
   - {"Include practice opportunities" if learning_pref == "hands-on-practice" else ""}

3. CHECKS understanding
   - Ask a simple question to verify
   - Provide the answer after

4. BUILDS UP gradually
   - Start simple, add complexity
   - Connect to what they might already know

5. PROVIDES PRACTICE
   - Worked example with explanation
   - Similar problem for them to try
   - Solution to check against

6. ENCOURAGES
   - Note what they're doing well
   - Normalize the struggle
   - Suggest next steps

Be patient, clear, and encouraging. Use analogies they can relate to."""

    console.print("\n[yellow]Preparing your tutoring session...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"👨‍🏫 Tutoring: {topic}", result, "green")
    
    # Follow-up option
    if Prompt.ask("\n[cyan]Ask a follow-up question?[/cyan]", choices=["y", "n"], default="y") == "y":
        followup = Prompt.ask("[green]What's your follow-up question?[/green]")
        
        followup_prompt = f"""The student has a follow-up question after the tutoring:

Previous topic: {topic}
Follow-up: {followup}

Continue tutoring:
- Address their specific question
- Build on what was just taught
- Check if the original concept is now clear
- Provide additional practice if needed"""

        console.print("\n[yellow]Continuing tutoring...[/yellow]\n")
        result2 = chat(followup_prompt, SYSTEM_PROMPT)
        display_result("👨‍🏫 Follow-up", result2, "green")

if __name__ == "__main__":
    run()
