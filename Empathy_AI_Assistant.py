from textblob import TextBlob
import random



Educational_Suggestions = [
    "Try to plan short study sessions with breaks.",
    "Stay consistent, one step at a time!",
    "Focus on understanding, not memorizing."
]

Motivational_Responses = [
    "Keep believing in yourself!",
    "Every challenge helps you grow!",
    "You’ve got this!"
]

class EmpathyAssistant:
    def handle_user_input(self, user_input):
        blob = TextBlob(user_input)
        sentiment = blob.sentiment
        polarity = sentiment.polarity
        subjectivity = sentiment.subjectivity

        # Analyze topic
        if any(keyword in user_input for keyword in ["study", "course", "exam"]):
            response = random.choice(Educational_Suggestions)
        elif polarity < -0.2:
            response = "It sounds like you're going through a hard time. " + random.choice(Motivational_Responses)
        elif polarity > 0.2:
            response = "Great to hear positive vibes! " + random.choice(Motivational_Responses)
        else:
            response = random.choice(Motivational_Responses)

        return response  # 👈 Important!

# Example interaction
assistant = EmpathyAssistant()
user_input = input("You: ")
print("Empathy AI:", assistant.handle_user_input(user_input))
