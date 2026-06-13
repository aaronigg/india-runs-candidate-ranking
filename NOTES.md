# Intelligent Candidate Discovery & Ranking

## Approach

Scoring based on:

### Experience
+30 → 5–9 years

### Title Matching
+30 → AI / ML / NLP / Recommendation titles

### Skill Matching
+10 per target skill:
- Embeddings
- Retrieval
- Information Retrieval
- Pinecone
- FAISS
- Weaviate
- Qdrant
- Recommendation

### Behavioral Signals
+20 Open to work
+10 Relocation
+20 Recruiter response > 0.7
+20 Notice <= 30
-20 Notice > 90

### Negative Filtering
-50:
- Accountant
- Marketing
- HR
- Mechanical
- Customer Support
- Sales

## Final Result

Processed:
100,000 candidate profiles

Approach:

* Experience scoring
* Skill matching
* Title relevance
* Behavioral signals

Output:
submission.csv

Validation:
Submission is valid.