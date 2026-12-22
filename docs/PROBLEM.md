\# Problem Statement



\## Who is the user?



The primary user is a recruiter or HR executive at a small or mid-size company or startup. These teams usually have no dedicated recruitment software and often screen resumes by hand from email or job portals. A secondary user is the candidate, who uploads a resume and applies for a job.



\## What problem do they face?



A single job opening can attract 200 or more resumes. Reading each one takes 2-3 minutes, so a first screening round costs a recruiter a full working day or more. Under that time pressure, good candidates get missed.



Keyword filters make this worse. They match exact words, so a candidate who wrote "built REST APIs using Node.js" can be rejected for a job asking for "backend development", while a resume stuffed with buzzwords passes. Resumes also come in many layouts, and screening decisions vary from one recruiter to another and from morning to evening, which makes them inconsistent. Names, gender and college can also bias a recruiter without them realising it.



\## How does HireIQ solve it?



The recruiter creates a job and uploads resumes in bulk. For each resume, HireIQ:



1\. Extracts the text and uses an LLM to convert it into structured data (skills, experience, education, projects).

2\. Compares the candidate with the job using semantic matching (embeddings), so related skills count even when the wording differs.

3\. Scores the match using both meaning and required-skill coverage.

4\. Explains the score in plain language, for example "matches 7 of 10 required skills, missing Docker, 2 years of experience against 3 required."



At the end, the recruiter sees a ranked list of candidates with scores and explanations, and can move them through a hiring pipeline (Applied, Screened, Interview, Offer). An email assistant drafts shortlist or rejection messages, and the recruiter approves each one before it is sent. A blind screening mode hides name, gender and college while scoring.



\## How will I measure success?



1\. \*\*Screening time:\*\* the time to screen 50 resumes manually compared with using HireIQ. Target: at least 70% less time.

2\. \*\*Ranking accuracy:\*\* I will hand-label a set of about 20 resumes for one job, then check how many of the truly best candidates appear in HireIQ's top 5. Target: 80% or higher.



Both numbers will be measured and recorded in the README, not estimated.



\## What is out of scope for v1?



\- Video or live interviews

\- Payroll, onboarding and other HR modules beyond hiring

\- Mobile app

\- Integration with job portals such as LinkedIn or Naukri

\- Fully automatic hiring decisions: a human always makes the final call

