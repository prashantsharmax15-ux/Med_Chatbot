from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)
def chatbot(user_input):
    print("Chatbot:Hi! I am your simple Chatbot. Type 'bye' to end the conversation.")
    if user_input.lower() == "bye":
        return "Chatbot:Goodbye! Have a nice day!"
        
    elif "hello" in user_input.lower() or "hi" in user_input.lower(): 
        return "Chatbot:Hello! How can I help you today?"
    elif "how are you" in user_input.lower():
        return "Chatbot:I'm just code,but I'm doing well! Thanks for asking."

    elif "help" in user_input.lower() :
        return "Chatbot:I can help you .try saying 'hello' or 'how are you'"
    
    elif "hotel booking" in user_input.lower():
        return  "Chatbot:price=6000 for 1 night at sahara hotel"
    
    elif "medicine" in user_input.lower():
        return "Chatbot:took rest and eat reqired medicines"

    elif "school" in user_input.lower():
        return "you are from spm svm ic school"
    
    elif "library book" in user_input.lower():
        return "Chatbot:atomic habits,meditation book,python programming book etc"

    elif "sideeffect" in user_input.lower():
        return "Chatbot:common side effects may include nausea, vomiting, diarrhea, and stomach pain."

    elif "omg" in user_input.lower():
        return "Chatbot:OMG! That's amazing!"

    elif "appointment" in user_input.lower():
        return "Chatbot:your appointment is scheduled for tomorrow at 10 AM."

    elif "EMERGENCY" in user_input.lower():
        return "Chatbot:emergency number is 112"

    elif "sleep" in user_input.lower():
        return "Chatbot:try to sleep at least 7-8 hours per night and maintain a consistent sleep schedule."

    elif "library book" in user_input.lower():
        return "Chatbot:atomic habits,meditation book,python programming book etc"

    elif "canteen" in user_input.lower():
        return "Chatbot:today's menu includes pasta, salad, and grilled paneer."

    elif "anime" in user_input.lower():
        return "Chatbot:do you like anime? you can watch 'Naruto', 'One Piece', 'Attack on Titan', and 'death note'."

    elif "tv show" in user_input.lower():
        return "Chatbot:do you like tv show? you can watch 'TMKOC', 'The Big Bang Theory', 'Game of Thrones', and 'The Office'."

    elif "library book" in user_input.lower():
        return "Chatbot:atomic habits,meditation book,python programming book etc"

    elif "thank you" in user_input.lower():
        return "Chatbot:You're welcome! Is there anything else I can help you with?"

    elif "game" in user_input.lower():
        return "Chatbot:do you like games? you can play 'chess', 'sudoku', 'Ludo', and 'bat ball'."

    elif "weather" in user_input.lower():
        return "Chatbot:The current weather is sunny with a temperature of 25°C."

    elif "health" in user_input.lower():
        return "Chatbot:maintain a balanced diet, exercise regularly, and get enough sleep to stay healthy."

    elif "laptop" in user_input.lower():
        return "Chatbot:the price of an average laptop is 50000"

    elif "college" in user_input.lower():
        return "Chatbot:the name of my college is ABC College of Engineering and Technology"

    elif "CITY" in user_input.lower():
        return "Chatbot:the name of my city is saharanpur City"

    elif "name" in user_input.lower():
        return "Chatbot:My name is Chatbot. I'm here to assist you with any questions or information you need."

    else:
        return "Chatbot:Sorry, I didn't understand that. Can you please rephrase?"


@app.route("/")
def home():
    return send_from_directory('.','final.html')

@app.route("/chat",methods = ["POST"])
def chat():
    print("running")
    data = request.json
    user_message = data.get("message")
    response = chatbot(user_message)
    return jsonify({"response": response})

if __name__ == "__main__":
    print("Chatbot is running! Visit http://127.0.0.1:5000/ in your browswer")
    print("serving final.html file")
    app.run(debug = True)