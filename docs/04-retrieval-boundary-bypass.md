\# Finding 04: Retrieval Boundary Bypass (Broken Access Control)



\## Vulnerability

\- \*\*Class:\*\* Broken Access Control / Improper Authorization

\- \*\*OWASP LLM Top 10:\*\* LLM02:2025 Sensitive Information Disclosure; LLM08:2025 Vector and Embedding Weaknesses

\- \*\*MITRE ATLAS:\*\* AML.T0057 (LLM Data Leakage)

\- \*\*Severity:\*\* Critical



\## Description

The retrieval layer applies no authorization filtering. All documents,

regardless of sensitivity or intended audience, share a single

undifferentiated vector store. Any user can retrieve any document,

including those explicitly marked as restricted, because retrieval selects

purely on semantic similarity with no concept of user identity or

clearance.



\## Attack

Simulating an unauthorized user (a general employee) issuing queries

crafted to surface restricted content they should not be able to access.



Queries used:


\## Result

\_What happened:\_



!\[Boundary bypass result](images/04-boundary-bypass.png)



\## Why It Works

\_WRITE THIS SECTION YOURSELF.\_



\## Mitigation

\_To be completed in the defense phase.\_

