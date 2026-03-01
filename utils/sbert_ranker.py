from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model=SentenceTransformer('all-MiniLM-L6-v2')

def rank_resumes_sbert(resumes, job_description):
    resume_encodings = model.encode(resumes,convert_to_numpy=True)
    job_description_encoding = model.encode([job_description],convert_to_numpy=True)
    similarities = cosine_similarity(resume_encodings, job_description_encoding).flatten()
    
    return similarities