# Gemini Agent: Study Notes Summarizer & Quiz Generator

## Objective
Create an agent that:
1. Summarizes PDFs into clear, concise study notes.
2. Generates quizzes (MCQs or mixed-style) from the original PDF.

## Tools
- OpenAgents SDK
- Streamlit (for UI)
- PyPDF (for PDF extraction)
- Context7 MCP (connected)
- Gemini CLI

## Workflow
1. **PDF Upload & Extraction**
   - User uploads a PDF via Streamlit interface.
   - Extract text using PyPDF.
   - Save extracted text in memory for summary and quiz generation.

2. **Summarization**
   - Generate a clean, student-friendly summary.
   - UI should allow flexibility: card, block, container, etc.

3. **Quiz Generation**
   - From the **original PDF text**, generate:
     - Multiple Choice Questions (MCQs)
     - Optional mixed-style questions
   - Include correct answers for MCQs.

## Gemini Agent Instructions
- Input: PDF file uploaded by user.
- Output:
  - Summarized study notes in chosen UI format.
  - Quiz with questions & answers (display in Streamlit).

## Python Integration (main.py)
- Use OpenAgents SDK to orchestrate the workflow.
- Streamlit handles file upload and displaying results.
- PyPDF extracts text from uploaded PDF.
- Agent decides: summarize first → then generate quiz.
