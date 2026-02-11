import openai

openai.api_key = "YOUR_API_KEY"

def evaluate_answer(question, answer):

    prompt = f"""
    Question: {question}
    Answer: {answer}

    Give:
    Score out of 10
    Strengths
    Improvements
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']
