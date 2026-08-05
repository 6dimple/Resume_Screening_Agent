# AI Resume Screening Agent

## Overview

The **AI Resume Screening Agent** is an intelligent recruitment assistant that helps recruiters automatically screen and rank multiple resumes against a given Job Description (JD).

The application extracts text from uploaded PDF resumes, compares each resume with the job description using **TF-IDF and Cosine Similarity**, and leverages a local **Llama 3.2** model through **Ollama** to analyze candidate skills, experience, education, strengths, and overall suitability.

The final output includes ranked candidates with detailed AI-generated insights and downloadable CSV and JSON reports.

---

## Features

* Upload a Job Description (.txt)
* Upload multiple PDF resumes
* Extract text from PDF resumes
* Calculate resume similarity using TF-IDF and Cosine Similarity
* AI-powered resume analysis using Ollama (Llama 3.2)
* Identify matching and missing skills
* Evaluate candidate experience and education
* Generate a final weighted score
* Rank candidates automatically
* Download results as CSV and JSON
* Simple and interactive Streamlit interface

---

## Technology Stack

* Python 3.x
* Streamlit
* Ollama
* Llama 3.2
* Scikit-learn
* Pandas
* PyPDF2
* Python-dotenv

---

## Project Structure

```text
Resume_Screening_Agent/
│
├── app.py
├── prompts.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sample_jd.txt
│
├── sample_resumes/
│   ├── Resume1.pdf
│   ├── Resume2.pdf
│   └── Resume3.pdf
│
├── outputs/
│
└── utils/
    ├── pdf_reader.py
    ├── scorer.py
    ├── parser.py
    └── gemini.py
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Resume_Screening_Agent.git

cd Resume_Screening_Agent
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install Ollama from:

https://ollama.com/download

Pull the required model:

```bash
ollama pull llama3.2
```

Verify the installation:

```bash
ollama list
```

---

## Run the Application

Start the Ollama service if it is not already running.

Then launch the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## How to Use

1. Launch the Streamlit application.
2. Upload the Job Description (.txt).
3. Upload one or more PDF resumes.
4. Click **Screen Resumes**.
5. Review the ranked candidates.
6. Download the results as CSV or JSON.

---

## Scoring Method

The application combines traditional NLP techniques with AI analysis to compute a final score.

| Component         | Weight |
| ----------------- | -----: |
| TF-IDF Similarity |    40% |
| Skill Match       |    30% |
| Experience Score  |    20% |
| Education Score   |    10% |

**Final Score =**

```
0.4 × Similarity
+ 0.3 × Skill Match
+ 0.2 × Experience
+ 0.1 × Education
```

---

## AI Workflow

1. Read the Job Description.
2. Extract text from uploaded PDF resumes.
3. Compute TF-IDF similarity between the resume and the JD.
4. Send the JD and resume text to the local Llama 3.2 model using Ollama.
5. Extract:

   * Matching Skills
   * Missing Skills
   * Experience Summary
   * Education Summary
   * Recommendation
6. Calculate the final weighted score.
7. Rank all candidates.
8. Export the results.

---

## Sample Output

The application displays a ranked table containing:

* Resume Name
* Similarity Score
* Skill Score
* Experience Score
* Education Score
* Final Score
* Recommendation
* AI-generated Reason

The results can be downloaded in both CSV and JSON formats.

---

## Future Improvements

* OCR support for scanned resumes
* Support for DOCX resumes
* Semantic similarity using Sentence Transformers
* ATS compatibility score
* Multi-language resume support
* Resume preview within the application
* Authentication and recruiter dashboard

---

## Limitations

* Supports only PDF resumes.
* Text extraction quality depends on the PDF structure.
* AI analysis depends on the locally available Ollama model.
* Complex resume layouts may affect extraction accuracy.

---

## Screenshots

Add screenshots of the following:

* Home Page
* Resume Upload
* Screening Results
* CSV Download
* JSON Download

Store the images inside a `Output/` folder.

---

## Future Scope

This project can be extended into a complete Applicant Tracking System (ATS) by integrating:

* Resume database
* Candidate profiles
* Interview scheduling
* Email notifications
* Job posting management
* Recruiter authentication
* Cloud deployment

---

## Development Note

During the initial implementation, I planned to use the **Google Gemini API** for resume analysis. However, I encountered API quota and billing limitations (`429 RESOURCE_EXHAUSTED`), which prevented further requests using my available credits.

To ensure the project remained fully functional and reproducible without requiring paid API access, I migrated the application to **Ollama** with the locally hosted **Llama 3.2** model. This required updating the LLM integration while keeping the overall project workflow and functionality unchanged.

This experience also helped me understand how to design AI applications with interchangeable LLM backends and adapt to real-world deployment constraints.

