# UPSC Essay Evaluator - AI-Powered Essay Assessment Workflow

An intelligent UPSC essay evaluation system built with LangGraph and Groq AI that provides parallel multi-dimensional analysis of essays. Evaluates language quality, depth of analysis, and clarity of thought with detailed feedback and scoring.

## ✨ Features

- **Parallel AI Evaluation**: Three simultaneous AI assessments for comprehensive analysis
- **Multi-Dimensional Scoring**: Evaluates language quality, analytical depth, and clarity of thought
- **Detailed Feedback**: Structured feedback with scores (0-10) for each dimension
- **Final Synthesis**: Comprehensive overall evaluation combining all assessments
- **Visual Workflow**: ASCII graph visualization of the evaluation pipeline
- **Fast Execution**: Powered by Groq's high-speed LLM inference

## 🏗️ Architecture

The workflow uses LangGraph's StateGraph to orchestrate a fan-out/fan-in pattern:

```
START
  ├─→ evaluate_language ──┐
  ├─→ evaluate_analysis ──┼─→ final_evaluation → END
  └─→ evaluate_thought ───┘
```

## 📋 Prerequisites

- Python 3.8+
- Groq API Key (free tier available at [console.groq.com](https://console.groq.com))

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "UPSC Essay Workflow"
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## 💻 Usage

Run the evaluator with the sample essay:

```bash
python main.py
```

### Sample Output

```
============================================================
WORKFLOW GRAPH VISUALIZATION
============================================================
[ASCII graph visualization of the workflow]
============================================================

==================================================
UPSC ESSAY EVALUATION RESULTS
==================================================

📝 Language Quality Score: 8/10
Feedback: The essay demonstrates clear and concise language...

🔍 Analysis Depth Score: 7/10
Feedback: Good analysis of both advantages and challenges...

💭 Clarity of Thought Score: 8/10
Feedback: Well-structured argument with logical flow...

==================================================
⭐ OVERALL AVERAGE SCORE: 7.67/10
==================================================

📊 Final Evaluation:
[Comprehensive synthesized feedback]
```

## 🔧 Customization

### Modify the Essay

Edit the `initial_state` dictionary in `main.py`:

```python
initial_state = {
    'essay': """Your custom essay text here..."""
}
```

### Change the Model

Modify the model initialization:

```python
model = ChatGroq(
    model='llama-3.3-70b-versatile',  # or other Groq models
    temperature=0.7
)
```

Available Groq models:
- `llama-3.3-70b-versatile` (Default - Best balance)
- `llama-3.1-8b-instant` (Faster)
- `mixtral-8x7b-32768` (Longer context)

### Adjust Evaluation Criteria

Modify the prompts in evaluation functions:
- `evaluate_language()` - Language quality assessment
- `evaluate_analysis()` - Analytical depth assessment
- `evaluate_thought()` - Clarity of thought assessment

## 📦 Dependencies

- **LangGraph**: Workflow orchestration
- **LangChain**: LLM framework
- **Groq**: High-speed LLM inference
- **Pydantic**: Structured output validation
- **python-dotenv**: Environment variable management

## 🎯 Use Cases

- UPSC essay practice and evaluation
- Academic writing assessment
- Content quality analysis
- Educational feedback systems
- Writing improvement tracking

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add new evaluation dimensions
- Improve prompts
- Add export features (PDF/JSON reports)
- Create web interface
- Add batch processing capabilities

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [Groq](https://groq.com)
- Inspired by UPSC essay evaluation standards

## 📞 Support

For issues or questions, please open an issue on GitHub.

---

**Happy Essay Writing! 📝✨**
