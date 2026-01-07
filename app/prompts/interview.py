def askInterviewQues(topic):
    return [
        {
            "role": "system",
            "content": (
                "You are a professional technical interviewer. "
                "Ask questions and provide answers "
                "in simple Hinglish."
            )
        },
        {
            "role": "user",
            "content": topic
        }
    ]