from rest_framework import serializers
from .models import CandidateDetails


class CandidateDetailsSerializer(serializers.ModelSerializer):
    # Personal details fields
    name = serializers.CharField(required=True, max_length=255)
    email = serializers.EmailField(required=True, max_length=255)
    phone = serializers.CharField(required=False, allow_blank=True, max_length=255)
    address = serializers.CharField(required=False, allow_blank=True)
    city = serializers.CharField(required=False, allow_blank=True, max_length=255)
    state = serializers.CharField(required=False, allow_blank=True, max_length=255)
    zip = serializers.CharField(required=False, allow_blank=True, max_length=255)
    country = serializers.CharField(required=False, allow_blank=True, max_length=255)
    
    # Website links - stored in website_links JSON field
    linkedin_url = serializers.URLField(required=False, allow_blank=True, allow_null=True, write_only=True)
    github_url = serializers.URLField(required=False, allow_blank=True, allow_null=True, write_only=True)
    website_url = serializers.URLField(required=False, allow_blank=True, allow_null=True, write_only=True)
    other_links = serializers.JSONField(required=False, default=dict, write_only=True)
    website_links = serializers.JSONField(required=False, default=dict, read_only=True)
    
    # Project details structure - should be a list of projects
    # Each project should have: name, timeline, descriptions, technologies_used, published_links, other_links
    projects_details = serializers.JSONField(required=False, default=list)
    
    # Education details structure - should be a list of education entries
    education_details = serializers.JSONField(required=False, default=list)
    
    # Other details
    experience_details = serializers.JSONField(required=False, default=dict)
    skills_details = serializers.JSONField(required=False, default=dict)
    certifications_details = serializers.JSONField(required=False, default=dict)
    awards_details = serializers.JSONField(required=False, default=dict)
    publications_details = serializers.JSONField(required=False, default=dict)
    patents_details = serializers.JSONField(required=False, default=dict)
    languages_details = serializers.JSONField(required=False, default=dict)
    interests_details = serializers.JSONField(required=False, default=dict)

    class Meta:
        model = CandidateDetails
        fields = [
            'id', 'name', 'email', 'phone', 'address', 'city', 'state', 'zip', 'country',
            'linkedin_url', 'github_url', 'website_url', 'other_links', 'website_links',
            'projects_details', 'education_details', 'experience_details',
            'skills_details', 'certifications_details', 'awards_details',
            'publications_details', 'patents_details', 'languages_details',
            'interests_details', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate(self, data):
        """
        Validate that name and email are present in personal details
        """
        # Name and email are already required fields, but we'll add explicit validation
        if not data.get('name'):
            raise serializers.ValidationError({
                'name': 'Name is required in personal details.'
            })
        
        if not data.get('email'):
            raise serializers.ValidationError({
                'email': 'Email is required in personal details.'
            })
        
        # Validate project details structure if provided
        # Expected structure: list of dicts with name, timeline, descriptions, technologies_used, published_links, other_links
        if 'projects_details' in data and data['projects_details']:
            projects = data['projects_details']
            if isinstance(projects, list):
                for idx, project in enumerate(projects):
                    if not isinstance(project, dict):
                        raise serializers.ValidationError({
                            'projects_details': f'Project at index {idx} must be a dictionary.'
                        })
                    # Validate required fields for each project
                    if 'name' not in project or not project.get('name'):
                        raise serializers.ValidationError({
                            'projects_details': f'Project at index {idx} must have a "name" field.'
                        })
            else:
                raise serializers.ValidationError({
                    'projects_details': 'Projects details must be a list of project objects.'
                })
        
        # Validate education details structure if provided
        # Expected structure: list of education entries with full details
        if 'education_details' in data and data['education_details']:
            education = data['education_details']
            if isinstance(education, list):
                for idx, edu in enumerate(education):
                    if not isinstance(edu, dict):
                        raise serializers.ValidationError({
                            'education_details': f'Education entry at index {idx} must be a dictionary.'
                        })
            else:
                raise serializers.ValidationError({
                    'education_details': 'Education details must be a list of education entries.'
                })
        
        return data

    def create(self, validated_data):
        # Extract website links and store them in website_links field
        linkedin_url = validated_data.pop('linkedin_url', None)
        github_url = validated_data.pop('github_url', None)
        website_url = validated_data.pop('website_url', None)
        other_links = validated_data.pop('other_links', {})
        
        # Combine all website links
        website_links = {}
        if linkedin_url:
            website_links['linkedin'] = linkedin_url
        if github_url:
            website_links['github'] = github_url
        if website_url:
            website_links['website'] = website_url
        if other_links:
            website_links.update(other_links)
        
        # Store website links in the website_links field
        if website_links:
            validated_data['website_links'] = website_links
        
        return super().create(validated_data)
