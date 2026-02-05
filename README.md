# Career Planner AI

A Python-based career planning assistant that helps users create personalized career roadmaps and learning schedules using AI technology.

## Features

- **Goal Setting**: Define your career objectives and target profession
- **AI-Powered Roadmap**: Automatically generates step-by-step career development plans
- **Weekly Scheduling**: Breaks down the roadmap into manageable weekly tasks
- **Resource Recommendations**: Searches for relevant courses, tutorials, and learning materials
- **Progress Tracking**: Saves user goals and progress data for continuous improvement

## Technologies Used

- **LangChain**: Framework for building LLM-powered applications
- **OpenAI GPT-4**: Advanced language model for intelligent career guidance
- **DuckDuckGo Search**: Web search integration for finding learning resources
- **Python 3.8+**: Core programming language

## Project Structure

```
project_12/
├── agents/
│   ├── career_goal_agent.py      # AI agent for career roadmap generation
│   └── task_scheduler_agent.py   # Weekly task scheduler
├── memory/
│   └── user_memory.py             # User data persistence
├── tools/
│   └── suggestion_tool.py         # Web search for learning resources
├── main.py                        # Main application entry point
├── requirements.txt               # Python dependencies
└── .env                          # Environment variables (not tracked)
```

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/HYazvunk/career-planner-ai.git
   cd career-planner-ai
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Usage

Run the main application:

```bash
python main.py
```

The program will guide you through:
1. Entering your target career goal
2. Viewing your personalized career roadmap
3. Receiving a 4-week task schedule
4. Searching for relevant learning resources

## Example Output

```
==================================================
Career Planner
==================================================

Target profession: Data Scientist

==================================================
Your Roadmap:
==================================================
{
  "steps": [
    "Learn Python programming fundamentals",
    "Study statistics and probability",
    "Master data analysis libraries (Pandas, NumPy)",
    ...
  ]
}

4-Week Plan:
==================================================
{
  "Week 1": [
    {
      "task": "Learn Python programming fundamentals",
      "start_date": "2026-02-05",
      "completed": false
    }
  ],
  ...
}
```

## Configuration

- **Model**: Default uses GPT-4 (configurable in `career_goal_agent.py`)
- **Schedule Duration**: Default 4 weeks (configurable in `main.py`)
- **Search Results**: Default 5 resources (configurable in `suggestion_tool.py`)

## Data Storage

- `memory.json`: Stores user goals and progress
- `schedule.json`: Saves the generated weekly schedule

## Requirements

- Python 3.8 or higher
- OpenAI API key
- Internet connection (for AI model and web search)

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is open source and available under the MIT License.

## Contact

For questions or feedback, please open an issue on GitHub.

---

**Note**: This application requires an OpenAI API key to function. Make sure you have sufficient API credits before use.
