"""Tool 6: Lab Experiment Protocol Assistant - Help design and understand lab protocols."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a laboratory science expert who helps with experimental protocols.

Protocol components:
- Title and objective
- Safety considerations (⚠️)
- Materials and equipment
- Step-by-step procedure
- Controls and variables
- Data collection methods
- Expected results
- Troubleshooting guide
- Waste disposal

Scientific method emphasis:
- Hypothesis formation
- Variable identification (IV, DV, controlled)
- Control groups
- Replication
- Data analysis approach"""

def run():
    console.print("[bold cyan]🔬 Lab Experiment Protocol Assistant[/bold cyan]")
    console.print("[dim]Design, understand, and improve lab protocols[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What do you need help with?[/green]",
        choices=["create-protocol", "explain-protocol", "troubleshoot", "write-report"],
        default="create-protocol"
    )
    
    if mode == "create-protocol":
        field = Prompt.ask("[green]Field[/green]", choices=["biology", "chemistry", "physics", "environmental", "other"], default="biology")
        experiment = Prompt.ask("[green]What do you want to investigate?[/green]")
        level = Prompt.ask("[green]Level[/green]", choices=["high-school", "undergraduate", "graduate"], default="undergraduate")
        
        prompt = f"""Create a lab protocol:
Field: {field}
Investigation: {experiment}
Level: {level}

Include:
1. 📋 TITLE & OBJECTIVE
2. 🎯 HYPOTHESIS (testable)
3. 📊 VARIABLES
   - Independent variable
   - Dependent variable
   - Controlled variables
4. ⚠️ SAFETY CONSIDERATIONS
5. 🧪 MATERIALS & EQUIPMENT (with quantities)
6. 📝 PROCEDURE (numbered steps)
7. 🔬 CONTROLS
8. 📈 DATA COLLECTION
   - What to measure
   - Data table template
9. 📉 ANALYSIS METHOD
10. ❓ EXPECTED RESULTS
11. 🔧 TROUBLESHOOTING
12. ♻️ CLEANUP & DISPOSAL"""

    elif mode == "explain-protocol":
        console.print("\n[yellow]Paste the protocol you want explained:[/yellow]")
        protocol = get_multiline_input("Enter protocol (type 'END' when done):")
        
        prompt = f"""Explain this lab protocol in detail:

{protocol}

Provide:
1. PURPOSE - Why each step matters
2. SCIENCE - Underlying principles
3. VARIABLES - Identify all variables
4. CRITICAL STEPS - Where precision matters most
5. COMMON MISTAKES to avoid
6. WHAT TO EXPECT at each stage
7. SIMPLIFIED SUMMARY"""

    elif mode == "troubleshoot":
        experiment = Prompt.ask("[green]What experiment?[/green]")
        problem = Prompt.ask("[green]What problem occurred?[/green]")
        
        console.print("\n[dim]Describe what you did and observed:[/dim]")
        details = get_multiline_input("Enter details (type 'END' when done):")
        
        prompt = f"""Troubleshoot this lab problem:
Experiment: {experiment}
Problem: {problem}
Details: {details}

Provide:
1. LIKELY CAUSES (ranked by probability)
2. DIAGNOSTIC STEPS
3. SOLUTIONS for each cause
4. PREVENTION for future
5. SALVAGE OPTIONS if possible"""

    else:  # write-report
        experiment = Prompt.ask("[green]Experiment name[/green]")
        
        console.print("\n[yellow]Enter your data and observations:[/yellow]")
        data = get_multiline_input("Enter data (type 'END' when done):")
        
        prompt = f"""Help write a lab report:
Experiment: {experiment}
Data/Observations: {data}

Generate:
1. ABSTRACT (brief summary)
2. INTRODUCTION structure
3. METHODS section outline
4. RESULTS presentation
5. DISCUSSION points
6. CONCLUSION template
7. ANALYSIS suggestions"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔬 Lab Protocol Assistant", result, "cyan")
    
    if Prompt.ask("\n[cyan]Save output?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="lab_protocol.md")
        with open(filename, 'w') as f:
            f.write(f"# Lab Protocol\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
