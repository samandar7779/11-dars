from django.urls import path, include

# from .views import CarsApiView, CarBrandApiView, CarsDetailApiView, CarBrandDetailApiView, CommentApiView,
#     CommentDetailApiView


from .views import CarBrandViewSet,CommentViewSet, CarsViewSet,CarsPageAPIView,CarsLimitAPIView,CarsCursorAPIView
from rest_framework.routers import DefaultRouter

router=DefaultRouter()

router.register('brands/',CarBrandViewSet)
router.register('cars/',CarsViewSet)
router.register('comments/',CommentViewSet)
router.register('page/', CarsPageAPIView )
router.register('limit/', CarsLimitAPIView)
router.register('cursor/', CarsCursorAPIView)


urlpatterns=[
    path('', include(router.urls)),
]


# urlpatterns = [
#
#     path('car_brand/', CarBrandApiView.as_view()),
#     path('car_brand/<int:pk>', CarBrandDetailApiView.as_view()),
#     path('cars/', CarsApiView.as_view()),
#     path('cars/<int:pk>', CarsDetailApiView.as_view()),
#     path('cars/brands/<int:brand_id>/', CarsApiView.as_view()),
#     path('comments/', CommentApiView.as_view()),
#     path('comments/<int:pk>/', CommentDetailApiView.as_view()),
#     path('cars/<int:car_id>/comments/', CommentApiView.as_view()),
# ]


