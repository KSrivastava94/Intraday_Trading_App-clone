from django.urls import path
from .views import GenerateSignalView

urlpatterns = [
    path('generate-signal/<str:symbol>/', GenerateSignalView.as_view(), name='generate-signal'),
]

