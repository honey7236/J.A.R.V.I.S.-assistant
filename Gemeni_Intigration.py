from google import genai

def aiprocess(command):
    client = genai.Client(api_key="AIzaSyBaQePyXenpJW9cjvg1HmwKQ8QHLVHVEhA")

    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents = f"Act like Jarvis and answer short briefly: {command}"
    )
    
    output = (response.text)
    return (output)