"""
AI AGENT: Auto-generates draft test cases from a plain-English requirement.

WHY THIS MATTERS FOR THE JOB:
The JD asks for using AI to "create AI agents for automating workflows."
This script is a small but real example: instead of a human manually
writing every test case from a spec document, this script sends the
requirement text to an LLM and gets back structured draft test cases -
which a QA engineer then reviews and refines.

NOTE ON PROVIDER: this demo uses Google's Gemini API (free tier, no
billing required) instead of Claude, purely for cost reasons while
building the portfolio. The pattern - prompt an LLM, get structured
test case output - is identical to how you'd call Claude's API; only
the client setup and one method call differ.

HOW IT WORKS:
1. Load the API key from .env (never hardcoded)
2. Send a requirement description + instructions to the model
3. The model responds with structured test case suggestions
4. We save that output to a file, so it becomes a documented artifact
"""

import os
from dotenv import load_dotenv
from google import genai

# Load variables from .env into this script's environment
load_dotenv()

# The new google-genai SDK reads GEMINI_API_KEY automatically from the
# environment if it's set - but we pass it explicitly for clarity.
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_test_cases(requirement: str) -> str:
    """
    Sends a requirement description to the model and returns
    its suggested test cases as plain text.
    """
    prompt = f"""You are a QA engineer. Given this requirement,
write 5 concise test cases covering positive, negative, and edge cases.
Format each as: Title | Steps | Expected Result

Requirement: {requirement}"""

    interaction = client.interactions.create(
        model="gemini-3.5-flash",
        input=prompt,
    )
    return interaction.output_text


if __name__ == "__main__":
    # Example requirement - similar in spirit to what a real spec doc might say
    requirement = (
        "The login page should allow a user to log in with a valid "
        "username and password. If the password is incorrect, an error "
        "message should be shown. Accounts can also be locked by an admin, "
        "in which case login should be blocked with a specific message."
    )

    print("Sending requirement to Gemini...\n")
    result = generate_test_cases(requirement)

    print(result)

    # Save the output as a documented artifact - this is what you'd
    # show in an interview or link in your README.
    with open("generated_test_cases.txt", "w") as f:
        f.write("REQUIREMENT:\n")
        f.write(requirement + "\n\n")
        f.write("AI-GENERATED TEST CASES:\n")
        f.write(result)

    print("\nSaved to generated_test_cases.txt")
