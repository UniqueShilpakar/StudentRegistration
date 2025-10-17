from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from googlesearch import search  # <-- You forgot to import this

app = Flask(__name__)

@app.route("/bot", methods=["POST"])
def bot():
    # Get user message from Twilio
    user_msg = request.values.get('Body', '').lower()

    # Create Twilio response
    response = MessagingResponse()

    # Search query logic
    q = user_msg + " site:geeksforgeeks.org"  # Search only in GeeksforGeeks
    search_results = []

    # Perform Google search
    for i in search(q, tld='co.in', num=3, stop=3, pause=2):
        search_results.append(i)

    # Reply with results
    if search_results:
        msg = response.message(f"--- Results for '{user_msg}' ---")
        for result in search_results:
            response.message(result)
    else:
        response.message("Sorry, I couldn't find any results.")

    return str(response)

if __name__ == "__main__":
    app.run(debug=True)
