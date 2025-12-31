"""Tool 5: Interactive Study Guide Generator - Create engaging study materials."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at creating engaging, interactive study guides.

Study guide components:
- Learning objectives
- Key concepts with explanations
- Visual aids (described)
- Practice problems
- Self-check questions
- Summary tables
- Mnemonics and memory aids
- Real-world connections
- Review checklists

Make guides INTERACTIVE with:
- Questions throughout
- Fill-in-the-blank sections
- Matching exercises
- Think-about-it prompts
- Application scenarios"""

def run():
    console.print("[bold cyan]📖 Interactive Study Guide Generator[/bold cyan]")
    console.print("[dim]Create engaging, interactive study materials[/dim]\n")
    
    subject = Prompt.ask("[green]Subject[/green]")
    topic = Prompt.ask("[green]Specific topic/chapter[/green]")
    
    level = Prompt.ask(
        "[green]Academic level[/green]",
        choices=["high-school", "undergraduate", "graduate"],
        default="undergraduate"
    )
    
    guide_type = Prompt.ask(
        "[green]Guide type[/green]",
        choices=["comprehensive", "quick-review", "exam-prep", "concept-focused"],
        default="comprehensive"
    )
    
    console.print("\n[dim]Optionally paste source material (notes, textbook content):[/dim]")
    content = get_multiline_input("Enter content (or 'END' to skip):")
    
    include_options = []
    if Prompt.ask("[green]Include practice problems?[/green]", choices=["y", "n"], default="y") == "y":
        include_options.append("practice problems with solutions")
    if Prompt.ask("[green]Include mnemonics?[/green]", choices=["y", "n"], default="y") == "y":
        include_options.append("mnemonics and memory aids")
    if Prompt.ask("[green]Include real-world examples?[/green]", choices=["y", "n"], default="y") == "y":
        include_options.append("real-world applications")
    
    prompt = f"""Create an interactive study guide:

Subject: {subject}
Topic: {topic}
Level: {level}
Type: {guide_type}
Include: {', '.join(include_options) if include_options else 'standard components'}

{"Source material:" + chr(10) + content if content.strip() else "Generate based on standard curriculum."}

Create a study guide with:

1. 📋 LEARNING OBJECTIVES
   - What you'll be able to do after studying

2. 🗺️ TOPIC OVERVIEW
   - Big picture context
   - How this connects to other topics

3. 📚 KEY CONCEPTS (for each concept):
   - Definition
   - Explanation
   - Example
   - ❓ Quick check question

4. 📊 SUMMARY TABLES/DIAGRAMS
   - Visual organization of information

5. 🧠 MEMORY AIDS
   - Mnemonics
   - Acronyms
   - Memory tricks

6. 💪 PRACTICE SECTION
   - Fill-in-the-blank
   - Matching exercises
   - Short answer questions
   - Application scenarios

7. ✅ SELF-ASSESSMENT
   - Checklist: "I can..."
   - Confidence rating guide

8. 📝 ANSWER KEY

9. 🔗 CONNECTIONS
   - Related topics
   - Real-world applications

10. 📖 QUICK REFERENCE
    - One-page summary
    - Key formulas/facts"""

    console.print("\n[yellow]Generating study guide...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"📖 Study Guide: {topic}", result, "green")
    
    if Prompt.ask("\n[cyan]Save study guide?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default=f"study_guide_{topic.lower().replace(' ', '_')}.md")
        with open(filename, 'w') as f:
            f.write(f"# Study Guide: {subject} - {topic}\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
