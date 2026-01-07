"""
Test script for Online Exam System
Tests core functionality without running the web server
"""

import json
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import load_questions, calculate_score

# Constants for test validation
FLOAT_TOLERANCE = 0.01  # Tolerance for floating-point comparisons

def test_load_questions():
    """Test loading questions from JSON"""
    print("Testing load_questions()...")
    questions = load_questions()
    
    assert len(questions) > 0, "Should load at least one question"
    assert 'question' in questions[0], "Question should have 'question' field"
    assert 'options' in questions[0], "Question should have 'options' field"
    assert 'correct_answer' in questions[0], "Question should have 'correct_answer' field"
    
    print(f"✓ Loaded {len(questions)} questions successfully")
    return questions

def test_calculate_score():
    """Test score calculation"""
    print("\nTesting calculate_score()...")
    
    # Sample questions
    questions = [
        {
            "question": "Test Q1",
            "options": ["A", "B", "C", "D"],
            "correct_answer": "B"
        },
        {
            "question": "Test Q2",
            "options": ["A", "B", "C", "D"],
            "correct_answer": "C"
        },
        {
            "question": "Test Q3",
            "options": ["A", "B", "C", "D"],
            "correct_answer": "A"
        }
    ]
    
    # Test all correct
    answers = {"0": "B", "1": "C", "2": "A"}
    score, total, percentage, results = calculate_score(answers, questions)
    assert score == 3, f"Expected score 3, got {score}"
    assert total == 3, f"Expected total 3, got {total}"
    assert percentage == 100.0, f"Expected 100%, got {percentage}%"
    print(f"✓ All correct: {score}/{total} = {percentage}%")
    
    # Test partial correct
    answers = {"0": "B", "1": "A", "2": "A"}
    score, total, percentage, results = calculate_score(answers, questions)
    assert score == 2, f"Expected score 2, got {score}"
    assert percentage == 66.67 or abs(percentage - 66.67) < FLOAT_TOLERANCE, f"Expected ~66.67%, got {percentage}%"
    print(f"✓ Partial correct: {score}/{total} = {percentage:.2f}%")
    
    # Test all wrong
    answers = {"0": "D", "1": "D", "2": "D"}
    score, total, percentage, results = calculate_score(answers, questions)
    assert score == 0, f"Expected score 0, got {score}"
    assert percentage == 0.0, f"Expected 0%, got {percentage}%"
    print(f"✓ All wrong: {score}/{total} = {percentage}%")
    
    # Test with missing answers
    answers = {"0": "B"}
    score, total, percentage, results = calculate_score(answers, questions)
    assert score == 1, f"Expected score 1, got {score}"
    assert len(results) == 3, "Should have results for all questions"
    print(f"✓ Missing answers handled: {score}/{total} = {percentage:.2f}%")

def test_question_structure():
    """Test that all questions have valid structure"""
    print("\nTesting question structure...")
    questions = load_questions()
    
    for i, q in enumerate(questions):
        assert isinstance(q['question'], str), f"Q{i+1}: question must be string"
        assert isinstance(q['options'], list), f"Q{i+1}: options must be list"
        assert len(q['options']) >= 2, f"Q{i+1}: must have at least 2 options"
        assert q['correct_answer'] in q['options'], f"Q{i+1}: correct answer must be in options"
    
    print(f"✓ All {len(questions)} questions have valid structure")

def main():
    """Run all tests"""
    print("=" * 50)
    print("Online Exam System - Test Suite")
    print("=" * 50)
    
    try:
        questions = test_load_questions()
        test_calculate_score()
        test_question_structure()
        
        print("\n" + "=" * 50)
        print("✓ All tests passed!")
        print("=" * 50)
        return 0
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == '__main__':
    sys.exit(main())
