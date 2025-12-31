"""Tool 13: Topic Exploration Guide - Discover and explore topics deeply."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at guiding intellectual exploration and discovery.

Exploration frameworks:
- 5 W's and H (Who, What, When, Where, Why, How)
- Socratic questioning
- First principles thinking
- Systems thinking
- Historical analysis
- Comparative analysis

Guide learners to:
- Ask better questions
- Find interesting angles
- Discover connections
- Develop curiosity
- Think critically
- Go deeper than surface level"""

def run():
    console.print("[bold cyan]🧭 Topic Exploration Guide[/bold cyan]")
    console.print("[dim]Discover and explore topics in depth[/dim]\n")
    
    topic = Prompt.ask("[green]What topic do you want to explore?[/green]")
    
    purpose = Prompt.ask(
        "[green]Why are you exploring this?[/green]",
        choices=["general-curiosity", "research-paper", "class-assignment", "personal-interest", "career-related"],
        default="general-curiosity"
    )
    
    depth = Prompt.ask(
        "[green]How deep do you want to go?[/green]",
        choices=["overview", "moderate", "deep-dive", "expert-level"],
        default="moderate"
    )
    
    current_knowledge = Prompt.ask(
        "[green]Your current knowledge[/green]",
        choices=["nothing", "basics", "intermediate", "advanced"],
        default="basics"
    )
    
    prompt = f"""Guide exploration of: {topic}

Purpose: {purpose}
Depth: {depth}
Current knowledge: {current_knowledge}

Provide a comprehensive exploration guide:

1. 🌟 TOPIC OVERVIEW
   - What it is (simple definition)
   - Why it matters
   - Fascinating hook to spark interest

2. 🗺️ TOPIC MAP
   - Main areas/subtopics (visual)
   - How they connect
   - Where to start

3. 🔑 KEY CONCEPTS
   - Essential ideas to understand
   - Brief explanation of each

4. ❓ BIG QUESTIONS
   - Thought-provoking questions about this topic
   - Debates and controversies
   - Open questions in the field

5. 📜 HISTORICAL CONTEXT
   - How understanding evolved
   - Key figures and discoveries
   - Major turning points

6. 🔗 CONNECTIONS
   - Related fields
   - Real-world applications
   - Surprising connections

7. 🎯 EXPLORATION PATHS
   Based on purpose ({purpose}):
   - Recommended sequence
   - Key areas to focus on
   - What to skip (for now)

8. 📚 RESOURCES
   - Starting points for each level
   - Books/articles/videos
   - Communities and experts

9. 🧪 ACTIVITIES
   - Hands-on ways to learn
   - Projects to try
   - Experiments/exercises

10. 🚀 GOING DEEPER
    - Advanced topics
    - Current frontiers
    - What experts debate

11. ✅ EXPLORATION CHECKLIST
    - Key things to understand
    - Milestones to hit"""

    console.print("\n[yellow]Creating exploration guide...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"🧭 Exploration Guide: {topic}", result, "magenta")
    
    if Prompt.ask("\n[cyan]Explore a subtopic?[/cyan]", choices=["y", "n"], default="n") == "y":
        subtopic = Prompt.ask("[green]Which subtopic?[/green]")
        
        sub_prompt = f"""Now explore the subtopic: {subtopic}
(Part of: {topic})

Provide:
1. Deep dive into this subtopic
2. How it connects to main topic
3. Key concepts specific to this area
4. Questions to consider
5. Resources for this subtopic"""

        console.print("\n[yellow]Exploring subtopic...[/yellow]\n")
        result2 = chat(sub_prompt, SYSTEM_PROMPT)
        display_result(f"🔍 Subtopic: {subtopic}", result2, "cyan")
    
    if Prompt.ask("\n[cyan]Save exploration guide?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default=f"explore_{topic.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Topic Exploration: {topic}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
