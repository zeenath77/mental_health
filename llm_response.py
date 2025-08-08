import google.generativeai as genai

genai.configure(api_key="AIzaSyAxDkMEYnHKywuGsn1ufw_H7qn6uzQt-Z0")

model = genai.GenerativeModel(model_name="gemini")

def generate_response(message):
    try:
        response = model.generate_content(message)
        return response.text
    except:
        return "I'm here for you! Tell me more"
 