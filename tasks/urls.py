from django.urls import include, path
from . import views
from .views import task_list
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet

router = DefaultRouter()
router.register(r'api/tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle_task'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', views.signup_view, name='signup'),
    path("edit-task/<int:task_id>/", views.edit_task, name="edit_task"),
    path("create-task/", views.create_task, name="create_task"),
    path('', include(router.urls)),

    
]
