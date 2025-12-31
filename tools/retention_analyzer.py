"""Tool 4: Knowledge Retention Analyzer - Analyze and improve your retention."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in memory science and learning retention.

Key retention concepts:
- Ebbinghaus Forgetting Curve
- Spaced Repetition intervals
- Active Recall vs Passive Review
- Elaborative Encoding
- Interleaving Practice

Retention factors:
- Sleep and consolidation
- Emotional connection
- Prior knowledge links
- Practice testing
- Multi-modal encoding

Provide specific, actionable strategies based on cognitive science."""

def run():
    console.print("[bold cyan]📊 Knowledge Retention Analyzer[/bold cyan]")
    console.print("[dim]Analyze and improve how well you retain information[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["analyze-habits", "retention-test", "create-plan", "troubleshoot"],
        default="analyze-habits"
    )
    
    if mode == "analyze-habits":
        console.print("\n[yellow]Tell me about your current study habits:[/yellow]\n")
        
        habits = {}
        habits['review_freq'] = Prompt.ask(
            "[green]How often do you review material?[/green]",
            choices=["same-day", "next-day", "weekly", "before-exam-only"],
            default="weekly"
        )
        habits['method'] = Prompt.ask(
            "[green]Primary study method?[/green]",
            choices=["re-reading", "highlighting", "flashcards", "practice-tests", "teaching-others"],
            default="re-reading"
        )
        habits['session_length'] = Prompt.ask(
            "[green]Typical study session length?[/green]",
            choices=["15-30min", "1-2hours", "3+hours", "varies"],
            default="1-2hours"
        )
        habits['sleep'] = Prompt.ask(
            "[green]Average sleep on school nights?[/green]",
            choices=["less-than-6", "6-7hours", "7-8hours", "8+hours"],
            default="6-7hours"
        )
        
        prompt = f"""Analyze these study habits for retention:
{habits}

Provide:
1. RETENTION SCORE (1-10) with explanation
2. STRENGTHS in current approach
3. WEAKNESSES hurting retention
4. SCIENCE-BASED RECOMMENDATIONS
5. OPTIMAL REVIEW SCHEDULE based on forgetting curve
6. SPECIFIC TECHNIQUES to try
7. 7-DAY IMPROVEMENT PLAN"""

    elif mode == "retention-test":
        subject = Prompt.ask("[green]What subject did you study?[/green]")
        when = Prompt.ask("[green]When did you last study it?[/green]", default="yesterday")
        
        console.print("\n[yellow]Write down everything you remember about the topic:[/yellow]")
        recall = get_multiline_input("Write what you remember (type 'END' when done):")
        
        prompt = f"""Analyze this retention test:
Subject: {subject}
Last studied: {when}

What the student recalled:
{recall}

Provide:
1. RETENTION ASSESSMENT - how much was retained?
2. GAPS IDENTIFIED - what's likely forgotten?
3. RETRIEVAL STRENGTH analysis
4. RECOMMENDATIONS for re-learning gaps
5. OPTIMAL NEXT REVIEW timing"""

    elif mode == "create-plan":
        subject = Prompt.ask("[green]Subject to create retention plan for?[/green]")
        timeframe = Prompt.ask("[green]Timeframe?[/green]", choices=["1-week", "1-month", "semester"], default="1-month")
        
        prompt = f"""Create a retention-optimized study plan:
Subject: {subject}
Timeframe: {timeframe}

Include:
1. SPACED REPETITION SCHEDULE
2. ACTIVE RECALL techniques to use
3. REVIEW SESSION structure
4. SELF-TESTING schedule
5. INTERLEAVING strategy
6. DAILY/WEEKLY checklist"""

    else:  # troubleshoot
        problem = Prompt.ask("[green]What retention problem are you having?[/green]")
        subject = Prompt.ask("[green]Which subject?[/green]", default="General")
        
        prompt = f"""Troubleshoot this retention problem:
Problem: {problem}
Subject: {subject}

Provide:
1. LIKELY CAUSES of this problem
2. DIAGNOSTIC QUESTIONS to identify root cause
3. TARGETED SOLUTIONS
4. TECHNIQUES specifically for this issue
5. WARNING SIGNS to watch for"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📊 Retention Analysis", result, "blue")

if __name__ == "__main__":
    run()
