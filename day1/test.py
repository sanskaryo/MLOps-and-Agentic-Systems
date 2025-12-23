
# gemini_api_key = os.getenv("GEMINI_API_KEY")

# response = client.models.generate_content(
#     model="gemini-3-flash-preview",
#     contents="Explain how AI works in a few words",
# )

# print(response.text)


from google import genai
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
load_dotenv()
app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def instant():
    # Initialize the Google GenAI Client
    client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"]) 
    message = """
You are on a website that has just been deployed to production for the first time!
Please reply with an enthusiastic announcement to welcome visitors to the site, explaining that it is live on production for the first time!
"""

    response = client.models.generate_content(model="gemini-3-flash-preview", contents=message)
    reply = response.text.replace("\n", "<br/>")
    html = f"<html><head><title>Live in an Instant!</title></head><body><p>{reply}</p></body></html>"
    return html