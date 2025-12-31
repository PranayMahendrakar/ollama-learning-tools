"""Tool 2: Learning Style Detector - Identify your optimal learning approach."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are a learning psychology expert who helps identify learning styles.

VARK Model:
- Visual: Learn through seeing (diagrams, charts, videos)
- Auditory: Learn through hearing (lectures, discussions)
- Reading/Writing: Learn through text (notes, reading)
- Kinesthetic: Learn through doing (practice, experiments)

For each identified style, provide characteristics, best study strategies, tools, and tips."""

def run():
    console.print("[bold cyan]🧠 Learning Style Detector[/bold cyan]")
    console.print("[dim]Discover how you learn best[/dim]\n")
    
    console.print("[yellow]Answer these questions to identify your learning style:[/yellow]\n")
    
    responses = {}
    
    responses['new_topic'] = Prompt.ask(
        "[green]When learning something new, you prefer to:[/green]",
        choices=["watch-demo", "read-about-it", "listen-explanation", "try-it-yourself"],
        default="watch-demo"
    )
    
    responses['remember'] = Prompt.ask(
        "[green]You remember things best when you:[/green]",
        choices=["see-pictures", "hear-them", "write-them-down", "practice-them"],
        default="write-them-down"
    )
    
    responses['directions'] = Prompt.ask(
        "[green]When getting directions, you prefer:[/green]",
        choices=["map-diagram", "verbal-instructions", "written-steps", "walk-the-route"],
        default="map-diagram"
    )
    
    responses['problem_solving'] = Prompt.ask(
        "[green]When solving problems, you:[/green]",
        choices=["draw-diagrams", "talk-it-through", "make-lists", "experiment"],
        default="make-lists"
    )
    
    responses['studying'] = Prompt.ask(
        "[green]Your ideal study environment:[/green]",
        choices=["visual-aids-colors", "quiet-or-music", "books-notes", "hands-on-materials"],
        default="books-notes"
    )
    
    responses['free_time'] = Prompt.ask(
        "[green]In free time, you enjoy:[/green]",
        choices=["watching-videos", "listening-podcasts", "reading", "physical-activities"],
        default="reading"
    )
    
    prompt = f"""Analyze these learning preference responses:

- New topic approach: {responses['new_topic']}
- Memory preference: {responses['remember']}
- Direction preference: {responses['directions']}
- Problem-solving: {responses['problem_solving']}
- Study environment: {responses['studying']}
- Free time: {responses['free_time']}

Provide:
1. PRIMARY LEARNING STYLE (VARK) with confidence %
2. DETAILED PROFILE - strengths and challenges
3. PERSONALIZED STUDY STRATEGIES (10+ suggestions)
4. TOOLS AND APPS to use
5. SUBJECT-SPECIFIC TIPS for different subjects
6. IMPROVEMENT SUGGESTIONS for weaker modalities"""

    console.print("\n[yellow]Analyzing your learning style...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧠 Your Learning Style Profile", result, "magenta")
    
    if Prompt.ask("\n[cyan]Save profile?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="my_learning_style.md")
        with open(filename, 'w') as f:
            f.write(f"# My Learning Style Profile\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
