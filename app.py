import os
import streamlit as st
from dotenv import load_dotenv

# Import internal modules
from ai.gemini_analyzer import analyze_document_content
from utils.document_parsers import parse_document
from utils.exporters import generate_markdown_report, generate_json_report

# Load environment variables
load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="AI Document Intelligence Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# STYLING & DESIGN (Enterprise SaaS Theme)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
/* Load Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

/* Global Font Override */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Custom Header Styling */
.header-container {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
    padding: 35px 40px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
    border: 1px solid #334155;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}
.header-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 32px;
    font-weight: 800;
    margin: 0;
    background: linear-gradient(to right, #38BDF8, #818CF8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.header-subtitle {
    font-size: 15px;
    opacity: 0.85;
    margin-top: 8px;
    margin-bottom: 0;
    color: #94A3B8;
}

/* Styled Container Cards */
.content-card {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}

/* Section Subheadings */
.section-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 18px;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* Custom bullet list styling */
.bullet-item {
    padding: 8px 12px;
    margin-bottom: 6px;
    border-radius: 8px;
    font-size: 14.5px;
    line-height: 1.5;
    color: #334155;
}
.bullet-blue { background-color: #F0F9FF; border-left: 4px solid #0EA5E9; }
.bullet-amber { background-color: #FFFBEB; border-left: 4px solid #F59E0B; }
.bullet-rose { background-color: #FFF1F2; border-left: 4px solid #F43F5E; }
.bullet-emerald { background-color: #ECFDF5; border-left: 4px solid #10B981; }
.bullet-slate { background-color: #F8FAFC; border-left: 4px solid #64748B; }

/* Custom Badge chips */
.entity-badge {
    display: inline-block;
    background-color: #EEF2F6;
    color: #475569;
    font-size: 13px;
    font-weight: 500;
    padding: 4px 10px;
    border-radius: 6px;
    margin-right: 6px;
    margin-bottom: 6px;
    border: 1px solid #E2E8F0;
}

/* Warning Banner */
.warning-banner {
    background-color: #FFFBEB;
    border: 1px solid #FDE68A;
    border-radius: 8px;
    padding: 16px;
    color: #B45309;
    font-size: 14px;
    line-height: 1.5;
    margin-bottom: 20px;
}

/* Subtle Footer */
.footer-text {
    text-align: center;
    font-size: 12px;
    color: #94A3B8;
    margin-top: 40px;
    padding-top: 20px;
    border-top: 1px solid #F1F5F9;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# INITIALIZE STATE MANAGEMENT
# -----------------------------------------------------------------------------
if "document_text" not in st.session_state:
    st.session_state.document_text = ""
if "document_name" not in st.session_state:
    st.session_state.document_name = ""
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "last_processed_file" not in st.session_state:
    st.session_state.last_processed_file = ""
if "api_key" not in st.session_state:
    st.session_state.api_key = os.environ.get("GEMINI_API_KEY", "")

# -----------------------------------------------------------------------------
# SIDEBAR
# -----------------------------------------------------------------------------
with st.sidebar:
    # Branding Logo
    logo_path = os.path.join("assets", "logo.png")
    if os.path.exists(logo_path):
        st.image(logo_path, use_container_width=True)
    else:
        st.title("💼 DocIntel")
        
    st.markdown("---")
    
    # 1. API Configuration
    st.subheader("🔑 API Configuration")
    api_key_input = st.text_input(
        "Google Gemini API Key",
        value=st.session_state.api_key,
        type="password",
        help="Input your Gemini API key from Google AI Studio. Stored temporarily in-session only."
    )
    # Sync input to state
    if api_key_input != st.session_state.api_key:
        st.session_state.api_key = api_key_input
        # Update os environment so the client defaults work too
        os.environ["GEMINI_API_KEY"] = api_key_input
        
    if not st.session_state.api_key:
        st.warning("⚠️ API Key required to analyze documents.")
    else:
        st.success("🔒 API Key configured.")
        
    # 2. Model Settings
    st.subheader("🤖 Model Settings")
    model_choice = st.selectbox(
        "Target Gemini Model",
        options=["gemini-3.5-flash", "gemini-3.5-pro", "gemini-1.5-flash"],
        index=0,
        help="gemini-3.5-flash is recommended for speed/cost. Use gemini-3.5-pro for complex regulatory files."
    )
    
    st.markdown("---")
    
    # 3. Quick Load Demo Documents
    st.subheader("📄 Sample Templates")
    st.caption("Click a sample document to pre-load for analysis:")
    
    SAMPLE_DIR = "sample_documents"
    samples = {
        "Acme Q3 Earnings (TXT)": "quarterly_report.txt",
        "Project Apex Charter (DOCX)": "project_charter.docx",
        "Sustainability Strategy (PDF)": "sustainability_strategy.pdf"
    }
    
    for label, filename in samples.items():
        if st.button(label, key=f"btn_{filename}", use_container_width=True):
            filepath = os.path.join(SAMPLE_DIR, filename)
            if os.path.exists(filepath):
                try:
                    with open(filepath, "rb") as f:
                        bytes_content = f.read()
                    parsed = parse_document(filename, bytes_content)
                    st.session_state.document_text = parsed
                    st.session_state.document_name = filename
                    st.session_state.analysis_result = None # Reset previous report
                    st.toast(f"Successfully loaded '{filename}'!", icon="📄")
                except Exception as e:
                    st.error(f"Error loading sample: {str(e)}")
            else:
                st.error(f"Sample file {filename} not found.")

    st.markdown("---")
    if st.button("🔄 Clear App State", use_container_width=True, type="secondary"):
        st.session_state.document_text = ""
        st.session_state.document_name = ""
        st.session_state.analysis_result = None
        st.session_state.last_processed_file = ""
        st.rerun()

# -----------------------------------------------------------------------------
# MAIN DASHBOARD CONTENT
# -----------------------------------------------------------------------------
# Premium Header Area
st.markdown("""
<div class="header-container">
    <h1 class="header-title">AI Document Intelligence</h1>
    <p class="header-subtitle">Extract structured summaries, action items, risks, and critical dates from raw text or document files.</p>
</div>
""", unsafe_allow_html=True)

# -----------------
# STEP 1: INPUT AREA
# -----------------
st.markdown("### 📥 1. Provide Source Material")

tab_upload, tab_paste = st.tabs(["📤 Upload File (PDF, DOCX, TXT)", "📝 Paste Raw Text"])

with tab_upload:
    uploaded_file = st.file_uploader(
        "Upload a document to parse and analyze:",
        type=["pdf", "docx", "txt"],
        help="Upload standard PDF documents, Word reports (.docx), or plain text files (.txt)."
    )
    if uploaded_file is not None:
        # Check if this file is different from the last processed one to avoid duplicate reads
        if st.session_state.last_processed_file != uploaded_file.name:
            try:
                with st.spinner("Extracting text from document..."):
                    file_bytes = uploaded_file.read()
                    parsed_text = parse_document(uploaded_file.name, file_bytes)
                    st.session_state.document_text = parsed_text
                    st.session_state.document_name = uploaded_file.name
                    st.session_state.last_processed_file = uploaded_file.name
                    st.session_state.analysis_result = None # Clear old result
                    st.toast(f"Parsed {uploaded_file.name} successfully!", icon="✅")
            except Exception as e:
                st.error(f"Failed to parse document: {str(e)}")

with tab_paste:
    # Use text_area with a key to hold state
    raw_pasted_input = st.text_area(
        "Paste document text to analyze:",
        value="" if st.session_state.document_name != "Pasted Text Input" else st.session_state.document_text,
        placeholder="Paste text contents here...",
        height=200,
        help="Input arbitrary text, reports, or articles to analyze directly."
    )
    if raw_pasted_input.strip() and raw_pasted_input != st.session_state.document_text:
        st.session_state.document_text = raw_pasted_input
        st.session_state.document_name = "Pasted Text Input"
        st.session_state.analysis_result = None # Clear old result

# Show active document status
if st.session_state.document_name:
    doc_chars = len(st.session_state.document_text)
    st.markdown(f"""
    <div style="background-color:#F8FAFC; border:1px solid #E2E8F0; padding:12px 16px; border-radius:8px; margin-top:15px; font-size:14px; color:#475569;">
        🟢 Active Document Source: <b>{st.session_state.document_name}</b> ({doc_chars:,} characters loaded)
    </div>
    """, unsafe_allow_html=True)
else:
    st.info("💡 Load a sample document from the sidebar or upload/paste text to begin.")

# -----------------
# STEP 2: TRIGGER ANALYSIS
# -----------------
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### ⚙️ 2. Run Intelligent Extraction")

# Perform checks
can_analyze = len(st.session_state.document_text.strip()) > 0
has_api_key = len(st.session_state.api_key.strip()) > 0

col_btn, col_info = st.columns([1, 3])

with col_btn:
    analyze_btn = st.button(
        "Analyze Document 🚀", 
        disabled=not (can_analyze and has_api_key), 
        use_container_width=True,
        type="primary"
    )

with col_info:
    if not can_analyze:
        st.caption("👈 Load or enter document content first to enable analysis.")
    elif not has_api_key:
        st.caption("👈 Please configure a Google Gemini API Key in the sidebar to proceed.")
    else:
        st.caption("✅ System ready. Click the button to start Gemini-powered structured intelligence extraction.")

# Execute analysis on button press
if analyze_btn:
    with st.spinner("AI is analyzing document architecture, cross-referencing timeline, risks, and next steps..."):
        try:
            report = analyze_document_content(
                text_content=st.session_state.document_text,
                api_key=st.session_state.api_key,
                model_name=model_choice
            )
            st.session_state.analysis_result = report
            st.success("Document analysis complete!")
        except Exception as e:
            st.error(f"Analysis failed: {str(e)}")

# -----------------
# STEP 3: DISPLAY RESULTS
# -----------------
if st.session_state.analysis_result is not None:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📊 3. Document Intelligence Report")
    
    report_data = st.session_state.analysis_result
    
    # Required Disclaimer Banner
    st.markdown("""
    <div class="warning-banner">
        <b>💡 Human Review Required:</b> This tool assists users by accelerating information organization and 
        summarization. Human judgment remains essential when making decisions based on AI-generated insights. 
        Please cross-check critical numbers, dates, and contracts with the source document.
    </div>
    """, unsafe_allow_html=True)
    
    # Export Actions
    col_download_md, col_download_json, _ = st.columns([1, 1, 2])
    
    # Generate download files
    md_content = generate_markdown_report(report_data, st.session_state.document_name)
    json_content = generate_json_report(report_data, st.session_state.document_name)
    
    with col_download_md:
        st.download_button(
            label="Download Markdown Report 📂",
            data=md_content,
            file_name=f"intel_report_{st.session_state.document_name.replace('.', '_')}.md",
            mime="text/markdown",
            use_container_width=True
        )
        
    with col_download_json:
        st.download_button(
            label="Download Structured JSON 🔢",
            data=json_content,
            file_name=f"intel_report_{st.session_state.document_name.replace('.', '_')}.json",
            mime="application/json",
            use_container_width=True
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Navigation Tabs for structured output sections
    tab_summary, tab_strategic, tab_actions, tab_limitations = st.tabs([
        "📋 Executive & Key Info",
        "⚡ Strategic Analysis",
        "🎯 Next Steps & Milestones",
        "🛡️ Quality & Verification"
    ])
    
    with tab_summary:
        col_summary, col_lists = st.columns([1, 1])
        
        with col_summary:
            st.markdown("""
            <div class="content-card">
                <div class="section-title">📋 Executive Summary</div>
                <div style="font-size: 15px; line-height: 1.6; color: #1E293B;">
            """, unsafe_allow_html=True)
            st.write(report_data.get("executive_summary", "No executive summary generated."))
            st.markdown("</div></div>", unsafe_allow_html=True)
            
        with col_lists:
            # Key Points card
            st.markdown("""
            <div class="content-card">
                <div class="section-title">🔑 Key Points</div>
            """, unsafe_allow_html=True)
            points = report_data.get("key_points", [])
            if points:
                for pt in points:
                    st.markdown(f'<div class="bullet-item bullet-blue">{pt}</div>', unsafe_allow_html=True)
            else:
                st.caption("No key points extracted.")
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Important Facts card
            st.markdown("""
            <div class="content-card" style="margin-top:15px;">
                <div class="section-title">📊 Facts & Metrics</div>
            """, unsafe_allow_html=True)
            facts = report_data.get("important_facts", [])
            if facts:
                for fact in facts:
                    st.markdown(f'<div class="bullet-item bullet-slate">{fact}</div>', unsafe_allow_html=True)
            else:
                st.caption("No notable facts/metrics extracted.")
            st.markdown("</div>", unsafe_allow_html=True)
            
    with tab_strategic:
        col_risks, col_opportunities = st.columns([1, 1])
        
        with col_risks:
            st.markdown("""
            <div class="content-card">
                <div class="section-title" style="color: #E11D48;">⚠️ Identified Risks & Challenges</div>
            """, unsafe_allow_html=True)
            risks = report_data.get("risks", [])
            if risks:
                for risk in risks:
                    st.markdown(f'<div class="bullet-item bullet-rose">{risk}</div>', unsafe_allow_html=True)
            else:
                st.caption("No critical risks identified.")
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col_opportunities:
            st.markdown("""
            <div class="content-card">
                <div class="section-title" style="color: #059669;">💡 Opportunities & Growth Drivers</div>
            """, unsafe_allow_html=True)
            opps = report_data.get("opportunities", [])
            if opps:
                for opp in opps:
                    st.markdown(f'<div class="bullet-item bullet-emerald">{opp}</div>', unsafe_allow_html=True)
            else:
                st.caption("No major opportunities identified.")
            st.markdown("</div>", unsafe_allow_html=True)
            
    with tab_actions:
        col_tasks, col_dates = st.columns([1, 1])
        
        with col_tasks:
            st.markdown("""
            <div class="content-card">
                <div class="section-title">📋 Action Items</div>
            """, unsafe_allow_html=True)
            actions = report_data.get("action_items", [])
            if actions:
                for item in actions:
                    st.markdown(f'<div class="bullet-item bullet-blue">☑️ {item}</div>', unsafe_allow_html=True)
            else:
                st.caption("No explicit action items found.")
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Entities Mentioned
            st.markdown("""
            <div class="content-card" style="margin-top:15px;">
                <div class="section-title">👥 Key Entities (People & Organizations)</div>
            """, unsafe_allow_html=True)
            entities = report_data.get("entities_mentioned", [])
            if entities:
                badges_html = "".join([f'<span class="entity-badge">{ent}</span>' for ent in entities])
                st.markdown(badges_html, unsafe_allow_html=True)
            else:
                st.caption("No entities identified.")
            st.markdown("</div>", unsafe_allow_html=True)
            
        with col_dates:
            st.markdown("""
            <div class="content-card">
                <div class="section-title">📅 Timeline & Milestone Dates</div>
            """, unsafe_allow_html=True)
            dates = report_data.get("important_dates", [])
            if dates:
                for date in dates:
                    st.markdown(f'<div class="bullet-item bullet-amber">📅 {date}</div>', unsafe_allow_html=True)
            else:
                st.caption("No timeline dates mentioned.")
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Further research
            st.markdown("""
            <div class="content-card" style="margin-top:15px;">
                <div class="section-title">🔍 Questions for Further Research</div>
            """, unsafe_allow_html=True)
            questions = report_data.get("questions_for_further_research", [])
            if questions:
                for q in questions:
                    st.markdown(f'<div class="bullet-item bullet-slate">❓ {q}</div>', unsafe_allow_html=True)
            else:
                st.caption("No unresolved research questions identified.")
            st.markdown("</div>", unsafe_allow_html=True)
            
    with tab_limitations:
        st.markdown("""
        <div class="content-card">
            <div class="section-title" style="color: #D97706;">🔍 AI Verification Notes</div>
            <div style="font-size: 14.5px; line-height: 1.6; color: #475569; margin-bottom: 20px;">
        """, unsafe_allow_html=True)
        st.write(report_data.get("ai_verification_notes", "No verification notes provided."))
        st.markdown("""
            </div>
            <hr style="border: 0; border-top: 1px solid #E2E8F0; margin: 20px 0;">
            <div class="section-title" style="color: #64748B;">🛑 AI Limitations</div>
            <div style="font-size: 14.5px; line-height: 1.6; color: #475569;">
        """, unsafe_allow_html=True)
        st.write(report_data.get("ai_limitations", "No limitations listed."))
        st.markdown("</div></div>", unsafe_allow_html=True)

# -----------------
# FOOTER
# -----------------
st.markdown("""
<div class="footer-text">
    AI Document Intelligence MVP Portfolio Project • Designed with Streamlit & Google Gemini
</div>
""", unsafe_allow_html=True)
