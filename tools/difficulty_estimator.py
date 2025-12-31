"""Tool 12: Assignment Difficulty Estimator - Estimate effort and plan accordingly."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at estimating academic assignment difficulty and time requirements.

Difficulty factors:
- Cognitive complexity (Bloom's level)
- Prior knowledge required
- Research needed
- Technical skills required
- Creativity demanded
- Length/scope
- Clarity of instructions
- Available resources

Time estimation factors:
- Reading/research time
- Thinking/planning time
- Execution time
- Review/editing time
- Buffer for problems

Difficulty scale:
⭐ Easy - Straightforward, clear path
⭐⭐ Moderate - Some challenge, manageable
⭐⭐⭐ Challenging - Significant effort needed
⭐⭐⭐⭐ Difficult - Complex, time-intensive
⭐⭐⭐⭐⭐ Very Difficult - Major project, expert level"""

def run():
    console.print("[bold cyan]📊 Assignment Difficulty Estimator[/bold cyan]")
    console.print("[dim]Estimate effort and plan your approach[/dim]\n")
    
    console.print("[yellow]Enter assignment details:[/yellow]\n")
    
    course = Prompt.ask("[green]Course/Subject[/green]")
    assignment_type = Prompt.ask(
        "[green]Assignment type[/green]",
        choices=["essay", "problem-set", "lab-report", "project", "presentation", "research-paper", "other"],
        default="essay"
    )
    
    console.print("\n[dim]Paste the assignment instructions:[/dim]")
    instructions = get_multiline_input("Enter instructions (type 'END' when done):")
    
    due_date = Prompt.ask("[green]When is it due?[/green]", default="1 week")
    
    your_level = Prompt.ask(
        "[green]Your comfort with this topic[/green]",
        choices=["very-comfortable", "somewhat-comfortable", "neutral", "uncomfortable", "very-uncomfortable"],
        default="neutral"
    )
    
    prompt = f"""Estimate difficulty and create a plan:

Course: {course}
Type: {assignment_type}
Due: {due_date}
Student comfort level: {your_level}

Assignment instructions:
{instructions if instructions.strip() else "No specific instructions provided"}

Provide:

1. 📊 DIFFICULTY ASSESSMENT
   - Overall rating: ⭐ to ⭐⭐⭐⭐⭐
   - Breakdown by aspect:
     • Cognitive complexity
     • Research required
     • Technical skills
     • Time intensity
     • Creativity needed

2. ⏱️ TIME ESTIMATE
   - Total hours needed
   - Breakdown:
     • Research/reading: X hours
     • Planning/outlining: X hours
     • Execution/writing: X hours
     • Review/editing: X hours
     • Buffer: X hours
   - Recommended sessions

3. 📋 REQUIREMENTS ANALYSIS
   - What's being asked
   - Grading criteria (inferred)
   - Key deliverables

4. 🎯 SUCCESS FACTORS
   - What will make this excellent
   - Common pitfalls to avoid
   - What professors typically want

5. 📅 SUGGESTED SCHEDULE
   - Day-by-day breakdown
   - Milestones to hit
   - Review points

6. 🛠️ RESOURCES NEEDED
   - Materials to gather
   - Skills to use
   - Help to seek

7. 💡 STRATEGIC TIPS
   - How to approach this efficiently
   - Where to focus effort
   - What to prioritize

8. ⚠️ RISK FACTORS
   - What could go wrong
   - Contingency plans"""

    console.print("\n[yellow]Analyzing assignment...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📊 Assignment Analysis: {assignment_type}", result, "cyan")
    
    if Prompt.ask("\n[cyan]Save analysis?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="assignment_plan.md")
        with open(filename, 'w') as f:
            f.write(f"# Assignment Plan: {course}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
