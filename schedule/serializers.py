from rest_framework.fields import HiddenField, SerializerMethodField
from rest_framework.relations import HyperlinkedIdentityField

from .models import Schedule ,UserProfile
from rest_framework import serializers

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class ScheduleSerializer(serializers.ModelSerializer):
    # user = UserProfileSerializer(HiddenField(default=UserProfile))
    class Meta:
        model = Schedule
        fields = ['user','weekday','subject', 'start_time', 'end_time', 'teachers_name', 'gonna_happen']
        # read_only_fields = ['user']
