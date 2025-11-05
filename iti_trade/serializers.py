from rest_framework import serializers

class TradeSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    name = serializers.CharField()
    category = serializers.CharField()
    duration_months = serializers.IntegerField()
    description = serializers.CharField()
    eligibility = serializers.CharField()
    certification = serializers.CharField()
    job_prospects = serializers.ListField(child=serializers.CharField())
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

class SkillSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    trade_id = serializers.CharField()
    name = serializers.CharField()
    level = serializers.ChoiceField(choices=['beginner', 'intermediate', 'advanced'])
    description = serializers.CharField()
    practical_hours_required = serializers.IntegerField()
    certification_available = serializers.BooleanField()
    created_at = serializers.DateTimeField(read_only=True)

class JobOpportunitySerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    trade_id = serializers.CharField()
    title = serializers.CharField()
    company = serializers.CharField()
    location = serializers.CharField()
    salary_range = serializers.CharField()
    employment_type = serializers.ChoiceField(
        choices=['full_time', 'part_time', 'contract', 'internship']
    )
    description = serializers.CharField()
    required_skills = serializers.ListField(child=serializers.CharField())
    experience_required = serializers.CharField()
    application_deadline = serializers.DateTimeField()
    contact_email = serializers.EmailField()
    is_active = serializers.BooleanField(default=True)
    created_at = serializers.DateTimeField(read_only=True)

class SearchJobSerializer(serializers.Serializer):
    query = serializers.CharField(required=True)
    location = serializers.CharField(required=False, allow_blank=True)