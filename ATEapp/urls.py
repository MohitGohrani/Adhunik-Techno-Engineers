from django.urls import path
from .views import *

urlpatterns = [
path('home',home,name="home"),
path('about',about,name="about"),
path('service',service,name="service"),
path('completedprojects',completedproject,name="completedprojects"),
path('ongoingprojects',ongoingproject,name="ongoingprojects"),
path('contacts',contact,name="contacts"),
path('formsubmit',success,name="formsubmit"),
# path('blogs',blog,name="bogs"),

]

