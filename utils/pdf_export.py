import os
from fpdf import FPDF
import tempfile

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'AI Video Analysis Report', 0, 1, 'C')
        self.ln(10)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(240, 240, 240)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        # Handle unicode issues by replacing non-latin-1 chars or encoding
        body = body.encode('latin-1', 'replace').decode('latin-1')
        self.multi_cell(0, 6, body)
        self.ln()

def generate_pdf(result):
    pdf = PDF()
    pdf.add_page()
    
    # Title
    pdf.set_font('Arial', 'B', 14)
    safe_title = result.get('title', 'Video Report').encode('latin-1', 'replace').decode('latin-1')
    pdf.cell(0, 10, f"Title: {safe_title}", 0, 1)
    pdf.ln(5)
    
    # Summary
    pdf.chapter_title('Video Summary')
    pdf.chapter_body(result.get('summary', ''))
    
    # Insights
    pdf.chapter_title('Action Items')
    pdf.chapter_body(result.get('action_items', ''))
    
    pdf.chapter_title('Key Decisions')
    pdf.chapter_body(result.get('key_decisions', ''))
    
    pdf.chapter_title('Open Questions')
    pdf.chapter_body(result.get('open_questions', ''))
    
    # We can omit transcript or include it, but it might be huge. Let's include first 2000 chars.
    transcript = result.get('transcript', '')
    if len(transcript) > 3000:
        transcript = transcript[:3000] + "\n...[Truncated for PDF]"
        
    pdf.chapter_title('Transcript Snippet')
    pdf.chapter_body(transcript)
    
    # Save to temp file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    pdf.output(temp_file.name, 'F')
    return temp_file.name
