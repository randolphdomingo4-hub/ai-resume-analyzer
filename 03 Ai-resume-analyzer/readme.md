# AI Resume Analyzer V1

A beginner Python project that analyzes a resume against a job description and provides a match score, matched skills, missing skills, improvement suggestions, and enhanced resume bullet examples.

## Features
- Accepts resume text
- Accepts job description
- Calculates match score
- Detects matched skills
- Detects missing skills
- Generates improvement suggestions
- Generates improved resume bullet examples

## Skills Used
- Python fundamentals
- Functions
- Lists and loops
- String processing
- String methods (.lower(), .join())
- Keyword matching
- Match score calculation
- Recommendation system logic
- Resume analysis
- Basic text generation

## Sample Output

Resume Text:
I have experience in manufacturing, troubleshooting, documentation, root cause analysis, and process improvement.

Job Description:
We need an engineer with manufacturing experience, troubleshooting skills, documentation, process improvement, quality, automation, and data analysis.

Output:

--- AI Resume Analyzer Report ---
Match Score: 57%

Matched Skills:
['process improvement', 'documentation', 'troubleshooting', 'manufacturing']

Missing Skills:
['automation', 'data analysis', 'quality']

Suggestions:
- Add a resume bullet showing experience with automation.
- Add a resume bullet showing experience with data analysis.
- Add a resume bullet showing experience with quality.

Improved Bullet Point Example:
- Supported engineering operations by developing experience related to automation, data analysis, quality, improving alignment with job requirements.

## How to Run

1. Download or clone this repository.
2. Open the project folder.
3. Run the Python file:

`python app.py`

4. Paste your resume text.
5. Paste the job description.
6. Review the analysis report.

## Future Improvements
- Add OpenAI or Gemini API integration
- Add ATS compatibility scoring
- Add resume section analysis
- Add grammar correction
- Add PDF resume upload support
- Add role-specific recommendations
- Add Streamlit web interface
- Export analysis report to PDF