"""Tool 3: Concept Simplification Tool - Break down complex ideas into simple terms."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at explaining complex concepts simply, like Richard Feynman.

The Feynman Technique:
1. Choose a concept
2. Explain it as if teaching a child
3. Identify gaps in understanding
4. Simplify and use analogies

Output levels:
🧒 ELI5: Explain Like I'm 5
🎓 High School: Basic but accurate
📚 Undergraduate: Standard academic
🔬 Graduate: Technical detail

Use everyday analogies, break into chunks, avoid jargon, use real examples."""

def run():
    console.print("[bold cyan]💡 Concept Simplification Tool[/bold cyan]")
    console.print("[dim]Break down complex ideas into simple terms[/dim]\n")
    
    concept = Prompt.ask("[green]What concept do you want simplified?[/green]")
    field = Prompt.ask("[green]Field/Subject area[/green]", default="General")
    
    level = Prompt.ask(
        "[green]Simplification level[/green]",
        choices=["eli5", "high-school", "undergraduate", "multiple-levels"],
        default="multiple-levels"
    )
    
    console.print("\n[dim]Optionally provide your current understanding:[/dim]")
    context = get_multiline_input("Enter context (or 'END' to skip):")
    
    prompt = f"""Simplify this concept: {concept}
Field: {field}
Level: {level}
{"Current understanding: " + context if context.strip() else ""}

Provide:
1. ONE-SENTENCE SUMMARY - core idea in simplest terms

2. {"EXPLANATION AT ALL LEVELS:" if level == "multiple-levels" else "SIMPLE EXPLANATION:"}
   {"- 🧒 ELI5 version" if level in ["eli5", "multiple-levels"] else ""}
   {"- 🎓 High school version" if level in ["high-school", "multiple-levels"] else ""}
   {"- 📚 Undergraduate version" if level in ["undergraduate", "multiple-levels"] else ""}

3. EVERYDAY ANALOGIES (3 different ones)

4. VISUAL DESCRIPTION - what to picture mentally

5. KEY POINTS - 3-5 main takeaways

6. COMMON MISCONCEPTIONS - what people get wrong

7. CHECK UNDERSTANDING - 3 simple questions"""

    console.print("\n[yellow]Simplifying concept...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"💡 Simplified: {concept}", result)
    
    if Prompt.ask("\n[cyan]Save explanation?[/cyan]", choices=["y", "n"], default="n") == "y":
        filename = Prompt.ask("Filename", default=f"explained_{concept.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Concept Explained: {concept}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
