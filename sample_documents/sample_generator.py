import os
import docx

def create_sample_txt(directory):
    filepath = os.path.join(directory, "quarterly_report.txt")
    content = """ACME CORPORATION - Q3 2026 FINANCIAL PERFORMANCE & OUTLOOK
Date: October 15, 2026
Prepared by: Financial Planning & Analysis Team

1. EXECUTIVE SUMMARY
Acme Corporation has delivered a strong financial performance in Q3 2026, with total revenue reaching $45.2 million, representing an 11.5% year-over-year increase. Our net income rose to $6.8 million, driven by robust sales in our Cloud Services division and improved operational efficiency.

2. STRATEGIC HIGHLIGHTS & KEY FACTS
- Total Revenue: $45.2M (up 11.5% YoY)
- Net Income: $6.8M (up 14.2% YoY)
- Gross Margin: 64.3% (compared to 62.8% in Q3 2025)
- Enterprise Customers: Added 34 new Fortune 500 clients this quarter.
- Key Launch: We successfully launched our automated supply chain tool, "AcmeLink," on September 5, 2026, which is already generating positive traction.

3. RISKS & CHALLENGES
- Supply Chain: Continued volatility in semiconductor pricing poses a risk to our Hardware Solutions division.
- Talent Retention: Increased competition for AI/ML engineers in Silicon Valley may lead to higher hiring costs.
- Regulatory Compliance: The upcoming EU Digital Services Compliance Act (effective January 1, 2027) will require operational changes and audit expenses.

4. GROWTH OPPORTUNITIES
- APAC Expansion: Initial market testing in Tokyo and Sydney indicates a 40% higher demand than originally modeled. We plan to establish regional offices in Melbourne by March 15, 2027.
- Cross-Selling: Migrating existing legacy database customers to AcmeLink presents a $12M revenue opportunity over the next 18 months.

5. ACTION ITEMS
- [FP&A Team] Finalize the FY2027 budget draft by November 30, 2026.
- [Engineering] Complete compliance review for the EU Digital Services Act by December 15, 2026.
- [Sales] Launch targeted AcmeLink email campaigns to top-tier enterprise accounts by October 30, 2026.

6. ENTITIES & KEY PEOPLE MENTIONED
- Jane Doe, Chief Executive Officer
- John Smith, Chief Financial Officer
- Acme Corporation
- European Union (EU)
- AcmeLink (Product)
- Tokyo, Sydney, Melbourne (Target Expansion Cities)
"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created txt: {filepath}")

def create_sample_docx(directory):
    filepath = os.path.join(directory, "project_charter.docx")
    doc = docx.Document()
    
    doc.add_heading("PROJECT CHARTER: PROJECT APEX (AI MIGRATION)", 0)
    
    doc.add_heading("1. Project Overview", level=1)
    p = doc.add_paragraph(
        "Project Apex is a strategic initiative by Global Logistics Inc. to integrate "
        "generative AI models into our core routing algorithms. The goal is to optimize "
        "delivery routes, reduce fuel consumption by 15%, and improve customer delivery "
        "time predictability."
    )
    
    doc.add_heading("2. Core Milestones & Dates", level=1)
    doc.add_paragraph("The project is scheduled to run from August 1, 2026, through April 30, 2027.")
    doc.add_paragraph("- Kickoff Meeting: August 3, 2026 (Completed)")
    doc.add_paragraph("- Model Selection & Feasibility: October 10, 2026")
    doc.add_paragraph("- Prototype Testing: January 15, 2027")
    doc.add_paragraph("- Full Production Release: April 1, 2027")
    
    doc.add_heading("3. Major Risks & Constraints", level=1)
    doc.add_paragraph(
        "- Data Privacy: The route planning data contains historical customer addresses. "
        "We must ensure anonymization protocols are strictly applied to avoid GDPR compliance failures."
    )
    doc.add_paragraph(
        "- Integration Overhead: Our legacy mainframe system, Mainframe-90, lacks native REST API support, "
        "which may delay the middleware wrapper development."
    )
    
    doc.add_heading("4. Key Partners & Organizations", level=1)
    doc.add_paragraph("- Global Logistics Inc. (Project Owner)")
    doc.add_paragraph("- NeuralPath Solutions (AI consulting partner providing the custom routing model)")
    doc.add_paragraph("- Amazon Web Services (AWS) (Hosting and cloud GPU infrastructure)")
    doc.add_paragraph("- Sarah Jenkins, Project Sponsor & VP of Operations")
    doc.add_paragraph("- Dr. Alex Rivera, Lead AI Scientist at NeuralPath Solutions")
    
    doc.add_heading("5. Action Items & Next Steps", level=1)
    doc.add_paragraph("- [Sarah Jenkins] Approve vendor contract for NeuralPath Solutions by October 1, 2026.")
    doc.add_paragraph("- [Dr. Rivera] Deliver custom API schema documentation by October 20, 2026.")
    doc.add_paragraph("- [Operations Team] Prepare training dataset containing 10 million anonymized historical deliveries by November 15, 2026.")
    
    doc.save(filepath)
    print(f"Created docx: {filepath}")

def create_sample_pdf(directory):
    filepath = os.path.join(directory, "sustainability_strategy.pdf")
    
    stream_content = """BT
/F1 14 Tf
72 720 Td
(GREEN HORIZON 2030: SUSTAINABILITY PLAN) Tj
/F1 10 Tf
0 -24 Td
(Company: EcoVanguard Enterprises) Tj
0 -18 Td
(Author: Elena Rostova, Chief Sustainability Officer) Tj
0 -18 Td
(Date: September 12, 2026) Tj
0 -36 Td
(1. VISION & STRATEGY) Tj
0 -18 Td
(EcoVanguard Enterprises is committed to achieving net-zero carbon emissions by) Tj
0 -12 Td
(December 31, 2030. Our strategy targets sustainable manufacturing, renewable power) Tj
0 -12 Td
(sourcing, and packaging waste elimination.) Tj
0 -24 Td
(2. SPECIFIC INITIATIVES & FACTS) Tj
0 -18 Td
(- Facility Transition: Convert our Frankfurt and Munich plants to 100% solar and wind) Tj
0 -12 Td
(  energy by June 30, 2027.) Tj
0 -18 Td
(- Materials: Shift to 100% biodegradable polymers for consumer packaging by March 1, 2028.) Tj
0 -18 Td
(- Carbon Offsets: Plant 500,000 native trees in the Black Forest region of Germany) Tj
0 -12 Td
(  by November 20, 2028, in partnership with WaldSchutz e.V.) Tj
0 -24 Td
(3. RISKS & CHALLENGES) Tj
0 -18 Td
(- CAPEX Requirements: Initial capital expenditures are estimated at $8.4M over) Tj
0 -12 Td
(  the next 3 years, which could impact short-term cash flows.) Tj
0 -18 Td
(- Supply Chain Fragility: Finding suppliers of biodegradable polymers meeting our) Tj
0 -12 Td
(  durability requirements remains a significant challenge.) Tj
0 -24 Td
(4. ACTION ITEMS) Tj
0 -18 Td
(- [Elena Rostova] Finalize CAPEX financing request with CFO by November 1, 2026.) Tj
0 -18 Td
(- [Procurement] Complete audit of global polymer suppliers by February 15, 2027.) Tj
0 -18 Td
(- [WaldSchutz e.V.] Deliver forestry blueprint by December 1, 2026.) Tj
ET"""
    # Normalize line endings to Windows standard style for PDF
    stream_content = "\r\n".join(stream_content.splitlines())
    stream_bytes = stream_content.encode("latin-1")
    stream_len = len(stream_bytes)
    
    # We will build PDF objects
    objects = []
    objects.append(b"") # Dummy index 0
    # Obj 1: Catalog
    objects.append(b"1 0 obj\r\n<< /Type /Catalog /Pages 2 0 R >>\r\nendobj\r\n")
    # Obj 2: Pages
    objects.append(b"2 0 obj\r\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\r\nendobj\r\n")
    # Obj 3: Page
    objects.append(b"3 0 obj\r\n<< /Type /Page /Parent 2 0 R /Resources 4 0 R /MediaBox [0 0 612 792] /Contents 5 0 R >>\r\nendobj\r\n")
    # Obj 4: Font list
    objects.append(b"4 0 obj\r\n<< /Font << /F1 6 0 R >> >>\r\nendobj\r\n")
    # Obj 5: Content Stream
    objects.append(f"5 0 obj\r\n<< /Length {stream_len} >>\r\nstream\r\n".encode("latin-1") + stream_bytes + b"\r\nendstream\r\nendobj\r\n")
    # Obj 6: Font definition
    objects.append(b"6 0 obj\r\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\r\nendobj\r\n")
    
    # Calculate byte offsets
    offsets = [0] * 7
    current_offset = 10 # length of b"%PDF-1.4\r\n"
    
    pdf_content = b"%PDF-1.4\r\n"
    for i in range(1, 7):
        offsets[i] = current_offset
        pdf_content += objects[i]
        current_offset += len(objects[i])
        
    xref_offset = len(pdf_content)
    
    # Build xref table
    xref = b"xref\r\n0 7\r\n"
    xref += b"0000000000 65535 f\r\n"
    for i in range(1, 7):
        xref += f"{offsets[i]:010d} 00000 n\r\n".encode("latin-1")
        
    # Build trailer
    trailer = f"trailer\r\n<< /Size 7 /Root 1 0 R >>\r\nstartxref\r\n{xref_offset}\r\n%%EOF\r\n".encode("latin-1")
    
    with open(filepath, "wb") as f:
        f.write(pdf_content + xref + trailer)
    print(f"Created pdf: {filepath}")

def main():
    directory = "sample_documents"
    os.makedirs(directory, exist_ok=True)
    create_sample_txt(directory)
    create_sample_docx(directory)
    create_sample_pdf(directory)

if __name__ == "__main__":
    main()
