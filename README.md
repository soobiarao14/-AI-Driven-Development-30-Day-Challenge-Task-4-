# -AI-Driven-Development-30-Day-Challenge-Task-4-
6. Practical Task — Build the Study Notes Summarizer &amp; Quiz Generator Agent
7. Sobia rao
Study Notes Summarizer & Quiz Generator
A Streamlit-based AI assistant that extracts text from PDFs, generates study notes, and creates quizzes automatically.



🚀 Features
✅ 1. PDF Upload
Upload any PDF file.
Text is extracted using PyPDF2.




✅ 2. AI Summary Generator



Extracted text is summarized using AI (Gemini via OpenAI Agents SDK).
Summary formats include
Detailed
Concise
Bullet points
If AI is unavailable, a fallback summary is automatically generated.


✅ 3. Quiz Generator
Uses original PDF text to generate quizzes.
Two quiz types:
MCQ
Mixed (MCQ + Short Questions)
Built-in fallback quiz generator ensures quizzes still work even without AI.
✅ 4. Interactive Quiz Module
Users can take the quiz instantly.
Select answers and submit.
Score with correct answers & explanations is generated.




🏗️ Tech Stack
Component	Technology
UI	Streamlit
PDF Processing	PyPDF2
AI Model	Gemini (via OpenAI Agents SDK) or GPT
Local Tool Provider	Context7 MCP
Environment	Python 3.9+

📦 Installation
1️⃣ Clone the project
git clone <your-repo-link>
cd task44
2️⃣ Create Virtual Environment
python -m venv .venv
3️⃣ Activate Environment
Windows:
.venv\Scripts\activate
Mac/Linux:
source .venv/bin/activate
4️⃣ Install Dependencies
pip install streamlit PyPDF2 openai
5️⃣ (Optional) Install via uv
If you're using uv:
uv add streamlit PyPDF2 openai

🔑 Environment Variables
Create a .env file:
OPENAI_API_KEY=your_openai_key
For Context7 MCP, ensure .gemini/settings.json is properly configured:
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"],
      "env": {
        "CONTEXT7_API_KEY": "your_key_here"
      }
    }
  }
}

▶️ Run the App
streamlit run main.py

📂 Project Structure
task44/
│── .venv/
│── .gemini/
│   └── settings.json
│── uploads/
│── main.py
│── README.md
│── pyproject.toml
└── screenshot.png (optional)

🧠 How It Works
User uploads a PDF

PyPDF2 extracts raw text
AI generates study notes
AI or fallback logic generates quiz
User solves quiz
Score + correct answers displayed

❤️ Credits
Developed by Soobia Rao
Powered by Streamlit + Gemini + Context7 MCP + PyPDF2
