from job.models import JobPosting

def run():
    JobPosting.objects.create(
        title="Python Developer",
        description="Looking for a Django expert",
        company="TechCorp",
        location="Pune"
    )

    JobPosting.objects.create(
        title="Frontend Developer",
        description="React.js + Angular",
        company="WebWorks",
        location="Bangalore"
    )
