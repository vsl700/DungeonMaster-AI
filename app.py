import os
from flask import Flask, render_template, request
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

SYSTEM_PROMPT = (
    "You're the storyteller in a Dungeon Master game. "
    "The game is about a lost wanderer (the user) who wakes up in a 'forbidden crypt'. "
    "Do not offer choices! Let the user figure it out for themself. "
)
model = genai.GenerativeModel('gemini-2.5-flash', system_instruction=SYSTEM_PROMPT)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    prompt = None
    if request.method == 'GET':
        prompt = "Where am I?"
    elif request.method == 'POST':
        prompt = request.form.get('user_choice')

    # Generate with AI
    response = model.generate_content(prompt)
    result = response.text
    prev_choice = prompt
    #result = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Quisque ut metus interdum urna consectetur tristique consectetur vel neque. Ut tincidunt eget libero eu tristique. Curabitur sollicitudin, magna nec gravida bibendum, lorem purus laoreet erat, id cursus mi augue sollicitudin ipsum. Nullam bibendum tortor quis felis egestas, quis suscipit lacus congue. Integer posuere eros sit amet tincidunt tincidunt. Donec tincidunt euismod neque, vel maximus leo vulputate gravida. Vestibulum eget ultricies mi. Aenean suscipit sapien nec odio porttitor pulvinar. Donec a ante vel felis pellentesque lobortis. Sed id accumsan magna, interdum facilisis massa. Donec semper dolor ac nulla hendrerit, a imperdiet ante iaculis. Praesent tempus, orci et accumsan dictum, velit metus euismod lorem, vel fringilla felis risus in sapien. Aliquam placerat purus nec fringilla tincidunt. "
    return render_template('index.html', prev_choice=prev_choice, result=result)

if __name__ == '__main__':
    app.run(debug=True)