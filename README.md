# 🎓 Ollama Learning Enhancement Tools

**15 AI-Powered Learning Assistants for Students**

A collection of local LLM-powered tools built with [Ollama](https://ollama.ai) to enhance learning, improve retention, and develop deeper understanding.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Ollama](https://img.shields.io/badge/Ollama-Required-orange.svg)

## 📋 Tools Included

| # | Tool | Description |
|---|------|-------------|
| 1 | **Adaptive Quiz Generator** | Creates quizzes that adapt to your knowledge level |
| 2 | **Learning Style Detector** | Discover your optimal learning approach (VARK) |
| 3 | **Concept Simplification Tool** | Break complex ideas into simple explanations |
| 4 | **Knowledge Retention Analyzer** | Analyze and improve how you retain information |
| 5 | **Interactive Study Guide Generator** | Create engaging, interactive study materials |
| 6 | **Lab Experiment Protocol Assistant** | Design, understand, and troubleshoot lab protocols |
| 7 | **Interdisciplinary Concept Linker** | Find connections between different subjects |
| 8 | **Academic Debate Simulator** | Practice argumentation and critical thinking |
| 9 | **Personalized Tutoring System** | Get customized explanations tailored to you |
| 10 | **Learning Pathway Visualizer** | Map out your optimal learning journey |
| 11 | **Misconception Identifier** | Find and fix misunderstandings |
| 12 | **Assignment Difficulty Estimator** | Estimate effort and plan your approach |
| 13 | **Topic Exploration Guide** | Discover and explore topics in depth |
| 14 | **Problem-Solving Process Coach** | Learn structured problem-solving methods |
| 15 | **Conceptual Understanding Checker** | Test whether you truly understand concepts |

## 🚀 Quick Start

### Prerequisites

1. **Install Ollama** (https://ollama.ai)
   ```bash
   # Linux
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # macOS
   brew install ollama
   ```

2. **Pull a model**
   ```bash
   ollama pull llama3.2
   ```

3. **Start Ollama**
   ```bash
   ollama serve
   ```

### Installation

```bash
cd ollama-learning-tools
pip install -r requirements.txt
python main.py
```

## 📖 Tool Details

### 1. Adaptive Quiz Generator
Creates quizzes with questions tagged by Bloom's Taxonomy level:
- 🟢 Basic recall and recognition
- 🟡 Understanding and application
- 🔴 Analysis and evaluation
- ⭐ Synthesis and creation

### 2. Learning Style Detector
Identifies your VARK learning style through interactive questions:
- **Visual**: Diagrams, charts, videos
- **Auditory**: Lectures, discussions
- **Reading/Writing**: Notes, reading
- **Kinesthetic**: Hands-on practice

### 3. Concept Simplification Tool
Uses the Feynman Technique to explain complex topics:
- ELI5 (Explain Like I'm 5)
- Multiple analogies
- Progressive complexity levels

### 4. Knowledge Retention Analyzer
Based on cognitive science:
- Ebbinghaus Forgetting Curve
- Spaced Repetition scheduling
- Active Recall strategies

### 5. Interactive Study Guide Generator
Creates comprehensive guides with:
- Learning objectives
- Key concepts with practice questions
- Self-assessment checklists
- Memory aids and mnemonics

### 6. Lab Experiment Protocol Assistant
Helps with scientific experiments:
- Protocol creation
- Variable identification
- Troubleshooting
- Lab report writing

### 7. Interdisciplinary Concept Linker
Finds connections between fields:
- Shared concepts across subjects
- Real-world applications
- Career intersections

### 8. Academic Debate Simulator
Practices critical thinking:
- Argument construction (Toulmin Model)
- Logical fallacy detection
- Counterargument preparation

### 9. Personalized Tutoring System
Patient, adaptive tutoring:
- Meets you at your level
- Multiple explanation styles
- Scaffolded support
- Practice with feedback

### 10. Learning Pathway Visualizer
Maps your learning journey:
- Prerequisite identification
- Milestone tracking
- Resource recommendations
- Time estimates

### 11. Misconception Identifier
Finds and corrects wrong understandings:
- Common misconception database
- Diagnosis of errors
- Correction strategies

### 12. Assignment Difficulty Estimator
Analyzes assignments for:
- Difficulty rating (⭐ to ⭐⭐⭐⭐⭐)
- Time estimates by task type
- Strategic approach planning

### 13. Topic Exploration Guide
Guides intellectual exploration:
- Topic mapping
- Key questions to explore
- Historical context
- Resource recommendations

### 14. Problem-Solving Process Coach
Teaches structured approaches:
- Polya's 4-Step Method
- Scientific Method
- Design Thinking
- Root Cause Analysis

### 15. Conceptual Understanding Checker
Tests deep vs surface understanding:
- Feynman test questions
- Application challenges
- Connection mapping
- Level assessment

## 📁 Project Structure

```
ollama-learning-tools/
├── main.py                      # Main menu interface
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── tools/
    ├── __init__.py
    ├── base.py                  # Shared utilities
    ├── adaptive_quiz.py         # Tool 1
    ├── learning_style.py        # Tool 2
    ├── concept_simplifier.py    # Tool 3
    ├── retention_analyzer.py    # Tool 4
    ├── study_guide.py           # Tool 5
    ├── lab_protocol.py          # Tool 6
    ├── concept_linker.py        # Tool 7
    ├── debate_simulator.py      # Tool 8
    ├── tutoring_system.py       # Tool 9
    ├── pathway_visualizer.py    # Tool 10
    ├── misconception_id.py      # Tool 11
    ├── difficulty_estimator.py  # Tool 12
    ├── topic_explorer.py        # Tool 13
    ├── problem_coach.py         # Tool 14
    └── understanding_checker.py # Tool 15
```

## ⚙️ Configuration

Change the default model in `tools/base.py`:
```python
DEFAULT_MODEL = "llama3.2"  # Change to your model
```

## 📝 License

MIT License - Free to use and modify!

---

**Happy Learning! 📚**
