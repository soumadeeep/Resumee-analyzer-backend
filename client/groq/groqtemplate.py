from .groqclient import client
def generate_groq_response(messages):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages = [
        {
         "role": "system",
         "content": "You are a senior technical recruiter. Be strict and objective."
        },
       {
         "role": "user",
         "content": messages
        }
      ]
    )
    return response.choices[0].message.content