from django.urls import path, include

from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()

router.register('tables', views.TableViewSet)
router.register('tickets', views.TicketViewSet)
router.register('checkin', views.CheckInViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard', views.DashboardView.as_view(), name='dashboard')
]