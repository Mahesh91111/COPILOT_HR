from app.rag.rag_pipeline import index_resume

response = index_resume(
    "app/uploads/resumes/Mahesh_Resume.pdf"
)

print(response)