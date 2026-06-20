import re

def parse_groq_response(response_text):
    result = {}
    sections = re.split(r'\n\n###', response_text)
    
    for section in sections:
        section = section.strip()
        if section.startswith('Match Score:'):
            match = re.search(r'(\d+)', section)
            result["match_score"] = int(match.group(1)) if match else None
        elif section.startswith('Missing Skills:'):
            result["missing_skills"] = section
        elif section.startswith('Improvement Suggestions:'):
            result["improvement_suggestions"] = section
        elif section.startswith('Interview Preparation Tips:'):
            result["interview_tips"] = section
    
    return result
