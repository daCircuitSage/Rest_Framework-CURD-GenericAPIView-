from django.contrib import admin
from django.urls import path
from app1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('studata/', views.Student_data.as_view()),
    # path('studata/', views.Student_create.as_view()),
    # path('studata/<int:pk>', views.Student_retrieve.as_view()),
    # path('studata/<int:pk>', views.Student_update.as_view()),
    # path('studata/<int:pk>', views.Student_destroy.as_view()),
]
