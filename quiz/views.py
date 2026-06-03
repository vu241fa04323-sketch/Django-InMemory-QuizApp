from django.shortcuts import render, redirect

# Hardcoded questions - completely bypassing any SQL database!
QUIZ_DATA = [
    {
        'id': 1,
        'question': 'What is the correct extension of a Python file?',
        'options': ['.py', '.python', '.pyt', '.pyw'],
        'correct': '.py'
    },
    {
        'id': 2,
        'question': 'Which keyword is used to create a function in Python?',
        'options': ['function', 'def', 'fun', 'define'],
        'correct': 'def'
    },
    {
        'id': 3,
        'question': 'Which of the following is NOT a built-in database in Django?',
        'options': ['SQLite', 'PostgreSQL', 'MongoDB', 'MySQL'],
        'correct': 'MongoDB'
    }
]


def home(request):
    # Reset quiz data in session memory whenever they visit the home page
    request.session['score'] = 0
    request.session['current_question_index'] = 0
    return render(request, 'quiz/home.html')


def take_quiz(request):
    # Get current question index from memory
    index = request.session.get('current_question_index', 0)
    score = request.session.get('score', 0)

    # If all questions are answered, redirect to results page
    if index >= len(QUIZ_DATA):
        return redirect('results')

    current_question = QUIZ_DATA[index]

    if request.method == 'POST':
        selected_option = request.POST.get('option')

        # Check if the answer is correct
        if selected_option == current_question['correct']:
            request.session['score'] = score + 1

        # Move to the next question in memory
        request.session['current_question_index'] = index + 1
        return redirect('take_quiz')

    return render(request, 'quiz/quiz.html', {
        'question': current_question,
        'question_num': index + 1,
        'total_questions': len(QUIZ_DATA)
    })


def results(request):
    score = request.session.get('score', 0)
    total = len(QUIZ_DATA)
    return render(request, 'quiz/results.html', {'score': score, 'total': total})