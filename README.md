# Password Strength Analyzer

A modern, premium-looking web application to analyze the strength of your passwords. It calculates entropy, detects common patterns, and provides actionable suggestions to improve security.

![Screenshot](file:///C:/Users/Thushara/.gemini/antigravity/brain/e0874858-a18f-42f6-8209-4239103a7463/app_preview_1764627753434.png)

## Architecture Diagram (ER Diagram)

The following diagram illustrates the system architecture and data flow:

```mermaid
graph TD
    User[User] -->|Types Password| UI["Frontend UI (HTML/JS)"]
    UI -->|"POST /api/analyze"| API["Flask API"]
    API -->|"Calculate Entropy"| Entropy["Entropy Logic"]
    API -->|"Detect Patterns"| Patterns["Pattern Detection"]
    API -->|"Generate Suggestions"| Suggestions["Suggestion Logic"]
    Entropy --> Result["Analysis Result"]
    Patterns --> Result
    Suggestions --> Result
    Result -->|"JSON Response"| UI
    UI -->|"Display Score & Feedback"| User
```

## Features

- **Strength Score**: 0-100 score based on robust logic.
- **Entropy Calculation**: Shows the information entropy in bits.
- **Weakness Detection**: Identifies common words, repeats, and sequences.
- **Suggestions**: specific advice to make your password stronger.
- **Dark Mode UI**: Sleek, responsive design.
- **Privacy First**: Passwords are analyzed locally (or on your private server) and not stored.

## Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Python (Flask)

## Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd password-strength-analyzer
    ```

2.  **Set up a virtual environment**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install Flask
    ```

4.  **Run the application**:
    ```bash
    python app.py
    ```

5.  **Open in browser**:
    Navigate to `http://127.0.0.1:5000`

## Project Structure

- `app.py`: Flask application entry point.
- `analyzer.py`: Core logic for password analysis.
- `index.html`: Main user interface.
- `style.css`: Styling and animations.
- `script.js`: Frontend logic and API communication.
- `test_analyzer.py`: Unit tests for the analysis logic.
- `REPORT.md`: Detailed project report and architecture diagrams.

## License

MIT
