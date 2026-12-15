import streamlit as st
from PyPDF2 import PdfReader
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Function to extract text from PDF
def extract_text_from_pdf(file):
    pdf = PdfReader(file)
    text = ""
    for page in pdf.pages:
        content = page.extract_text()
        if content:
            text += content
    return text

# Function to extract keywords
def extract_keywords(text, top_n=10):
    vectorizer = TfidfVectorizer(stop_words='english', max_features=top_n)
    vectors = vectorizer.fit_transform([text])
    return vectorizer.get_feature_names_out()

# Function to rank and compare resumes
def analyze_resume(jd, resume_text, file_name):
    # Combine for TF-IDF
    documents = [jd, resume_text]
    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform(documents)
    
    jd_vec = vectors[0]
    resume_vec = vectors[1]
    
    # Cosine Similarity
    match_pct = cosine_similarity([jd_vec.toarray()[0]], [resume_vec.toarray()[0]])[0][0] * 100

    jd_keywords = extract_keywords(jd)
    resume_keywords = extract_keywords(resume_text)

    matched = list(set(jd_keywords) & set(resume_keywords))
    missing = list(set(jd_keywords) - set(resume_keywords))

    # Create a simple summary
    summary = (
        f"✅ Good at: {', '.join(matched)}. "
        f"⚠️ Needs improvement in: {', '.join(missing)}."
    )

    return {
        "Name": file_name,
        "Match %": round(match_pct, 2),
        "Key Skills": ", ".join(matched),
        "Gap": ", ".join(missing),
        "Summary": summary
    }

# Streamlit UI
st.title("🔍 AI Resume Screener")

jd_input = st.text_area("📄 Paste Job Description")
uploaded_files = st.file_uploader("📤 Upload Resumes (.pdf)", type="pdf", accept_multiple_files=True)

if jd_input and uploaded_files and st.button("🚀 Screen Resumes"):
    all_results = []

    for file in uploaded_files:
        resume_text = extract_text_from_pdf(file)
        result = analyze_resume(jd_input, resume_text, file.name)
        all_results.append(result)

    df = pd.DataFrame(all_results)
    st.dataframe(df)

    # Downloadable CSV
    csv = df.to_csv(index=False)
    st.download_button("⬇️ Download CSV", csv, "resume_screening_results.csv", "text/csv")
