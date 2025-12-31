"""Tool 10: Learning Pathway Visualizer - Map out your learning journey."""

from .base import console, chat, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at designing learning pathways and curriculum.

Learning pathway components:
- Prerequisites (what you need first)
- Core concepts (must-learn)
- Supporting concepts (helpful context)
- Advanced topics (for deeper understanding)
- Practical applications
- Assessment milestones

Pathway visualization:
- Linear progression
- Branching options
- Parallel tracks
- Interconnections

Consider:
- Cognitive load
- Skill building order
- Motivation maintenance
- Time estimates
- Resource recommendations"""

def run():
    console.print("[bold cyan]🗺️ Learning Pathway Visualizer[/bold cyan]")
    console.print("[dim]Map out your optimal learning journey[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["create-pathway", "assess-progress", "find-prerequisites", "plan-semester"],
        default="create-pathway"
    )
    
    if mode == "create-pathway":
        goal = Prompt.ask("[green]What do you want to learn/master?[/green]")
        current_level = Prompt.ask(
            "[green]Current knowledge level[/green]",
            choices=["complete-beginner", "some-basics", "intermediate", "advanced-wanting-mastery"],
            default="some-basics"
        )
        timeframe = Prompt.ask("[green]Available time[/green]", choices=["1-month", "3-months", "6-months", "1-year"], default="3-months")
        hours_per_week = Prompt.ask("[green]Hours per week available[/green]", default="10")
        
        prompt = f"""Create a learning pathway:

Goal: {goal}
Current level: {current_level}
Timeframe: {timeframe}
Hours/week: {hours_per_week}

Design:
1. 📊 PATHWAY OVERVIEW
   - Visual roadmap (ASCII diagram)
   - Total estimated hours
   - Key milestones

2. 📋 PREREQUISITES
   - What to know first
   - Quick assessment for each

3. 🎯 LEARNING PHASES

   PHASE 1: Foundation
   - Topics to cover
   - Time estimate
   - Resources
   - Milestone check

   PHASE 2: Core Skills
   - Topics to cover
   - Time estimate
   - Resources
   - Milestone check

   PHASE 3: Application
   - Topics to cover
   - Time estimate
   - Projects
   - Milestone check

   PHASE 4: Advanced/Mastery
   - Topics to cover
   - Time estimate
   - Challenges
   - Final assessment

4. 🔀 BRANCHING OPTIONS
   - Alternative paths
   - Specialization options

5. 📚 RESOURCE RECOMMENDATIONS
   - Books
   - Courses
   - Practice platforms
   - Communities

6. ✅ WEEKLY SCHEDULE TEMPLATE

7. 🎉 COMPLETION CRITERIA
   - How to know you've succeeded"""

    elif mode == "assess-progress":
        subject = Prompt.ask("[green]What are you learning?[/green]")
        
        console.print("\n[yellow]List topics you've already covered:[/yellow]")
        covered = Prompt.ask("[green]Topics covered (comma-separated)[/green]")
        
        prompt = f"""Assess learning progress:

Subject: {subject}
Topics covered: {covered}

Provide:
1. PROGRESS MAP
   - Visual of where you are
   - % completion estimate

2. GAPS ANALYSIS
   - Important topics not yet covered
   - Foundational gaps to address

3. RECOMMENDED NEXT STEPS
   - Immediate priorities
   - Suggested order

4. CONSOLIDATION CHECK
   - Are covered topics truly mastered?
   - Review recommendations

5. ADJUSTED PATHWAY
   - Updated learning plan"""

    elif mode == "find-prerequisites":
        topic = Prompt.ask("[green]What topic do you want to learn?[/green]")
        
        prompt = f"""Identify prerequisites for learning: {topic}

1. PREREQUISITE TREE
   - Visual hierarchy
   - Dependencies

2. ESSENTIAL PREREQUISITES (must have)
   - Topic: Why needed
   - Quick self-test

3. HELPFUL PREREQUISITES (nice to have)
   - Topic: How it helps

4. ASSUMED KNOWLEDGE
   - What's expected baseline

5. LEARNING ORDER
   - Optimal sequence
   - Time estimates

6. QUICK ASSESSMENT
   - Questions to test readiness
   - Gap identification"""

    else:  # plan-semester
        courses = Prompt.ask("[green]What courses are you taking? (comma-separated)[/green]")
        
        prompt = f"""Create integrated semester learning plan:

Courses: {courses}

Provide:
1. COURSE CONNECTIONS
   - How courses relate
   - Shared concepts

2. INTEGRATED TIMELINE
   - Week-by-week overview
   - Exam/project dates to anticipate

3. SYNERGY OPPORTUNITIES
   - Study sessions covering multiple courses
   - Transferable skills

4. WORKLOAD DISTRIBUTION
   - Balance strategies
   - Heavy weeks to prepare for

5. RESOURCE EFFICIENCY
   - Shared resources
   - Combined study strategies"""

    console.print("\n[yellow]Creating learning pathway...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🗺️ Learning Pathway", result, "blue")
    
    if Prompt.ask("\n[cyan]Save pathway?[/cyan]", choices=["y", "n"], default="y") == "y":
        filename = Prompt.ask("Filename", default="learning_pathway.md")
        with open(filename, 'w') as f:
            f.write(f"# Learning Pathway\n\n{result}")
        console.print(f"[green]Saved to {filename}[/green]")

if __name__ == "__main__":
    run()
