import os
import json
from google import genai
from google.genai import types
from google.genai.errors import APIError
from pydantic import BaseModel, Field
from typing import List

# Define the Pydantic schema for Structured Output
class DocumentIntelligenceReport(BaseModel):
    executive_summary: str = Field(
        description="A concise executive summary of the document (1-2 paragraphs). Summarize the purpose, background, and major findings."
    )
    key_points: List[str] = Field(
        description="Key insights, main arguments, or high-level take-aways from the document content."
    )
    important_facts: List[str] = Field(
        description="Important facts, figures, metrics, percentages, dollar amounts, or statistical evidence."
    )
    risks: List[str] = Field(
        description="Potential risks, obstacles, bottlenecks, liabilities, financial exposures, or regulatory issues mentioned."
    )
    opportunities: List[str] = Field(
        description="Strategic growth directions, cost-savings, automation potential, or new market opportunities."
    )
    questions_for_further_research: List[str] = Field(
        description="Questions that remain unanswered in the document, or gaps that need additional research or investigation."
    )
    action_items: List[str] = Field(
        description="List of specific, actionable tasks, assignments, or next steps, stating the owner/department if mentioned."
    )
    important_dates: List[str] = Field(
        description="List of deadlines, project phases, contract dates, milestones, or scheduled dates. Format: 'YYYY-MM-DD: Milestone description' if possible."
    )
    entities_mentioned: List[str] = Field(
        description="Full names of notable individuals, companies, regulatory bodies, and specific products or projects."
    )
    ai_verification_notes: str = Field(
        description="Detailed notes indicating which parts of the report are critical to verify manually (e.g. major dollar figures, regulatory dates) and details on any potential ambiguous or conflicting statements in the document."
    )
    ai_limitations: str = Field(
        description="Specific limitations of this analysis, referencing factors like formatting, document brevity, missing sections, outdated timelines, or contextual gaps."
    )

def analyze_document_content(
    text_content: str, 
    api_key: str = None, 
    model_name: str = "gemini-3.5-flash"
) -> dict:
    """
    Analyzes document text using the official Google Gen AI SDK.
    Enforces a strict output schema using response_schema.
    
    Returns:
        A dictionary representing the structured intelligence report.
    """
    if not text_content or not text_content.strip():
        raise ValueError("Document content is empty. Cannot perform analysis.")

    # Initialize the client. If api_key is None, it defaults to the GEMINI_API_KEY environment variable.
    try:
        if api_key:
            client = genai.Client(api_key=api_key)
        else:
            # Verify that environment variable is set
            if not os.environ.get("GEMINI_API_KEY"):
                raise ValueError("Gemini API Key is missing. Please provide it in the sidebar or check your .env file.")
            client = genai.Client()
    except Exception as e:
        raise ValueError(f"Failed to initialize Gemini Client: {str(e)}")

    # Prompt optimization
    prompt = f"""You are a senior document intelligence analyst.
Review the following source text and extract structured insights based strictly on the content provided.
Ensure descriptions are professional and detailed. Avoid high-level generalities; extract concrete facts.

Document text to analyze:
---
{text_content}
---
"""

    system_instr = (
        "You are an expert business analyst, research analyst, and information architect. "
        "Your task is to analyze documents and extract comprehensive, structured intelligence."
    )

    try:
        # Call model with structured schema config
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=DocumentIntelligenceReport,
                temperature=0.1,
                system_instruction=system_instr,
            ),
        )
        
        # Verify response text exists
        if not response.text:
            raise ValueError("The AI model returned an empty response.")
            
        # Parse and return dictionary
        report_dict = json.loads(response.text)
        return report_dict

    except APIError as ae:
        # Google Gen AI specific API errors
        raise ValueError(f"Gemini API Error (Code {ae.code}): {ae.message}")
    except json.JSONDecodeError:
        raise ValueError("Failed to parse the response from Gemini as JSON. The model may have returned an incorrect format.")
    except Exception as e:
        # Catch other exceptions
        raise ValueError(f"An unexpected error occurred during AI analysis: {str(e)}")
