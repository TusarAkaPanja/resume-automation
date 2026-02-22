import uuid
from django.db import models

# Create your models here.

class CandidateDetails(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True,max_length=255)
    phone = models.CharField(max_length=255, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    city = models.CharField(max_length=255, null=True, blank=True)
    state = models.CharField(max_length=255, null=True, blank=True)
    zip = models.CharField(max_length=255, null=True, blank=True)
    country = models.CharField(max_length=255, null=True, blank=True)
    website_links = models.JSONField(default=dict, null=True, blank=True)  # LinkedIn, GitHub, website, etc.
    projects_details = models.JSONField(default=list, null=True, blank=True)  # List of project objects
    education_details = models.JSONField(default=list, null=True, blank=True)  # List of education entries
    experience_details = models.JSONField(default=dict, null=True, blank=True)
    skills_details = models.JSONField(default=dict, null=True, blank=True)
    certifications_details = models.JSONField(default=dict, null=True, blank=True)
    awards_details = models.JSONField(default=dict, null=True, blank=True)
    publications_details = models.JSONField(default=dict, null=True, blank=True)
    patents_details = models.JSONField(default=dict, null=True, blank=True)
    languages_details = models.JSONField(default=dict, null=True, blank=True)
    interests_details = models.JSONField(default=dict, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.email}"

    class Meta:
        verbose_name = "Candidate Details"
        verbose_name_plural = "Candidate Details"
        ordering = ['-created_at']