import os
from flask import Flask,render_template,request
from utils.pdf_parser import extract_text
from utils.sbert_ranker import rank_resumes_sbert

app = Flask(__name__)

UPLOAD_FOLER="resumes"
if not os.path.exists(UPLOAD_FOLER):
    os.makedirs(UPLOAD_FOLER)

app.config['UPLOAD_FOLDER']=UPLOAD_FOLER

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/rank",methods=["POST"])
def rank():
    job_description=request.form.get("job_description")
    files=request.files.getlist("resumes")
    resume_texts=[]
    filenames=[]
    for file in files:
        if file.filename.endswith(".pdf"):
            file_path=os.path.join(app.config['UPLOAD_FOLDER'],file.filename)
            file.save(file_path)
            text=extract_text(file_path)
            if text.strip():
                resume_texts.append(text)
                filenames.append(file.filename)
    if not resume_texts:
        return "No valid resumes uploaded. Please upload PDF files with extractable text."
    scores=rank_resumes_sbert(resume_texts,job_description)
    results=[]
    for filename,score in zip(filenames,scores):
        percentage=round(float(score)*100,2)
        results.append({"filename":filename,"score":percentage})
    results.sort(key=lambda x: x["score"],reverse=True)
    return render_template("result.html",results=results)

if __name__ == "__main__":
    app.run(debug=True)
        