#!/usr/bin/env python3
"""
Ollama Learning Enhancement Tools - 15 AI-Powered Learning Assistants
Run: python main.py
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt

console = Console()

TOOLS = {
    1: ("Adaptive Quiz Generator", "tools.adaptive_quiz", "Quizzes that adapt to your level"),
    2: ("Learning Style Detector", "tools.learning_style", "Discover how you learn best"),
    3: ("Concept Simplification Tool", "tools.concept_simplifier", "Break complex ideas into simple terms"),
    4: ("Knowledge Retention Analyzer", "tools.retention_analyzer", "Analyze and improve retention"),
    5: ("Interactive Study Guide Generator", "tools.study_guide", "Create engaging study materials"),
    6: ("Lab Experiment Protocol Assistant", "tools.lab_protocol", "Design and understand lab protocols"),
    7: ("Interdisciplinary Concept Linker", "tools.concept_linker", "Connect ideas across subjects"),
    8: ("Academic Debate Simulator", "tools.debate_simulator", "Practice argumentation skills"),
    9: ("Personalized Tutoring System", "tools.tutoring_system", "Get customized explanations"),
    10: ("Learning Pathway Visualizer", "tools.pathway_visualizer", "Map your learning journey"),
    11: ("Misconception Identifier", "tools.misconception_id", "Find and fix misunderstandings"),
    12: ("Assignment Difficulty Estimator", "tools.difficulty_estimator", "Estimate effort and plan"),
    13: ("Topic Exploration Guide", "tools.topic_explorer", "Explore topics in depth"),
    14: ("Problem-Solving Process Coach", "tools.problem_coach", "Learn structured problem-solving"),
    15: ("Conceptual Understanding Checker", "tools.understanding_checker", "Test deep understanding"),
}

def show_menu():
    console.clear()
    console.print(Panel.fit(
        "[bold cyan]🎓 Ollama Learning Enhancement Tools[/bold cyan]\n"
        "[dim]15 AI-Powered Tools for Better Learning[/dim]",
        border_style="cyan"
    ))
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Tool", style="green", width=35)
    table.add_column("Description", style="dim")
    
    for num, (name, _, desc) in TOOLS.items():
        table.add_row(str(num), name, desc)
    
    table.add_row("0", "Exit", "Quit the application")
    console.print(table)
    console.print()

def run_tool(choice: int):
    if choice == 0:
        console.print("[yellow]Goodbye! Keep learning! 📚[/yellow]")
        sys.exit(0)
    
    if choice not in TOOLS:
        console.print("[red]Invalid choice. Please try again.[/red]")
        return
    
    name, module_path, _ = TOOLS[choice]
    console.print(f"\n[bold green]Starting {name}...[/bold green]\n")
    
    try:
        module = __import__(module_path, fromlist=['run'])
        module.run()
    except ImportError as e:
        console.print(f"[red]Error loading module: {e}[/red]")
    except Exception as e:
        console.print(f"[red]Error running tool: {e}[/red]")
    
    console.print("\n[dim]Press Enter to return to menu...[/dim]")
    input()

def main():
    try:
        import ollama
        ollama.list()
        console.print("[green]✓ Ollama connected successfully[/green]\n")
    except Exception as e:
        console.print(f"[red]✗ Ollama not running. Please start Ollama first.[/red]")
        console.print(f"[dim]Run: ollama serve[/dim]\n")
        sys.exit(1)
    
    while True:
        show_menu()
        try:
            choice = IntPrompt.ask("Select a tool", default=0)
            run_tool(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Goodbye![/yellow]")
            break

if __name__ == "__main__":
    main()
