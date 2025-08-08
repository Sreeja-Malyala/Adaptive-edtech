# from utils module, we are importing prompt_template module to use content_prompt variable

from utils.prompt_templates import content_prompt

def recommend_content(user_id):
    #Mock_Profile
    profile = {"level" : "beginner", "interests": ["AI", "Python"]}
    prompt = content_prompt.format(profile=profile)
    return {"user_id": user_id, "recommend": ["Introduction to AI", "Python Basics"]}