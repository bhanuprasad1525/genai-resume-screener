from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_keywords(text):
    words = set(text.lower().split())
    keywords = [w for w in words if len(w) > 3]
    return keywords

def match_resumes(resumes, jd_text):
    jd_embedding = model.encode([jd_text])[0]
    jd_keywords = extract_keywords(jd_text)

    results = []
    for resume in resumes:
        resume_embedding = model.encode([resume["text"]])[0]
        similarity = cosine_similarity([jd_embedding], [resume_embedding])[0][0]

        resume_keywords = extract_keywords(resume["text"])
        matched = list(set(jd_keywords) & set(resume_keywords))
        missing = list(set(jd_keywords) - set(resume_keywords))

        results.append({
            "filename": resume["filename"],
            "match_percent": round(similarity * 100, 2),
            "text": resume["text"],
            "matched_keywords": matched[:10],
            "missing_keywords": missing[:10],
        })
    return sorted(results, key=lambda x: x["match_percent"], reverse=True)
