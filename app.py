# =============================================================================
# Resume Optimizer - Main Application
# =============================================================================
# This is the main Streamlit web application for the Resume Optimizer.
# It provides a user-friendly interface to upload resumes and analyze them
# against job descriptions using AI.
# =============================================================================

# Import Streamlit library for building the web interface
# Streamlit is a Python framework for creating web apps with minimal code
import streamlit as st

# Import functions from our custom resume_analyzer module
# - extract_text_from_pdf: Extracts text from uploaded PDF files
# - analyze_resume: Analyzes resume against job description using AI
from resume_analyzer import extract_text_from_pdf, analyze_resume

# Import the time module for measuring execution time
# We'll use this to show how long the analysis takes
import time


# =============================================================================
# Page Configuration
# =============================================================================
# Configure the Streamlit page settings
# This must be called before any other Streamlit commands
st.set_page_config(
    # Set the browser tab title
    page_title="Resume Optimizer",
    # Set the page icon (emoji shown in browser tab)
    page_icon="📄",
    # Use wide layout for more space (default is centered narrow)
    layout="wide"
)


# =============================================================================
# Header Section
# =============================================================================
# Display the main title and description of the application
# Using Streamlit's markdown rendering for formatted text

# Main title of the application (H1)
st.title("📄 Resume Optimizer")

# Subtitle / description
st.markdown("### AI-Powered Resume Analysis")

# Detailed description explaining what the app does
st.markdown("Upload your resume and compare it against a job description to see how well it matches!")


# =============================================================================
# Input Section - Two Columns Layout
# =============================================================================
# Create a two-column layout for the input sections
# This allows users to upload resume and enter job description side by side

# Create two equal-width columns (1:1 ratio)
col1, col2 = st.columns([1, 1])


# =============================================================================
# Column 1: Resume Upload Section
# =============================================================================
# This section handles PDF file upload for the resume

# Use the first column for resume upload
with col1:
    # Display section header
    st.subheader("1. Upload Your Resume")
    
    # Create a file uploader widget
    # Parameters:
    #   - "Choose a PDF file": Label shown to user
    #   - type="pdf": Only accept PDF files
    # Returns: File object if file uploaded, None otherwise
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    
    # Check if a file has been uploaded
    if uploaded_file:
        # Show success message when file is uploaded
        st.success("✅ PDF uploaded successfully!")
        
        # Show a spinner while extracting text (provides visual feedback)
        with st.spinner("Extracting text from PDF..."):
            try:
                # Call the function to extract text from the PDF
                resume_text = extract_text_from_pdf(uploaded_file)
                
                # Create an expandable section to preview extracted text
                # This allows users to verify their resume was read correctly
                with st.expander("Preview extracted resume text"):
                    # Display the extracted text in a text area (read-only)
                    # height=300 gives enough space to scroll through the content
                    st.text_area("Resume Content", resume_text, height=300)
                    
            except Exception as e:
                # If text extraction fails, show error message
                st.error(f"Error extracting text: {e}")
                # Set resume_text to None so analysis can't proceed
                resume_text = None
    else:
        # No file uploaded yet - set resume_text to None
        resume_text = None


# =============================================================================
# Column 2: Job Description Input Section
# =============================================================================
# This section allows users to paste or type the job description

# Use the second column for job description input
with col2:
    # Display section header
    st.subheader("2. Enter Job Description")
    
    # Create a text area for entering job description
    # Parameters:
    #   - "Paste the job description here": Label shown to user
    #   - height=300: Sets the height of the text area
    #   - placeholder: Hint text shown when empty
    # Returns: String containing the entered text
    job_description = st.text_area("Paste the job description here", height=300, placeholder="Enter the job description...")
    
    # Check if job description has been entered
    if job_description:
        # Show success message when job description is provided
        st.success("✅ Job description entered!")


# =============================================================================
# Divider
# =============================================================================
# Add a horizontal line to visually separate input from action area
st.markdown("---")


# =============================================================================
# Analyze Button and Results Section
# =============================================================================
# This section handles the analysis trigger and displays results

# Create a primary button to initiate the analysis
# Parameters:
#   - "🔍 Analyze Resume": Button text with emoji
#   - type="primary": Use the main accent color (blue)
#   - disabled=not (resume_text and job_description): Disable button until both inputs are ready
if st.button("🔍 Analyze Resume", type="primary", disabled=not (resume_text and job_description)):
    
    # Validate that resume text was successfully extracted
    if not resume_text:
        # Show error if no resume uploaded
        st.error("Please upload a resume PDF first!")
        
    # Validate that job description was provided
    elif not job_description:
        # Show error if no job description entered
        st.error("Please enter a job description!")
        
    # If both inputs are valid, proceed with analysis
    else:
        # Show spinner during analysis (AI processing takes time)
        with st.spinner("Analyzing your resume... This may take a moment..."):
            try:
                # Record the start time to measure execution duration
                start_time = time.time()
                
                # Call the analyze_resume function from our module
                # This sends the resume and job description to Ollama AI
                # Parameters passed:
                #   - resume_text: The extracted PDF text
                #   - job_description: The job description entered by user
                #   - model: Will use the default 'phi4-mini' from our module
                result = analyze_resume(resume_text, job_description)
                
                # Calculate elapsed time for the analysis
                elapsed = time.time() - start_time
                
                # =================================================================
                # Display Results Section
                # =================================================================
                
                # Add horizontal line before results
                st.markdown("---")
                
                # Display results section header
                st.subheader("📊 Analysis Results")
                
                # Show how long the analysis took
                st.info(f"Analysis completed in {elapsed:.1f} seconds")
                
                # Display the AI-generated analysis result
                # Using markdown to render the formatted response
                st.markdown(result)
                
                # Add another horizontal line after results
                st.markdown("---")
                
                # Show completion message
                st.success("Analysis complete!")
                
            except Exception as e:
                # Handle any errors that occur during analysis
                st.error(f"Error during analysis: {e}")
                
                # Provide helpful troubleshooting information
                st.info("Make sure Ollama is running and the phi4-mini model is installed.")


# =============================================================================
# Help / Instructions Section
# =============================================================================
# Create an expandable section with usage instructions
# This helps new users understand how to use the application

# Create expander widget (collapsible by default)
with st.expander("ℹ️ How to use"):
    # Display formatted markdown with instructions
    st.markdown("""
    **Instructions:**
    1. Upload your resume as a PDF file
    2. Paste the job description you're applying for
    3. Click "Analyze Resume" to get AI-powered feedback
    
    **What you get:**
    - Match score percentage
    - Missing skills & keywords
    - Specific improvement suggestions
    - Overall verdict
    """)


# =============================================================================
# Settings Section
# =============================================================================
# Create an expandable settings section for model selection

# Create another expander for settings
with st.expander("⚙️ Settings"):
    # Create a dropdown select box for choosing the AI model
    # Parameters:
    #   - "Select AI Model": Label for the dropdown
    #   - ["phi4-mini", "glm4"]: Available model options
    #   - index=0: Default selection (phi4-mini - faster and lighter)
    model = st.selectbox("Select AI Model", ["phi4-mini", "glm4"], index=0)
    
    # Display the currently selected model
    st.info(f"Currently using: {model}")
