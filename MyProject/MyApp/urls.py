from django.urls import path

from . import views
urlpatterns=[
path('',views.index,name='index'),
path ("hadi",views.Hadi,name='hadi'),
path ("devid",views.devid,name='devid'),
path("simple/<str:name>",views.great,name='great'),
path("<str:user>",views.greet,name='greet')

]