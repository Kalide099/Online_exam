"""
Online Exam System - Main Application
A simple web-based examination system built with Flask
"""

from flask import Flask, render_template, request, session, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)
# Secret key should be set via environment variable in production
app.secret_key = os.environ.get('SECRET_KEY', 'online-exam-secret-key-change-in-production')

# Path to questions database
QUESTIONS_FILE = os.path.join('data', 'questions.json')


def load_questions():
    """Load questions from JSON file"""
    try:
        with open(QUESTIONS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def calculate_score(answers, questions):
    """Calculate exam score based on user answers"""
    score = 0
    total = len(questions)
    results = []
    
    for i, question in enumerate(questions):
        question_num = str(i)
        user_answer = answers.get(question_num, '')
        correct_answer = question['correct_answer']
        is_correct = user_answer == correct_answer
        
        if is_correct:
            score += 1
        
        results.append({
            'question': question['question'],
            'user_answer': user_answer,
            'correct_answer': correct_answer,
            'is_correct': is_correct,
            'options': question['options']
        })
    
    percentage = (score / total * 100) if total > 0 else 0
    return score, total, percentage, results


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/start_exam', methods=['POST'])
def start_exam():
    """Start a new exam"""
    student_name = request.form.get('student_name', '').strip()
    
    if not student_name:
        return redirect(url_for('index'))
    
    # Store student name in session
    session['student_name'] = student_name
    session['start_time'] = datetime.now().isoformat()
    
    # Load questions
    questions = load_questions()
    session['total_questions'] = len(questions)
    
    return redirect(url_for('exam'))


@app.route('/exam')
def exam():
    """Display exam questions"""
    if 'student_name' not in session:
        return redirect(url_for('index'))
    
    questions = load_questions()
    
    if not questions:
        return "No questions available. Please contact administrator."
    
    return render_template('exam.html', 
                         questions=questions,
                         student_name=session['student_name'])


@app.route('/submit_exam', methods=['POST'])
def submit_exam():
    """Submit exam and calculate results"""
    if 'student_name' not in session:
        return redirect(url_for('index'))
    
    # Get user answers
    answers = {}
    questions = load_questions()
    
    for i in range(len(questions)):
        answer = request.form.get(f'question_{i}', '')
        answers[str(i)] = answer
    
    # Calculate score
    score, total, percentage, results = calculate_score(answers, questions)
    
    # Store results in session
    session['score'] = score
    session['total'] = total
    session['percentage'] = percentage
    session['results'] = results
    session['end_time'] = datetime.now().isoformat()
    
    return redirect(url_for('results'))


@app.route('/results')
def results():
    """Display exam results"""
    if 'score' not in session:
        return redirect(url_for('index'))
    
    student_name = session.get('student_name', 'Student')
    score = session.get('score', 0)
    total = session.get('total', 0)
    percentage = session.get('percentage', 0)
    results_data = session.get('results', [])
    
    return render_template('results.html',
                         student_name=student_name,
                         score=score,
                         total=total,
                         percentage=percentage,
                         results=results_data)


@app.route('/reset')
def reset():
    """Reset session and return to home"""
    session.clear()
    return redirect(url_for('index'))


if __name__ == '__main__':
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    # Run the application
    # Note: For production, use a production WSGI server (e.g., gunicorn, uwsgi)
    # and disable debug mode
    debug_mode = os.environ.get('FLASK_DEBUG', 'True') == 'True'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
