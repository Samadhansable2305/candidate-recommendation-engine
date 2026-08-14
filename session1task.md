Problem Statement

Currently, Acceler8CX evaluates a candidate's resume only against the active job opening available when the candidate applies. Candidates who are not selected, or for whom no suitable role is available, are not automatically reconsidered for future job openings.

As a result, potentially qualified candidates may be overlooked even though their skills and experience could match future opportunities.

2. Current Acceler8CX Flow
Candidate applies through Gmail / Indeed
                ↓
          Nylas Mailbox
                ↓
       Resume Extraction
       / Indeed Scraping
                ↓
            S3 Bucket
                ↓
          AI Processing
                ↓
       Find Active JD
                ↓
        Resume vs JD Match
                ↓
      ┌─────────┼─────────┐
      ↓         ↓         ↓
  Selected  Not Selected  No Role

  Current limitation

Once the resume is evaluated against the current JD, it is not automatically reused when another JD becomes available in the future.


3. Proposed Solution

Create a Historical Candidate Talent Pool containing all previously received resumes, regardless of whether the candidate was selected, not selected, or had no role available.

When a new JD becomes active:

Analyze the new JD.
Search the historical candidate pool using RAG.
Retrieve relevant candidates.
Apply business filters.
Evaluate shortlisted candidates using the existing Llama model.
Rank the candidates.
Recommend suitable historical candidates to recruiters.

This allows Acceler8CX to rediscover previously received candidates for future job openings.

4. Where Generative AI Fits
GenAI is responsible for:
Understanding resume content.
Understanding Job Description requirements.
Semantic candidate retrieval.
Resume-to-JD comparison.
Skill-gap analysis.
Candidate reasoning and recommendation.
Traditional application logic remains responsible for:
Nylas email fetching.
Resume download / Indeed scraping.
S3 storage.
MongoDB operations.
Organisation/customer filtering.
Candidate and JD business rules.
Authentication and authorization.

5. Proposed Architecture
                         Acceler8CX
                             │
                       Nylas Mailbox
                             │
                             ▼
                    Candidate Application
                             │
                    Resume Extraction
                    / Indeed Scraping
                             │
                             ▼
                         S3 Bucket
                             │
                             ▼
                     Resume Processing
                             │
                    ┌────────┴────────┐
                    ↓                 ↓
                MongoDB          Embedding Model
                    │                 │
                    │                 ▼
                    │            Vector DB
                    │          Historical Talent
                    │               Pool
                    │                 │
                    └────────┬────────┘
                             │
                      New Active JD
                             │
                             ▼
                         LangGraph
                             │
                     ┌───────┴────────┐
                     ↓                ↓
                  JD Parser       RAG Retriever
                     │                │
                     └───────┬────────┘
                             ↓
                    Candidate Filtering
                             ↓
                      Llama Evaluation
                             ↓
                       Candidate Ranking
                             ↓
                    Recommendation Result
                             ↓
                         Recruiter




7. Role of LangGraph

LangGraph will orchestrate the complete candidate rediscovery workflow.

New JD
  ↓
JD Analysis
  ↓
RAG Retrieval
  ↓
Candidate Filtering
  ↓
Llama Evaluation
  ↓
Candidate Ranking
  ↓
Save Results
  ↓
Recommendation


9. AI Boundary

The system should use AI where reasoning or semantic understanding is required.

┌─────────────────────────────────────┐
│            AI Boundary              │
├─────────────────────────────────────┤
│ Resume understanding                │
│ JD understanding                    │
│ Embeddings / semantic retrieval     │
│ Resume ↔ JD matching                │
│ Skill gap analysis                  │
│ Candidate ranking/reasoning         │
└─────────────────────────────────────┘

Outside the AI boundary:

Nylas
S3
MongoDB
Authentication
Business rules
API processing
Email processing

10. Inputs and Outputs
Inputs

Resume:

Resume PDF
Candidate information
Resume S3 path

Job Description:

Job role
Description
Mandatory skills
Optional skills
Education requirements
Experience requirements
Organisation ID
Customer ID