from dotenv import load_dotenv
from groq import Groq
import os

def get_recommendation(roll_no,name,marks,subject,attendance):
    load_dotenv()                             
    api_key = os.getenv("GROQ_API_KEY") 
    print("API key loaded successfully") 
    #creating groq client
    client = Groq(api_key=api_key)  
    prompt=f"Hey, my student {name} scored {marks} in {subject} with {attendance} attendance. What should she do?"  
    print("Sending request to Groq...") 
    #sending message to AI
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # AI model to use
        messages=[
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": prompt}
        ]
    )
    print("Response received!")
    return response.choices[0].message.content   
