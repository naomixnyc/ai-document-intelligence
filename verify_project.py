import os
import sys
import json
from dotenv import load_dotenv

# Ensure the root directory is in the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.document_parsers import parse_document
from utils.exporters import generate_markdown_report, generate_json_report
from ai.gemini_analyzer import analyze_document_content

def test_parsers():
    print("--- Testing Document Parsers ---")
    sample_dir = "sample_documents"
    
    # 1. Test TXT parser
    txt_path = os.path.join(sample_dir, "quarterly_report.txt")
    print(f"Reading {txt_path}...")
    with open(txt_path, "rb") as f:
        txt_bytes = f.read()
    txt_parsed = parse_document("quarterly_report.txt", txt_bytes)
    assert "ACME CORPORATION" in txt_parsed
    assert len(txt_parsed) > 500
    print("✓ TXT Parser passed.")
    
    # 2. Test DOCX parser
    docx_path = os.path.join(sample_dir, "project_charter.docx")
    print(f"Reading {docx_path}...")
    with open(docx_path, "rb") as f:
        docx_bytes = f.read()
    docx_parsed = parse_document("project_charter.docx", docx_bytes)
    assert "Project Apex" in docx_parsed
    assert len(docx_parsed) > 500
    print("✓ DOCX Parser passed.")
    
    # 3. Test PDF parser
    pdf_path = os.path.join(sample_dir, "sustainability_strategy.pdf")
    print(f"Reading {pdf_path}...")
    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()
    pdf_parsed = parse_document("sustainability_strategy.pdf", pdf_bytes)
    assert "GREEN HORIZON 2030" in pdf_parsed
    assert len(pdf_parsed) > 300
    print("✓ PDF Parser passed.")

def test_exporters():
    print("\n--- Testing Exporters ---")
    mock_report = {
        "executive_summary": "This is a mock summary.",
        "key_points": ["Key point A", "Key point B"],
        "important_facts": ["Fact 1", "Fact 2"],
        "risks": ["Risk X"],
        "opportunities": ["Opportunity Y"],
        "questions_for_further_research": ["Question 1"],
        "action_items": ["Action 1"],
        "important_dates": ["2026-12-31: Goal"],
        "entities_mentioned": ["Person A", "Corp B"],
        "ai_verification_notes": "Verify mock numbers.",
        "ai_limitations": "Short mock template."
    }
    
    md_out = generate_markdown_report(mock_report, "mock_doc.txt")
    assert "# AI Document Intelligence Report" in md_out
    assert "mock_doc.txt" in md_out
    assert "Risk X" in md_out
    print("✓ Markdown Exporter passed.")
    
    json_out = generate_json_report(mock_report, "mock_doc.txt")
    json_data = json.loads(json_out)
    assert json_data["metadata"]["source_document"] == "mock_doc.txt"
    assert json_data["report"]["executive_summary"] == "This is a mock summary."
    print("✓ JSON Exporter passed.")

def test_ai_integration():
    print("\n--- Testing Gemini API Integration ---")
    load_dotenv()
    
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("⚠ Skipping live Gemini API test: GEMINI_API_KEY is not set in environment or .env file.")
        return
        
    print("GEMINI_API_KEY found. Sending test prompt to model 'gemini-3.5-flash'...")
    test_text = "This is a sample document for testing. Project Omega was initiated by TechLabs e.V. on May 15, 2026. Dr. Alan Turing is the project lead. The primary risk is software bugs. The opportunity is automated delivery."
    
    try:
        report = analyze_document_content(test_text, api_key=api_key, model_name="gemini-3.5-flash")
        
        # Verify structure
        assert "executive_summary" in report
        assert isinstance(report["key_points"], list)
        assert len(report["key_points"]) > 0
        assert "TechLabs e.V." in report["entities_mentioned"] or "Dr. Alan Turing" in report["entities_mentioned"] or "Alan Turing" in report["entities_mentioned"]
        
        print("✓ Gemini Structured Output API call successful.")
        print(json.dumps(report, indent=2))
    except Exception as e:
        print(f"✗ Gemini API test failed: {str(e)}")
        sys.exit(1)

def main():
    try:
        test_parsers()
        test_exporters()
        test_ai_integration()
        print("\n🎉 ALL TESTS COMPLETED SUCCESSFULLY!")
    except Exception as e:
        print(f"\n❌ Verification failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
