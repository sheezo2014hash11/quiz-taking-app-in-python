class QuizApp:

    def __init__(self):
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["1. Berlin", "2. Madrid", "3. Paris", "4. Rome"],
                "answer": 3
            },
            {
                "question": "What is 5 + 7?",
                "options": ["1. 10", "2. 12", "3. 14", "4. 15"],
                "answer": 2
            },
            {
                "question": "Which programming language is known as the language of AI?",
                "options": ["1. Python", "2. Java", "3. Ruby", "4. C"],
                "answer": 1
            }
        ]

        self.score = 0

    def display_menu(self):
        print("\n===== QUIZ APP MENU =====")
        print("1. Take Quiz")
        print("2. View Score")
        print("3. Exit")

    def take_quiz(self):
        print("\nStarting the Quiz...\n")

        self.score = 0

        for index, question_data in enumerate(self.questions, start=1):
            print(f"Question {index}: {question_data['question']}")

            for option in question_data["options"]:
                print(option)

            try:
                answer = int(input("Your answer (1-4): "))

                if answer == question_data["answer"]:
                    print("✅ Correct!\n")
                    self.score += 1
                else:
                    print("❌ Wrong answer.\n")

            except ValueError:
                print("Please enter a number between 1 and 4.\n")

        print("\nQuiz Finished!")
        print(f"Your Score: {self.score}/{len(self.questions)}")

    def view_score(self):
        print(f"\nCurrent Score: {self.score}/{len(self.questions)}")

    def run(self):
        while True:
            self.display_menu()

            try:
                choice = input("\nEnter your choice (1-3): ")

                if choice == "1":
                    self.take_quiz()

                elif choice == "2":
                    self.view_score()

                elif choice == "3":
                    print("Thank you for using Quiz App!")
                    break

                else:
                    print("Invalid choice. Please try again.")

            except ValueError:
                print("Please enter a valid number between 1 and 3.")


if __name__ == "__main__":
    app = QuizApp()
    app.run()