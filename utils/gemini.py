from ollama import chat

def analyze_resume(system_prompt, job_description, resume_text):

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"""
Job Description:
{job_description}

Resume:
{resume_text}
"""
            }
        ]
    )

    return response["message"]["content"]