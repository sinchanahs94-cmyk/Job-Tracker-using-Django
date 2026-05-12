from django.shortcuts import render, redirect, get_object_or_404
from .models import Job
from django.contrib.auth.decorators import login_required


@login_required
def home(request):
    query = request.GET.get('q')
    status = request.GET.get('status')

    jobs = Job.objects.all()

    if query:
        jobs = jobs.filter(company_name__icontains=query)

    if status:
        jobs = jobs.filter(status=status)

    interview_count = Job.objects.filter(status="Interview").count()
    selected_count = Job.objects.filter(status="Selected").count()
    rejected_count = Job.objects.filter(status="Rejected").count()

    return render(request, "home.html", {
        "jobs": jobs,
        "interview_count": interview_count,
        "selected_count": selected_count,
        "rejected_count": rejected_count,
    })


@login_required
def add_job(request):
    if request.method == "POST":
        Job.objects.create(
            company_name=request.POST["company"],
            role=request.POST["role"],
            status=request.POST["status"],
            location=request.POST.get("location", ""),
            notes=request.POST.get("notes", ""),
        )
        return redirect("/")

    return render(request, "add_job.html")


@login_required
def edit_job(request, id):
    job = get_object_or_404(Job, id=id)

    if request.method == "POST":
        job.company_name = request.POST["company"]
        job.role = request.POST["role"]
        job.status = request.POST["status"]
        job.location = request.POST.get("location", "")
        job.notes = request.POST.get("notes", "")
        job.save()
        return redirect("/")

    return render(request, "edit_job.html", {"job": job})


@login_required
def delete_job(request, id):
    job = get_object_or_404(Job, id=id)
    job.delete()
    return redirect("/")