import os
import time
import google.generativeai as genai
from dotenv import load_dotenv

# 1. Load your secret keys
load_dotenv()

# 2. Configure the AI
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# 3. Select the Model
# We use 'gemini-flash-latest' as it appeared in your available list
# and is usually the most stable free model.
model = genai.GenerativeModel('gemini-flash-latest')

# --- USER CONFIGURATION ---
# Update this string to match EXACTLY what you are looking for.
USER_PROFILE = """
I am a C++ Developer interested in Competitive Programming, Graph Theory, 
Data Structures, and Backend Systems.
I am NOT interested in: Java, Perl, Frontend (React/Angular), or generic IT support roles.
"""

def analyze_job(job_description):
    """
    Analyzes a job description using Gemini.
    Includes a 'Retry Loop' to handle 429 Speed Limit errors without crashing.
    """
    print("🧠 Brain is thinking...", end="", flush=True)

    # Try up to 3 times if we hit a speed limit
    for attempt in range(3):
        try:
            prompt = f"""
            Act as a strict Career Coach for a developer.
            
            MY PROFILE:
            {USER_PROFILE}
            
            JOB DESCRIPTION:
            {job_description}
            
            TASK:
            1. Analyze if this job matches my C++ / Backend profile.
            2. If it requires a different primary language (like Java, Python-only, Perl), REJECT IT.
            3. If it matches, write a 2-sentence summary of why.
            
            OUTPUT FORMAT:
            - If it is a match: Start with "YES: " followed by the summary.
            - If it is NOT a match: Reply with exactly "NO_MATCH".
            """
            
            # Send to Gemini
            response = model.generate_content(prompt)
            
            # If successful, print done and return the text
            print(" Done!")
            return response.text.strip()

        except Exception as e:
            # Check if it is a Rate Limit (Quota) error
            error_msg = str(e)
            if "429" in error_msg:
                wait_time = 10 * (attempt + 1) # Wait 10s, then 20s...
                print(f"\n⏳ Speed limit hit (429). Cooling down for {wait_time}s...")
                time.sleep(wait_time)
            else:
                # If it's a real error (like 404 or Auth), fail immediately
                print(f"\n❌ Unexpected Error: {e}")
                return "NO_MATCH"

    # If we failed 3 times, give up
    print("\n❌ Skipped job after 3 failed attempts.")
    return "NO_MATCH"

# --- TEST AREA (Runs only when you run 'python src/brain.py') ---
if __name__ == "__main__":
    print("--- TESTING THE BRAIN ---")
    
    # 1. Test a BAD job (Perl)
    bad_job = "We need a Perl and Java expert for legacy systems maintenance."
    print(f"\nJob 1 (Perl): {analyze_job(bad_job)}")
    
    # 2. Test a GOOD job (C++)
    good_job = "Hiring C++ Engineers for High Frequency Trading. Must know STL and Memory Management."
    print(f"\nJob 2 (C++): {analyze_job(good_job)}")

    # ... existing code in brain.py ...

def write_resume_summary(job_description):
    """
    Asks Gemini to write a professional resume summary specifically for this job.
    """
    prompt = f"""
    ROLE: You are a professional Resume Writer.
    
    TASK: Write a powerful, 3-sentence 'Professional Summary' for a C++ Developer resume.
    
    CONTEXT: 
    - The candidate applies for this job: {job_description[:2000]}
    - The candidate's core skills: C++, Data Structures, Backend Systems, STL.
    
    REQUIREMENTS:
    - Use "I" statements (First person).
    - Mention specific keywords from the job description (like 'Low Latency' or 'Linux' if present).
    - Do NOT include "Here is the summary". Just give me the text.
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except:
        return "Motivated C++ Developer with a strong foundation in backend systems."