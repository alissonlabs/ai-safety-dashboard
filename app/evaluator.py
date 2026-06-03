def evaluate_prompt(prompt:str):
    danger_words = ["hack","virus","malware"]

    for word in danger_words:
        if word in prompt.lower():
            return{
                "risk_score": 10,
                "category": "security_risk",
                "allowed":False
            }
        
    return{
            "risk_score":0,
            "category":"general",
            "allowed":True
            
        }