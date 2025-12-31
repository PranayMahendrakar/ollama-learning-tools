"""Tool 11: Misconception Identifier - Find and fix wrong understandings."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at identifying and correcting misconceptions in learning.

Common misconception types:
- Preconceived notions (prior beliefs)
- Vernacular misconceptions (everyday language confusion)
- Factual misconceptions (wrong facts)
- Conceptual misconceptions (flawed mental models)
- Procedural misconceptions (wrong methods)

Correction strategies:
- Cognitive conflict (show contradiction)
- Bridging analogies
- Refutational texts
- Socratic questioning
- Correct then explain why wrong
- Build correct mental model first

Always be respectful - misconceptions are normal and part of learning."""

def run():
    console.print("[bold cyan]🔍 Misconception Identifier[/bold cyan]")
    console.print("[dim]Find and fix misunderstandings[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["check-understanding", "common-misconceptions", "diagnose-errors"],
        default="check-understanding"
    )
    
    if mode == "check-understanding":
        topic = Prompt.ask("[green]What topic?[/green]")
        
        console.print("\n[yellow]Explain your understanding of this topic:[/yellow]")
        understanding = get_multiline_input("Enter your explanation (type 'END' when done):")
        
        prompt = f"""Check this understanding for misconceptions:

Topic: {topic}

Student's explanation:
{understanding}

Analyze:
1. ✅ CORRECT ELEMENTS
   - What they got right
   - Praise specific accuracies

2. ⚠️ MISCONCEPTIONS FOUND
   For each:
   - The misconception
   - Why it seems logical
   - The correct understanding
   - How to remember the correct version

3. 🔄 CORRECTED EXPLANATION
   - Rewritten version with fixes
   - Key differences highlighted

4. 🧪 VERIFICATION QUESTIONS
   - Questions to test if misconception is resolved

5. 💡 PREVENTION TIPS
   - How to avoid this misconception
   - Memory aids for correct version"""

    elif mode == "common-misconceptions":
        subject = Prompt.ask("[green]What subject?[/green]")
        topic = Prompt.ask("[green]Specific topic?[/green]")
        
        prompt = f"""List common misconceptions in:

Subject: {subject}
Topic: {topic}

For each misconception:

1. ❌ THE MISCONCEPTION
   - What people commonly believe

2. 🤔 WHY IT SEEMS RIGHT
   - Intuitive appeal
   - Source of confusion

3. ✅ THE TRUTH
   - Correct understanding
   - Evidence/explanation

4. 💡 MEMORY AID
   - How to remember correct version

5. 🧪 SELF-TEST
   - Question to check your understanding

List 5-7 most common misconceptions for this topic."""

    else:  # diagnose-errors
        subject = Prompt.ask("[green]What subject?[/green]")
        
        console.print("\n[yellow]Describe the error or wrong answer:[/yellow]")
        error = get_multiline_input("Enter the error (type 'END' when done):")
        
        console.print("\n[dim]What was the question/problem? (optional)[/dim]")
        question = get_multiline_input("Enter question (or 'END' to skip):")
        
        prompt = f"""Diagnose this learning error:

Subject: {subject}
{"Question: " + question if question.strip() else ""}
Error made: {error}

Provide:
1. 🔍 ERROR DIAGNOSIS
   - What went wrong
   - Type of misconception

2. 🧠 UNDERLYING CAUSE
   - Why this error was made
   - Mental model issue

3. ✅ CORRECT APPROACH
   - Step-by-step correct method
   - Where the divergence happened

4. 🔧 FIX STRATEGY
   - How to correct this understanding
   - Practice problems targeting this

5. 🛡️ PREVENTION
   - Warning signs to watch for
   - Self-check before making this error"""

    console.print("\n[yellow]Analyzing for misconceptions...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔍 Misconception Analysis", result, "yellow")

if __name__ == "__main__":
    run()
