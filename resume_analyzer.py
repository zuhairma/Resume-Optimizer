# =============================================================================
# Resume Analyzer Module
# =============================================================================
# This module handles the core functionality of extracting text from PDF resumes
# and analyzing them against job descriptions using Ollama's AI models.
# =============================================================================

# Import the Ollama library to interact with local AI models
# Ollama allows running large language models locally on your machine
import ollama

# Import the extract_text function from pdfminer.six library
# pdfminer.six is a pure Python library for extracting text from PDF documents
from pdfminer.high_level import extract_text

# Import the io module for handling byte streams
# This is needed to convert the uploaded file into a format that pdfminer can read
import io


# =============================================================================
# Function: extract_text_from_pdf
# =============================================================================
# Purpose: Extract all text content from an uploaded PDF file
# Parameters:
#   - pdf_file: The uploaded PDF file object from Streamlit
# Returns:
#   - text: A string containing all extracted text from the PDF
# =============================================================================
def extract_text_from_pdf(pdf_file):
    """
    Extract text content from a PDF file.
    
    This function takes an uploaded PDF file, seeks to the beginning,
    reads its content as bytes, and uses pdfminer to extract all text.
    
    Args:
        pdf_file: File object uploaded through Streamlit's file uploader
        
    Returns:
        str: Extracted text content from the PDF
    """
    # Move the file pointer to the beginning of the file
    # This ensures we read from the start, not the end
    pdf_file.seek(0)
    
    # Read the PDF file content as bytes
    # Create a BytesIO object to treat the bytes as a file-like object
    # Pass it to extract_text which parses the PDF and extracts text
    text = extract_text(io.BytesIO(pdf_file.read()))
    
    # Return the extracted text string
    return text


# =============================================================================
# Function: analyze_resume
# =============================================================================
# Purpose: Analyze a resume against a job description using AI
# Parameters:
#   - resume_text: The extracted text from the user's resume
#   - job_description: The job description text to compare against
#   - model: The Ollama model to use (default: phi4-mini)
# Returns:
#   - response: The AI-generated analysis text
# =============================================================================
def analyze_resume(resume_text, job_description, model='phi4-mini'):
    """
    Analyze a resume against a job description using Ollama AI.
    
    This function creates a detailed prompt for the AI model that instructs
    it to act as an expert resume analyzer. It compares the resume content
    against the job requirements and provides structured feedback.
    
    Args:
        resume_text (str): The text extracted from the user's resume PDF
        job_description (str): The job description text to compare against
        model (str): The name of the Ollama model to use (default: phi4-mini)
        
    Returns:
        str: The AI-generated analysis with match score, missing skills,
             matched skills, improvement suggestions, and summary
    """
    
    # Create a detailed prompt for the AI model using an f-string
    # This prompt instructs the AI to act as an expert resume analyzer
    # and provides a specific format for the response
    prompt = f"""You are an expert resume analyzer. Your task is to analyze a resume against a job description and provide detailed feedback.

RESUME TEXT:
{resume_text}

JOB DESCRIPTION:
{job_description}

Please provide your analysis in the following format:

## MATCH SCORE
[Provide a percentage score (0-100%) indicating how well the resume matches the job description]

## MATCH VERDICT
[State clearly: "Your resume MATCHES the job description!" or "Your resume NEEDS IMPROVEMENT to match this job description"]

## MISSING SKILLS & KEYWORDS
[List specific skills, keywords, or qualifications mentioned in the job description that are MISSING from the resume]

## MATCHED SKILLS
[List the skills and qualifications from the job description that ARE present in the resume]

## IMPROVEMENT SUGGESTIONS
[Provide specific, actionable suggestions on how to improve the resume to better match this job description]

## SUMMARY
[Provide a brief 2-3 sentence summary of the overall assessment]

Be honest and thorough in your analysis. Focus on skills, experience, keywords, and qualifications that are critical for the job."""

    # Call the Ollama generate API to get AI analysis
    # Parameters:
    #   - model: The AI model to use (phi4-mini in this case)
    #   - prompt: The analysis prompt we constructed above
    # The generate function sends the prompt to the local Ollama server
    # and returns a response object containing the AI's generated text
    response = ollama.generate(
        model=model,
        prompt=prompt
    )

    # Return the generated text from the AI response
    # The response dictionary has a 'response' key containing the actual text
    return response['response']
