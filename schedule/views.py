from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
from .models import Schedule
from .serializers import ScheduleSerializer
from .filters import ScheduleFilter

class ScheduleView(viewsets.ModelViewSet):
    queryset = Schedule.objects.all().order_by('weekday','start_time')
    permission_classes = [IsAuthenticated]
    serializer_class = ScheduleSerializer
    search_fields = ['subject','teachers_name']
    # ordering_fields = ['start_time','weekday']
    filter_class = ScheduleFilter
    filterset_fields = ['gonna_happen']

    def get_serializer_context(self):
        return {'request': self.request}
