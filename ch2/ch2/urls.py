from django.contrib import admin
from django.urls import path
from app2 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('studata/', views.LC_Student_data.as_view()),
    path('studata/<int:pk>', views.MFY_Student_data.as_view()),
]
