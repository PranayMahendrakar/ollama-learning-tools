"""Tool 7: Interdisciplinary Concept Linker - Connect ideas across subjects."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at finding connections between different academic disciplines.

Types of connections:
- Shared concepts (same idea, different names)
- Methodological (similar approaches)
- Historical (parallel developments)
- Applied (real-world intersections)
- Theoretical (common frameworks)

Benefits of interdisciplinary thinking:
- Deeper understanding
- Creative problem-solving
- Knowledge transfer
- Broader perspective"""

def run():
    console.print("[bold cyan]🔗 Interdisciplinary Concept Linker[/bold cyan]")
    console.print("[dim]Discover connections between different subjects[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["link-concept", "connect-subjects", "find-applications"],
        default="link-concept"
    )
    
    if mode == "link-concept":
        concept = Prompt.ask("[green]What concept do you want to explore?[/green]")
        home_subject = Prompt.ask("[green]What subject is it from?[/green]")
        
        prompt = f"""Find interdisciplinary connections for: {concept} (from {home_subject})

Explore how this concept appears in:
1. NATURAL SCIENCES (physics, chemistry, biology)
2. SOCIAL SCIENCES (psychology, sociology, economics)
3. HUMANITIES (philosophy, history, literature)
4. APPLIED FIELDS (engineering, medicine, business)
5. ARTS (music, visual arts, design)

For each connection:
- How the concept appears
- Different terminology used
- Unique insights from that field
- How understanding one helps the other

Provide:
- CONCEPT MAP showing connections
- TOP 5 most useful connections
- STUDY TIP: How to use these links"""

    elif mode == "connect-subjects":
        subject1 = Prompt.ask("[green]First subject[/green]")
        subject2 = Prompt.ask("[green]Second subject[/green]")
        
        prompt = f"""Find connections between {subject1} and {subject2}:

1. SHARED CONCEPTS
   - Ideas that appear in both
   - Different names for same things

2. METHODOLOGICAL LINKS
   - Similar research methods
   - Analytical approaches

3. HISTORICAL CONNECTIONS
   - How they've influenced each other
   - Key figures who bridged both

4. CAREER INTERSECTIONS
   - Jobs using both fields
   - Emerging interdisciplinary areas

5. STUDY STRATEGIES
   - How studying one helps the other
   - Combined learning approaches

6. PROJECT IDEAS
   - Assignments connecting both
   - Research opportunities"""

    else:  # find-applications
        concept = Prompt.ask("[green]What concept or skill?[/green]")
        
        prompt = f"""Find real-world applications of: {concept}

1. EVERYDAY LIFE applications
2. CAREER applications (various fields)
3. CURRENT EVENTS connections
4. TECHNOLOGY applications
5. SOCIAL/CULTURAL relevance

For each:
- Specific example
- How the concept is used
- Why understanding it matters

Also provide:
- UNEXPECTED applications
- FUTURE applications
- LEARNING MOTIVATION points"""

    console.print("\n[yellow]Finding connections...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔗 Interdisciplinary Connections", result, "magenta")

if __name__ == "__main__":
    run()
