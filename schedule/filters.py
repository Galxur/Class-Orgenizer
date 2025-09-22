import django_filters
from .models import Schedule

class ScheduleFilter(django_filters.FilterSet):
    weekday = django_filters.CharFilter(field_name='weekday', lookup_expr='exact')

    class Meta:
        model = Schedule
        fields = ['weekday']