"""Tool 15: Conceptual Understanding Checker - Verify deep understanding."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at assessing deep conceptual understanding vs surface knowledge.

Levels of understanding:
1. Recall - Can state facts
2. Comprehension - Can explain in own words
3. Application - Can use in new situations
4. Analysis - Can break down and relate parts
5. Synthesis - Can combine into new ideas
6. Evaluation - Can judge and critique

Signs of deep understanding:
- Can explain simply (Feynman test)
- Can give novel examples
- Can identify when it applies/doesn't
- Can connect to other concepts
- Can explain WHY, not just WHAT
- Can identify limitations

Signs of surface understanding:
- Can only repeat definitions
- Confused by rewording
- Can't generate examples
- Can't explain reasoning
- Relies on memorized procedures"""

def run():
    console.print("[bold cyan]✅ Conceptual Understanding Checker[/bold cyan]")
    console.print("[dim]Test whether you truly understand a concept[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like to do?[/green]",
        choices=["test-my-understanding", "generate-test", "explain-for-check"],
        default="test-my-understanding"
    )
    
    concept = Prompt.ask("[green]What concept do you want to check?[/green]")
    subject = Prompt.ask("[green]Subject area[/green]", default="General")
    
    if mode == "test-my-understanding":
        prompt = f"""Create a conceptual understanding test for: {concept} ({subject})

Generate questions that test DEEP understanding (not just recall):

1. 🔄 EXPLAIN IT SIMPLY
   "Explain {concept} as if to a 10-year-old"

2. 🎯 NOVEL APPLICATION
   A new scenario requiring this concept
   (Not a textbook example)

3. 🔗 CONNECTIONS
   "How does {concept} relate to [related concept]?"

4. ⚡ EDGE CASES
   "When does {concept} NOT apply?"
   "What are its limitations?"

5. 🤔 WHY QUESTIONS
   "Why does {concept} work this way?"
   "Why is it important?"

6. 🔀 TRANSFER
   Application in different context

7. 🎨 CREATE
   "Give an original example of {concept}"

8. ⚖️ EVALUATE
   "What are the strengths and weaknesses of {concept}?"

For each question:
- The question
- What it tests
- What a good answer includes
- Red flags for surface understanding"""

    elif mode == "generate-test":
        num_questions = Prompt.ask("[green]Number of questions[/green]", default="10")
        
        prompt = f"""Generate a conceptual understanding test:

Concept: {concept}
Subject: {subject}
Questions: {num_questions}

Create questions at different levels:
- 2-3 Comprehension (explain in own words)
- 2-3 Application (use in new situations)
- 2-3 Analysis (break down, compare)
- 1-2 Synthesis (combine, create)
- 1-2 Evaluation (judge, critique)

For each question:
- Question text
- Level being tested
- Model answer
- Scoring rubric (what shows understanding)

End with:
- SCORING GUIDE
- INTERPRETATION (what scores mean)"""

    else:  # explain-for-check
        console.print(f"\n[yellow]Explain '{concept}' in your own words:[/yellow]")
        explanation = get_multiline_input("Enter your explanation (type 'END' when done):")
        
        prompt = f"""Assess this explanation for conceptual understanding:

Concept: {concept}
Subject: {subject}

Student's explanation:
{explanation}

Evaluate:
1. 📊 UNDERSTANDING LEVEL
   - Surface / Developing / Solid / Deep
   - Evidence for rating

2. ✅ DEMONSTRATES UNDERSTANDING
   - Accurate elements
   - Good explanations
   - Effective examples

3. ⚠️ GAPS OR ISSUES
   - Misconceptions
   - Missing key ideas
   - Unclear areas

4. 🎯 FEYNMAN TEST
   - Could a novice understand this?
   - Is it simple but accurate?

5. 🔍 PROBING QUESTIONS
   - Questions to test deeper
   - Areas to explore more

6. 📈 IMPROVEMENT SUGGESTIONS
   - How to deepen understanding
   - What to study/practice

7. 🏆 OVERALL ASSESSMENT
   - Summary of understanding level
   - Next steps"""

    console.print("\n[yellow]Checking understanding...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result(f"✅ Understanding Check: {concept}", result, "blue")
    
    # Follow-up option
    if mode != "explain-for-check" and Prompt.ask("\n[cyan]Try answering the questions?[/cyan]", choices=["y", "n"], default="y") == "y":
        console.print("\n[yellow]Write your answers:[/yellow]")
        answers = get_multiline_input("Enter your answers (type 'END' when done):")
        
        followup_prompt = f"""Assess these answers about {concept}:

{answers}

Evaluate each answer for:
- Accuracy
- Depth of understanding
- Quality of examples
- Reasoning shown

Provide:
1. Score for each answer
2. Feedback on each
3. Overall understanding assessment
4. Specific areas to strengthen"""

        console.print("\n[yellow]Evaluating answers...[/yellow]\n")
        result2 = chat(followup_prompt, SYSTEM_PROMPT)
        display_result("📋 Answer Evaluation", result2, "green")

if __name__ == "__main__":
    run()
