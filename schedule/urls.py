from rest_framework_nested import routers
from schedule import views
from rest_framework.routers import DefaultRouter
from .views import ScheduleView

router = DefaultRouter()
router.register(r'schedule', ScheduleView,basename='schedule')


urlpatterns = router.urls