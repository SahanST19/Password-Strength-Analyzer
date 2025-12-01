# Password Strength Analyzer - Project Report

## 1. Introduction
The Password Strength Analyzer is a web-based application designed to evaluate the strength of user-provided passwords. It goes beyond simple length checks by calculating entropy, detecting common patterns, and providing actionable suggestions for improvement.

## 2. System Architecture

The system follows a client-server architecture:
- **Frontend**: HTML5, CSS3, and Vanilla JavaScript. It handles user input, sends requests to the backend, and displays results dynamically.
- **Backend**: Python with Flask. It exposes a REST API endpoint to process the password and return analysis data.

### Architecture Diagram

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

## 3. Data Flow

1.  **Input**: User enters a password in the input field.
2.  **Debounce**: The frontend waits for a short pause in typing (300ms) to avoid unnecessary API calls.
3.  **Request**: `script.js` sends a POST request to `http://localhost:5000/api/analyze` with the password in the JSON body.
4.  **Processing**:
    *   `analyzer.py` calculates the bit entropy based on character set size and length.
    *   It checks for regex patterns (repeats, sequences, common words).
    *   It generates a list of suggestions based on missing character types or detected weaknesses.
    *   It computes a final score (0-100).
5.  **Response**: The backend returns a JSON object containing the score, entropy, weaknesses, and suggestions.
6.  **Visualization**: The frontend updates the score circle, displays the entropy value, and lists weaknesses and suggestions.

### Flowchart

```mermaid
flowchart TD
    Start([Start]) --> Input[/User Inputs Password/]
    Input --> CheckEmpty{Is Empty?}
    CheckEmpty -- Yes --> HideResults[Hide Results]
    CheckEmpty -- No --> Debounce[Wait 300ms]
    Debounce --> API_Call[Call /api/analyze]
    API_Call --> Backend_Start([Backend Processing])
    
    Backend_Start --> CalcEntropy[Calculate Entropy]
    CalcEntropy --> DetectWeak[Detect Weaknesses]
    DetectWeak --> GenSuggest[Generate Suggestions]
    GenSuggest --> CalcScore[Calculate Score]
    CalcScore --> ReturnJSON[Return JSON]
    
    ReturnJSON --> UpdateUI[Update Frontend UI]
    UpdateUI --> End([End])
```

## 4. Key Features
- **Real-time Analysis**: Instant feedback as the user types.
- **Entropy Calculation**: Scientifically grounded strength estimation.
- **Pattern Recognition**: Detects "123456", "password", repeats, and sequences.
- **Visual Feedback**: Color-coded score meter (Red/Yellow/Green).
- **User Convenience**: Show/Hide password toggle and Copy to Clipboard button.

## 5. Technology Stack
- **Backend**: Python 3, Flask
- **Frontend**: HTML, CSS, JavaScript
- **Testing**: Python `unittest`

## 6. Future Enhancements
- Integration with a breached password database (e.g., Have I Been Pwned).
- Support for passphrase analysis.
- Mobile app version.
