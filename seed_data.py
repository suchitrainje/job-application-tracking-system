from app.db.database import SessionLocal
from app.db.models import User, Job

db = SessionLocal()

# create candidate user
candidate = User(
    email="candidate@test.com",
    password="test123",
    role="candidate"
)

# create job
job = Job(
    title="Backend Developer",
    status="open",
    company_id=1
)

db.add(candidate)
db.add(job)
db.commit()

print("Candidate ID:", candidate.id)
print("Job ID:", job.id)

db.close()
