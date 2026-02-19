
from django.urls import path
from .import views
urlpatterns=[
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('services/',views.services,name='services'),
    path('contact/',views.contact,name='contact'),

# Features links
    path('skills/', views.skills, name='skills'),
    path('tools/', views.tools, name='tools'),
    path('growth/', views.growth, name='growth'),
]