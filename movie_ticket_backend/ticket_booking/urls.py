from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Humari banayi hui saari APIs ab /api/ ke aage lagengi
    path('api/', include('core.urls')), 
]