# Online Exam System

A simple, easy-to-use web-based examination system built with Python Flask. This application allows students to take online exams and receive immediate feedback on their performance.

## Features

- 📝 **Interactive Exam Interface**: Clean and user-friendly web interface for taking exams
- ✅ **Automatic Grading**: Instant scoring and feedback after exam submission
- 📊 **Detailed Results**: Review answers with correct/incorrect indicators
- 🎯 **Flexible Question Management**: Easy-to-edit JSON-based question database
- 🔒 **Session Management**: Secure student session handling
- 💯 **Performance Metrics**: Score display with percentage calculations

## Requirements

- Python 3.7 or higher
- Flask 2.3.0
- Werkzeug 2.3.0

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Kalide099/Online_exam.git
cd Online_exam
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Enter your name and click "Start Exam"

4. Answer all questions and click "Submit Exam"

5. View your results and review your answers

## Project Structure

```
Online_exam/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── data/
│   └── questions.json      # Question database
├── templates/
│   ├── base.html          # Base template with styles
│   ├── index.html         # Home page
│   ├── exam.html          # Exam taking page
│   └── results.html       # Results display page
└── README.md              # This file
```

## Adding Questions

Questions are stored in `data/questions.json`. Each question follows this format:

```json
{
    "question": "Your question text here?",
    "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
    "correct_answer": "Option 2"
}
```

To add or modify questions:
1. Open `data/questions.json`
2. Add your questions following the format above
3. Save the file
4. Restart the application (if running)

## Customization

### Changing the Secret Key
For production use, change the secret key in `app.py`:
```python
app.secret_key = 'your-unique-secret-key-here'
```

### Modifying Port
To run on a different port, modify the last line in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change port number here
```

### Adjusting Pass Percentage
The results page shows different messages based on score:
- ≥70%: "Congratulations! You Passed!"
- ≥50%: "Good effort! Keep practicing!"
- <50%: "Keep studying! You can do better!"

Modify these thresholds in `templates/results.html`.

## Security Notes

⚠️ **Important**: This is a basic implementation suitable for learning and small-scale use. For production deployment:

1. Use environment variables for sensitive configuration
2. Implement proper user authentication
3. Add CSRF protection
4. Use HTTPS
5. Implement rate limiting
6. Add database backend instead of JSON files
7. Sanitize all user inputs

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

Kalide099

## Support

For issues, questions, or suggestions, please open an issue on GitHub.