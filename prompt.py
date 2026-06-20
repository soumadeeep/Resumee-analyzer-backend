def generate_prompt(resume_text, job_description):
 prompt = f"""
 Resume:
 {resume_text}

 Job Description:
 {job_description}

 Analyze the resume against the job description.
 You are a senior technical recruiter.

 Evaluate the resume strictly against the job description.

 Rules:
 - Only give credit for skills and experience explicitly mentioned in the resume.
 - Do not assume knowledge or experience.
 - Penalize missing required skills heavily.
 - Penalize missing years of experience.
 - Penalize missing tools, frameworks, and domain knowledge.
 - If a required skill is not mentioned, treat it as missing.
 - A score above 80 should only be given when most required skills and experience are clearly demonstrated.
 - A score above 90 should be reserved for exceptional matches.

 Return ONLY a valid JSON object in the following format:

 {{
    "match_score": (0-100),
    "verdict": "",
    "missing_skills": [],
    "improvement_suggestions": [],
    "interview_preparation_tips": []
 }}

 Do not return markdown.
 Do not return explanations.
 Do not wrap the JSON in ```json.
 Return only the JSON object.
 Note : each point in the Json should be descriptive and should be in detail.
 Scoring Method:
 1. Extract all required skills from the job description.
 2. Check each requirement against the resume.
 3. Calculate the percentage of matched requirements.
 4. Adjust score based on experience relevance and project quality.
 5. Explain why points were deducted.

 Verdict Rules:
 - Strong Hire: 85-100
 - Hire: 70-84
 - Consider: 55-69
 - Weak Match: 40-54
 - Reject: Below 40
 """
 return prompt