"""
AI AGENT: Analyzes a test failure / error log and suggests likely root
cause category + next steps.

WHY THIS MATTERS FOR THE JOB:
The JD asks to "review and understand product code and provide insight
on defects and root causes." In real QA work, when a test fails, the
first job is triage: is this a real product bug, a flaky test, an
environment/config issue, or a test-data problem? This script automates
a first-pass triage using an LLM, which a QA engineer then verifies -
same AI-assisted workflow pattern as the test-case generator.

HOW IT WORKS:
1. Take a failure log/error message as input
2. Ask the model to classify it into a root-cause category
3. Ask for suggested next steps
4. Save the analysis as a documented artifact
"""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def triage_failure(error_log: str) -> str:
    """
    Sends a failure/error log to the model and returns a structured
    root-cause triage: category, likely cause, suggested next step.
    """
    prompt = f"""You are a senior QA engineer triaging a test failure.
Analyze the error log below and respond in this exact format:

Category: <one of: Environment/Setup Issue, Flaky Test, Product Defect, Test Data/Config Issue, Dependency/Version Issue>
Likely Root Cause: <1-2 sentence explanation>
Suggested Next Step: <1-2 sentence actionable recommendation>
Confidence: <High/Medium/Low>

Error log:
{error_log}"""

    interaction = client.interactions.create(
        model="gemini-3.5-flash",
        input=prompt,
    )
    return interaction.output_text


if __name__ == "__main__":
    # Real example - the actual wheel build failure hit while setting up this project
    sample_error = (
        "ERROR: Failed to build installable wheels for some pyproject.toml "
        "based projects\n"
        "  Building wheel for greenlet (pyproject.toml) ... error\n"
        "  note: This error originates from a subprocess, and is likely not "
        "a problem with pip.\n"
        "Running on Python 3.14.6"
    )

    print("Analyzing failure...\n")
    result = triage_failure(sample_error)
    print(result)

    with open("defect_triage_output.txt", "w") as f:
        f.write("ERROR LOG:\n")
        f.write(sample_error + "\n\n")
        f.write("AI TRIAGE ANALYSIS:\n")
        f.write(result)

    print("\nSaved to defect_triage_output.txt")
