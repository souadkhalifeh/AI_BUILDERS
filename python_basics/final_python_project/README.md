# Final Python Project — Smart Quiz & Assessment System

Congratulations! You've reached the final project of the Python module. 🚀

Now it's time to bring everything together and build a complete application independently.

## Project Overview

Imagine you are building an assessment system for an AI learning platform.
The platform needs a system that allows students to take quizzes, receive scores, review their mistakes, and track their performance across different topics.
Your task is to build this system using pure Python and Object-Oriented Programming.

## Part 1 — Question Management

Create a question bank containing at least 15 questions distributed across three categories:

- Python
- Artificial Intelligence
- Programming Logic

Each category should contain at least five questions.

Your system should support two types of questions:
- Multiple-choice questions.
- True or False questions.

Each question should contain:

- A question ID.
- The question text.
- The category.
- The difficulty level: Easy, Medium, or Hard.
- The available answer options.
- The correct answer.
- An explanation of the correct answer.

Make sure every category contains both question types.

## Part 2 — Student Management

Your system should allow students to:
1. Register using their name and a unique student ID.
2. Access their profile using their student ID.
3. View their personal information.
4. View their previous quiz attempts.

Each student should have an independent assessment history.
The system should prevent duplicate student IDs and handle invalid IDs.

## Part 3 — Taking a Quiz

Allow students to:
1. Select a quiz category.
2. View the available questions in that category.
3. Answer each question individually.
4. Submit their answers.
5. Receive their final results.

Your system should:
- Validate user answers.
- Handle uppercase and lowercase inputs where appropriate.
- Prevent invalid answers.
- Keep track of correct and incorrect answers.
- Store the completed quiz attempt in the student's history.

## Part 4 — Scoring System

Questions should have different point values based on their difficulty:
| Difficulty | Points |
|---|---:|
| Easy | 1 |
| Medium | 2 |
| Hard | 3 |

After completing a quiz, calculate and display:
- Total number of questions.
- Number of correct answers.
- Number of incorrect answers.
- Total points earned.
- Maximum possible points.
- Final percentage.
- Assessment result.

Use the following grading system:

| Percentage | Result |
|---|---|
| 90% and above | Excellent |
| 75% to below 90% | Very Good |
| 60% to below 75% | Passed |
| Below 60% | Needs Improvement |

The final percentage should be calculated using the points earned divided by the maximum possible points, multiplied by 100.

## Part 5 — Answer Review

After completing a quiz, allow students to review their incorrect answers.
For each incorrect answer, display:
- The original question.
- The student's answer.
- The correct answer.
- An explanation of the correct answer.

If the student answered every question correctly, display a congratulatory message.

## Part 6 — Personalized Recommendations

Based on the student's quiz performance, generate simple learning recommendations.

For example:
- If the student scores below 60% in Python, recommend reviewing Python fundamentals.
- If the student scores below 60% in Artificial Intelligence, recommend reviewing basic AI concepts.
- If the student scores below 60% in Programming Logic, recommend practicing problem-solving exercises.
- If the student scores between 60% and 90%, recommend additional practice in the selected category.
- If the student scores 90% or above, recommend moving to more advanced topics.

These recommendations should be generated using predefined rules, not an AI model.

## Part 7 — Performance Tracking

Allow students to view a performance report containing:
- Total number of quizzes completed.
- Average percentage across all completed quizzes.
- Highest quiz percentage.
- Lowest quiz percentage.
- Unique categories attempted.
- Average percentage for each attempted category.
- Strongest category.
- Weakest category.

Use appropriate data structures, loops, conditions, and list comprehensions to calculate these results.
Handle situations where a student has not completed any quizzes.

## Part 8 — Interactive Menu

Your application should provide an interactive menu.

### Main Menu

```text
1. Register a new student
2. Access student profile
3. Exit
```

### Student Menu

```text
1. Take a quiz
2. View quiz history
3. View performance report
4. View learning recommendations
5. View profile
6. Return to main menu
```

The application should continue running until the user chooses to exit.
Make sure your program handles invalid menu choices and empty inputs without crashing.

## Part 9 — Object-Oriented Programming Requirements

Your project must be implemented using OOP.
Your system should include at least the following classes:

### Question

Represents a general question and contains the attributes and methods shared by all question types.

### MultipleChoiceQuestion

Inherits from the Question class and implements multiple-choice question behavior.

### TrueFalseQuestion

Inherits from the Question class and implements True or False question behavior.

### Student

Represents a student and manages their personal information, quiz history, and performance.

### Quiz

Manages questions, answers, scoring, and assessment results.

### AssessmentSystem

Manages student registration, question categories, menus, and the overall application.
You may add additional classes if needed.

Your implementation must demonstrate the four pillars of OOP:
- **Encapsulation:** Organize and manage internal data through appropriate methods.
- **Inheritance:** Create specialized question types from a shared parent class.
- **Polymorphism:** Allow different question types to display and validate answers differently through a common interface.
- **Abstraction:** Provide simple methods for interacting with the system without exposing unnecessary implementation details.

Use constructors, instance attributes, methods, and `super()` where appropriate.
You are responsible for designing the attributes and methods of each class.

## Bonus Challenges

If you want to challenge yourself further, implement one or more of the following features:

### 1. Leaderboard

Display registered students ranked by their average quiz percentage. Include only students who have completed at least one quiz.

### 2. Custom Quiz

Allow students to select a category and difficulty level before starting a quiz.

### 3. Question Management

Add an administrator menu that allows an administrator to add, update, remove, and display questions.

### 4. Retry Incorrect Questions

Allow students to retake only the questions they answered incorrectly in a previous attempt. Store the retry as a separate assessment.

## Testing Requirements

Before submitting your project, test the following scenarios:
- Registering multiple students.
- Registering a duplicate student ID.
- Accessing a nonexistent student profile.
- Entering invalid menu options.
- Entering invalid quiz answers.
- Completing a quiz with all correct answers.
- Completing a quiz with all incorrect answers.
- Completing multiple quizzes in different categories.
- Viewing the performance of a student who has not taken any quizzes.
- Confirming that different students have independent quiz histories.
- Selecting a category or difficulty with no available questions, if applicable.

Your program should handle these scenarios correctly.

## Technical Requirements

- Use pure Python.
- Do not use external libraries or frameworks.
- Use Object-Oriented Programming.
- Use meaningful variable, class, and method names.
- Avoid unnecessary code duplication.
- Organize your code into reusable functions and methods.
- Add comments where necessary.
- Do not use databases, APIs, or file handling.
- Make sure you understand every line of your implementation.

All data can be stored in memory during program execution. It is expected that the data will be lost when the application closes.

## Submission Requirements

Upload your completed project to GitHub.

Your repository should include:
- The complete Python source code or Jupyter Notebook.
- A README.md file.
- A project description.
- Instructions on how to run the application.
- A description of the implemented features.
- Examples or screenshots of the application output.
- A brief explanation of how you applied the four pillars of OOP.
- A section explaining the limitations of your system and possible future improvements.

## Before You Start

Do not start coding immediately.

First:

1. Understand the problem.
2. Identify the required classes.
3. Define the responsibilities of each class.
4. Identify the required attributes and methods.
5. Plan how the classes will interact.
6. Break the project into smaller tasks.
7. Implement and test each component separately.
8. Combine everything into a complete application.
