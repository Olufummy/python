import google.generativeai as genai

API_KEY ="AIzaSyAg21piA_5BtYBwGhyOsmjNzJl33vDKmqk"
genai.configure(api_key=API_KEY)    

model = genai.GenerativeModel.get("gemini-1.5-pro")
chat = model.start_chat()

print("Welcome to the Gemini Chatbot!")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    response = chat.send_message(user_input)
    print("Gemini: " + response.text)