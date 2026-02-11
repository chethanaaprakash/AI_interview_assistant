import openai

openai.api_key = "YOUR_API_KEY"

def generate_questions(role, resume_text):

    prompt = f"""
    Generate 5 interview questions for a {role} candidate.
    Resume Content:
    {resume_text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']