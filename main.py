import time
import json
import os
from src import scout, brain, writer

def run_job_hunt():
    print("\n🤖 AGENT STATUS: Waking up...")
    
    # 1. THE SCOUT: Fetch raw jobs from Adzuna
    raw_jobs = scout.fetch_jobs(role="C++ Developer", location="India")
    
    if not raw_jobs:
        print("😴 No jobs found. Going back to sleep.")
        return

    print(f"🔎 Scout handed over {len(raw_jobs)} jobs to the Brain.")
    print("-" * 40)

    # 2. THE BRAIN: Analyze each job
    good_jobs = []
    
    for job in raw_jobs:
        print(f"🧠 Analyzing: {job['title']} at {job['company']['display_name']}...")
        
        # We pass the description snippet to the AI
        verdict = brain.analyze_job(job['description'])
        
        # ROBUS CHECK: We look for "YES" anywhere in the answer
        if "YES" in verdict:
            print(f"✨ MATCH FOUND! {job['title']}")
            
            # --- Resume Generation Step ---
            print("✍️  Drafting resume summary...")
            
            # CRITICAL CHECK: Ensure brain.py has the new function
            try:
                resume_summary = brain.write_resume_summary(job['description'])
            except AttributeError:
                print("❌ ERROR: Your src/brain.py is missing the 'write_resume_summary' function!")
                print("   Please add the function to src/brain.py and try again.")
                return

            # Call the Writer
            company_clean = job['company']['display_name']
            file_path = writer.tailor_resume(company_clean, resume_summary)
            
            if file_path:
                job['resume_file'] = file_path
                good_jobs.append(job)
            else:
                print("⚠️  Resume creation failed (Check if Master_Resume.docx exists)")

        else:
            print("🗑️  Rejected")
        
        print("-" * 20)
        
        # Sleep to avoid speed limits
        time.sleep(2)

    # 3. THE RESULT: Print what we found
    print(f"\n🏁 CYCLE COMPLETE. Found {len(good_jobs)} matches.")
    
    # Save to 'Database'
    if good_jobs:
        with open("matches.json", "w") as f:
            json.dump(good_jobs, f, indent=2)
        print("💾 Saved matches to 'matches.json'")

if __name__ == "__main__":
    run_job_hunt()