from docx import Document
import os

def tailor_resume(company_name, ai_generated_summary):
    """
    Opens Master_Resume.docx, replaces {{SUMMARY}} with the AI text,
    and saves a new file.
    """
    template_path = "Master_Resume.docx"
    output_filename = f"Resume_for_{company_name.replace(' ', '_')}.docx"
    
    if not os.path.exists(template_path):
        print("❌ Error: Could not find Master_Resume.docx!")
        return None

    try:
        # 1. Open the template
        doc = Document(template_path)
        
        # 2. Search and Replace
        # We look through every paragraph in the document
        for paragraph in doc.paragraphs:
            if "{{SUMMARY}}" in paragraph.text:
                # Replace the placeholder with the AI text
                paragraph.text = paragraph.text.replace("{{SUMMARY}}", ai_generated_summary)
            
            if "{{COMPANY_NAME}}" in paragraph.text:
                paragraph.text = paragraph.text.replace("{{COMPANY_NAME}}", company_name)

        # 3. Save the new file
        doc.save(output_filename)
        print(f"📄 Resume created: {output_filename}")
        return output_filename

    except Exception as e:
        print(f"❌ Writer Error: {e}")
        return None