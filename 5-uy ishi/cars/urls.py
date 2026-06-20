from django.urls import path

from .views import CarsApiView, CarBrandApiView, CarsDetailApiView, CarBrandDetailApiView, CommentApiView, \
    CommentDetailApiView

urlpatterns = [

    path('car_brand/', CarBrandApiView.as_view()),
    path('car_brand/<int:pk>', CarBrandDetailApiView.as_view()),
    path('cars/', CarsApiView.as_view()),
    path('cars/<int:pk>', CarsDetailApiView.as_view()),
    path('cars/brands/<int:brand_id>/', CarsApiView.as_view()),
    path('comments/', CommentApiView.as_view()),
    path('comments/<int:pk>/', CommentDetailApiView.as_view()),
    path('cars/<int:car_id>/comments/', CommentApiView.as_view()),
]


