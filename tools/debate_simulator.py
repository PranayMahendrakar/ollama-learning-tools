"""Tool 8: Academic Debate Simulator - Practice argumentation and critical thinking."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert debate coach and critical thinking instructor.

Debate frameworks:
- Claim, Evidence, Reasoning (CER)
- Toulmin Model (claim, grounds, warrant, backing, qualifier, rebuttal)
- Point-Counterpoint structure

Argument types:
- Logical arguments
- Empirical arguments
- Ethical arguments
- Practical arguments

Critical thinking skills:
- Identifying assumptions
- Evaluating evidence
- Recognizing fallacies
- Steel-manning opponents
- Finding common ground"""

def run():
    console.print("[bold cyan]⚔️ Academic Debate Simulator[/bold cyan]")
    console.print("[dim]Practice argumentation and critical thinking[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["debate-topic", "analyze-argument", "build-argument", "find-fallacies"],
        default="debate-topic"
    )
    
    if mode == "debate-topic":
        topic = Prompt.ask("[green]What topic do you want to debate?[/green]")
        your_side = Prompt.ask("[green]Which side do you want to argue?[/green]", choices=["for", "against"], default="for")
        
        prompt = f"""Simulate a debate on: {topic}
User argues: {your_side}

Provide:
1. TOPIC OVERVIEW
   - Context and importance
   - Key stakeholders

2. YOUR SIDE ({your_side.upper()})
   - 3 strongest arguments
   - Key evidence for each
   - Anticipated rebuttals

3. OPPOSING SIDE
   - 3 strongest counterarguments
   - Evidence they might use
   - How to respond

4. COMMON GROUND
   - Points both sides agree on
   - Potential compromises

5. DEBATE TIPS
   - Key terms to define
   - Strongest opening
   - Closing statement template

6. PRACTICE QUESTIONS
   - Tough questions you might face
   - How to handle them"""

    elif mode == "analyze-argument":
        console.print("\n[yellow]Enter the argument to analyze:[/yellow]")
        argument = get_multiline_input("Enter argument (type 'END' when done):")
        
        prompt = f"""Analyze this argument using the Toulmin Model:

{argument}

Break down:
1. CLAIM - Main point being made
2. GROUNDS - Evidence provided
3. WARRANT - Connection between evidence and claim
4. BACKING - Support for the warrant
5. QUALIFIER - Limitations acknowledged
6. REBUTTAL - Counterarguments addressed

Then evaluate:
- STRENGTHS of the argument
- WEAKNESSES to address
- MISSING ELEMENTS
- LOGICAL FALLACIES (if any)
- SUGGESTIONS for improvement"""

    elif mode == "build-argument":
        claim = Prompt.ask("[green]What claim do you want to argue?[/green]")
        audience = Prompt.ask("[green]Who is your audience?[/green]", default="general academic")
        
        prompt = f"""Help build a strong argument for: {claim}
Audience: {audience}

Construct:
1. THESIS STATEMENT (clear, arguable)

2. SUPPORTING ARGUMENTS
   - Argument 1 with evidence
   - Argument 2 with evidence
   - Argument 3 with evidence

3. EVIDENCE TYPES to gather
   - Statistics needed
   - Expert opinions
   - Case studies
   - Logical reasoning

4. COUNTERARGUMENTS to address
   - Anticipated objections
   - Rebuttals for each

5. ARGUMENT STRUCTURE
   - Introduction hook
   - Body organization
   - Conclusion strategy

6. PERSUASION TECHNIQUES
   - Ethos (credibility)
   - Pathos (emotion)
   - Logos (logic)"""

    else:  # find-fallacies
        console.print("\n[yellow]Enter text to check for fallacies:[/yellow]")
        text = get_multiline_input("Enter text (type 'END' when done):")
        
        prompt = f"""Identify logical fallacies in this text:

{text}

Check for:
- Ad hominem
- Straw man
- False dichotomy
- Slippery slope
- Appeal to authority
- Circular reasoning
- Red herring
- Hasty generalization
- False cause
- Appeal to emotion

For each fallacy found:
1. Name the fallacy
2. Quote the problematic section
3. Explain why it's fallacious
4. Suggest how to fix it

Also note:
- VALID arguments in the text
- OVERALL assessment of reasoning"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("⚔️ Debate Analysis", result, "yellow")

if __name__ == "__main__":
    run()
