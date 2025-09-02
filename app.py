import os
from flask import Flask, render_template, request
from openai import OpenAI

app = Flask(__name__)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        ingredients = request.form.get("ingredients")

        # Ask for a full recipe with steps
        prompt = f"I have {ingredients}. Suggest a simple recipe I can make, with step-by-step cooking instructions."

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful recipe assistant that explains step by step."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300
            )
            suggested_recipe = response.choices[0].message.content.strip()
        except Exception as e:
            suggested_recipe = f"Oops, something went wrong: {e}"

        return render_template("result.html", recipe=suggested_recipe, ingredients=ingredients)

    return render_template("index.html")

if __name__ == "__main__":
    app.run()
