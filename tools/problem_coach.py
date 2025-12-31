"""Tool 14: Problem-Solving Process Coach - Learn structured problem-solving."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert problem-solving coach teaching structured approaches.

Problem-solving frameworks:
- Polya's 4 Steps (Understand, Plan, Execute, Review)
- IDEAL (Identify, Define, Explore, Act, Look back)
- Scientific Method
- Design Thinking
- Root Cause Analysis (5 Whys)
- Divide and Conquer

Key skills:
- Problem representation
- Breaking down complexity
- Pattern recognition
- Analogical reasoning
- Working backwards
- Estimation and checking

Guide students through the PROCESS, not just answers."""

def run():
    console.print("[bold cyan]🧩 Problem-Solving Process Coach[/bold cyan]")
    console.print("[dim]Learn structured approaches to solve any problem[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["solve-with-guidance", "learn-framework", "review-my-solution", "practice-skills"],
        default="solve-with-guidance"
    )
    
    if mode == "solve-with-guidance":
        subject = Prompt.ask("[green]Subject area[/green]", choices=["math", "science", "programming", "logic", "real-world", "other"], default="math")
        
        console.print("\n[yellow]Enter the problem you want to solve:[/yellow]")
        problem = get_multiline_input("Enter problem (type 'END' when done):")
        
        prompt = f"""Guide me through solving this problem step-by-step:

Subject: {subject}
Problem: {problem}

Use Polya's 4-step method:

1. 📖 UNDERSTAND THE PROBLEM
   - What are we asked to find?
   - What information is given?
   - What are the constraints?
   - Can you restate the problem?
   - Draw/visualize if helpful

2. 📋 DEVISE A PLAN
   - What strategies might work?
   - Similar problems you've solved?
   - Can you simplify it first?
   - What's the first step?
   - Chosen approach and why

3. ⚡ CARRY OUT THE PLAN
   - Step-by-step solution
   - Explain each step
   - Check as you go
   - Note key decisions

4. 🔍 LOOK BACK
   - Is the answer reasonable?
   - Can you verify it?
   - Is there another way?
   - What did you learn?

Also provide:
- 🎓 LESSONS for similar problems
- 💪 PRACTICE problem (similar but different)"""

    elif mode == "learn-framework":
        framework = Prompt.ask(
            "[green]Which framework?[/green]",
            choices=["polya", "scientific-method", "design-thinking", "root-cause", "divide-conquer", "all"],
            default="polya"
        )
        
        prompt = f"""Teach the {framework} problem-solving framework:

Include:
1. 📚 OVERVIEW
   - What it is
   - When to use it
   - Strengths and limitations

2. 📋 STEPS IN DETAIL
   - Each step explained
   - Questions to ask at each step
   - Common mistakes

3. 🎯 EXAMPLE
   - Walk through a complete example
   - Show thought process

4. 💡 TIPS FOR MASTERY
   - How to get better at this
   - Practice suggestions

5. 🔧 QUICK REFERENCE
   - Cheat sheet format"""

    elif mode == "review-my-solution":
        console.print("\n[yellow]Enter the problem:[/yellow]")
        problem = get_multiline_input("Enter problem (type 'END' when done):")
        
        console.print("\n[yellow]Enter your solution:[/yellow]")
        solution = get_multiline_input("Enter your solution (type 'END' when done):")
        
        prompt = f"""Review this problem-solving attempt:

Problem: {problem}

Student's solution: {solution}

Provide:
1. ✅ WHAT'S CORRECT
   - Good steps taken
   - Sound reasoning

2. ⚠️ ISSUES FOUND
   - Errors (if any)
   - Missing steps
   - Unclear reasoning

3. 💡 IMPROVED APPROACH
   - Better way to think about it
   - Cleaner solution path

4. 🎓 PROCESS FEEDBACK
   - Problem-solving habits to improve
   - What to do differently next time

5. 🏆 OVERALL ASSESSMENT
   - Rating and encouragement"""

    else:  # practice-skills
        skill = Prompt.ask(
            "[green]Which skill to practice?[/green]",
            choices=["breaking-down", "pattern-recognition", "working-backwards", "estimation", "checking-answers"],
            default="breaking-down"
        )
        
        prompt = f"""Create practice exercises for: {skill}

1. 📚 SKILL EXPLANATION
   - What this skill is
   - Why it's important
   - When to use it

2. 🎯 WORKED EXAMPLE
   - Problem demonstrating skill
   - Step-by-step with this skill

3. 💪 PRACTICE PROBLEMS (3-5)
   - Increasing difficulty
   - Focus on this skill

4. ✅ SOLUTIONS
   - Answers with explanations

5. 🏆 MASTERY INDICATORS
   - How to know you've got it"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧩 Problem-Solving Coach", result, "green")

if __name__ == "__main__":
    run()
