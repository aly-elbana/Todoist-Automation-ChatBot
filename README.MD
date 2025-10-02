# Todo Chat Bot

A modern AI-powered task management assistant that helps you manage your tasks using Todoist API and Google Gemini AI. The bot supports both English and Arabic languages with natural language processing.

## Features

- **Smart Task Management**: Add, edit, delete, and complete tasks using natural language
- **Bilingual Support**: Works in both English and Arabic (Egyptian dialect)
- **Natural Language Processing**: Understands natural language deadlines and task descriptions
- **AI-Powered**: Uses Google Gemini AI for intelligent task management
- **Todoist Integration**: Seamlessly integrates with your Todoist account
- **Modern Architecture**: Clean, object-oriented code with proper type hints

## Quick Start

### Prerequisites

- Python 3.8 or higher
- Todoist account and API key
- Google Gemini API key

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/todo-chat-bot.git
   cd todo-chat-bot
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the project root:

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   TODOIST_API_KEY=your_todoist_api_key_here
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
todo-chat-bot/
├── main.py                 # Main application entry point
├── tools.py               # Todoist API tools and functions
├── system_prompt.py       # AI assistant system prompt
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── README.md             # Project documentation
└── .env                  # Environment variables (create this)
```

### File Descriptions

- **`main.py`**: Contains the main `TodoChatBot` class and application logic
- **`tools.py`**: LangChain tools for Todoist API interactions (add, delete, complete, show tasks)
- **`system_prompt.py`**: Defines the AI assistant's behavior and personality
- **`requirements.txt`**: Lists all required Python packages with versions
- **`.gitignore`**: Specifies files and directories to ignore in version control

## 🛠️ Usage

Once the application is running, you can interact with the bot using natural language:

### English Examples

- "Add a task to buy groceries tomorrow at 2pm"
- "Show me all my tasks"
- "Complete the gym task"
- "Delete the meeting task"

### Arabic Examples

- "زودلي اني نازل اجيب اكل بكره"
- "وريني كل التودوز"
- "روحت الجيم خلاص علم عليها صح"
- "الاجتماع اتلغي امسح التودو بتاعته"

## 🔧 Configuration

### Environment Variables

| Variable          | Description           | Required |
| ----------------- | --------------------- | -------- |
| `GEMINI_API_KEY`  | Google Gemini API key | Yes      |
| `TODOIST_API_KEY` | Todoist API key       | Yes      |

### Getting API Keys

1. **Google Gemini API Key**:

   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Copy the key to your `.env` file

2. **Todoist API Key**:
   - Go to [Todoist Settings](https://todoist.com/prefs/integrations)
   - Copy your API token
   - Add it to your `.env` file

## Architecture

The application follows a clean, modular architecture:

- **Main Class**: `TodoChatBot` handles the core application logic
- **Tools Module**: Contains all Todoist API interactions
- **System Prompt**: Defines AI assistant behavior and personality
- **Type Hints**: Full type annotation for better code maintainability
