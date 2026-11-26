import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from openai import APIConnectionError, APIError, AuthenticationError, OpenAI, RateLimitError

# Load environment variables from the .env file (such as OPENAI_API_KEY)
load_dotenv()

app = Flask(__name__)

# Minimum number of characters required for a meaningful summary
MIN_TEXT_LENGTH = 30

# Instructions for each summary length option
LENGTH_PROMPTS = {
    "short": (
        "Summarize the following study material in approximately 2 to 3 clear, "
        "simple sentences. Focus only on the main idea."
    ),
    "medium": (
        "Summarize the following study material in simple English. "
        "Provide 1 short paragraph explaining the main idea, followed by "
        "3 important bullet points."
    ),
    "detailed": (
        "Summarize the following study material in simple English. "
        "Provide 2 short paragraphs explaining the concepts clearly, followed by "
        "5 important bullet points."
    ),
}


@app.route("/")
def home():
    """Render the main StudyLite web page."""
    return render_template("index.html")


@app.route("/summarize", methods=["POST"])
def summarize():
    """Receive text and length from the frontend, call OpenAI, and return a summary."""
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    length = (data.get("length") or "medium").strip().lower()

    # 1. Validate that the user entered text
    if not text:
        return jsonify({"error": "Please paste some text before clicking Summarize."}), 400

    # 2. Validate that the text is long enough to summarize
    if len(text) < MIN_TEXT_LENGTH:
        return (
            jsonify(
                {
                    "error": (
                        f"Your text is too short. Please enter at least {MIN_TEXT_LENGTH} "
                        "characters so the AI can create a useful summary."
                    )
                }
            ),
            400,
        )

    # 3. Validate the selected summary length
    if length not in LENGTH_PROMPTS:
        length = "medium"

    # 4. Check that the OpenAI API key is configured
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key or api_key == "your_openai_api_key_here":
        return (
            jsonify(
                {
                    "error": (
                        "OpenAI API key is missing. Please add your real OPENAI_API_KEY "
                        "inside the .env file and restart the server."
                    )
                }
            ),
            500,
        )

    # 5. Send the text to the OpenAI Large Language Model
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are StudyLite, a helpful AI study assistant for university students. "
                        "Identify the main ideas, remove unnecessary repetition, preserve key facts, "
                        "and write in clear, simple English."
                    ),
                },
                {
                    "role": "user",
                    "content": f"{LENGTH_PROMPTS[length]}\n\nText to summarize:\n{text}",
                },
            ],
            temperature=0.3,
        )

        summary = response.choices[0].message.content.strip()
        return jsonify({"summary": summary})

    except AuthenticationError:
        return (
            jsonify(
                {
                    "error": (
                        "Your OpenAI API key is invalid or expired. "
                        "Please check your .env file."
                    )
                }
            ),
            401,
        )
    except APIConnectionError:
        return (
            jsonify(
                {
                    "error": (
                        "Could not connect to OpenAI. Please check your internet connection "
                        "and try again."
                    )
                }
            ),
            503,
        )
    except RateLimitError:
        return (
            jsonify(
                {
                    "error": (
                        "OpenAI rate limit or quota reached. Please wait a moment or check "
                        "your OpenAI account billing/credits."
                    )
                }
            ),
            429,
        )
    except APIError:
        return (
            jsonify(
                {
                    "error": (
                        "OpenAI returned an error while processing your request. "
                        "Please try again in a few seconds."
                    )
                }
            ),
            502,
        )
    except Exception:
        return (
            jsonify(
                {
                    "error": "Something unexpected went wrong on the server. Please try again."
                }
            ),
            500,
        )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
