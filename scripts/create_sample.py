from docx import Document
from docx.shared import Pt

def create_resume():
    doc = Document()
    
    # Header
    doc.add_heading('John Doe', 0)
    doc.add_paragraph('Email: john.doe@example.com | Phone: (555) 123-4567')
    
    # Summary
    doc.add_heading('Professional Summary', level=1)
    doc.add_paragraph('Experienced Software Engineer with a passion for AI and Data Science. Proven track record of delivering high-quality software solutions.')
    
    # Experience
    doc.add_heading('Work Experience', level=1)
    
    p = doc.add_paragraph()
    p.add_run('Senior Developer at Tech Corp').bold = True
    p.add_run('\nJune 2022 - Present').italic = True
    p.add_run('\n- Led a team of 5 developers to build a cloud-native application.')
    p.add_run('\n- Optimized database queries, reducing latency by 40%.')

    p = doc.add_paragraph()
    p.add_run('Junior Developer at StartUp Inc').bold = True
    p.add_run('\nJanuary 2020 - May 2022').italic = True
    p.add_run('\n- Developed RESTful APIs using Python and Flask.')
    p.add_run('\n- Collaborated with frontend team to integrate UI components.')

    # Education
    doc.add_heading('Education', level=1)
    p = doc.add_paragraph()
    p.add_run('B.Sc. Computer Science - University of Demo').bold = True
    p.add_run('\n2016 - 2020')
    
    doc.save('sample_resume.docx')
    print("Sample resume created: sample_resume.docx")

if __name__ == "__main__":
    create_resume()
