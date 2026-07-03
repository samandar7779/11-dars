from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView, ListCreateAPIView
from .models import Cars, CarBrand, Comment
from .serializers import CarsSerializers, CarBrandSerializers, CommentSerializer, CarsSerializerForDetail
from .permissions import IsAdminOrReadOnly, IsAuthenticatedCreateOnly
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .pagination import (
    MyPageNumberPagination,
    MyLimitOffsetPagination,
    MyCursorPagination
)


class CarsPageAPIView(ListAPIView):
    queryset = Cars.objects.all()
    serializer_class = CarsSerializers

    pagination_class = MyPageNumberPagination

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ['price', 'year']
    search_fields = ['name']
    ordering_fields = ['price', 'year', 'id']


class CarsLimitAPIView(ListAPIView):
    queryset = Cars.objects.all()
    serializer_class = CarsSerializers

    pagination_class = MyLimitOffsetPagination

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ['price', 'year']
    search_fields = ['name']
    ordering_fields = ['price', 'year']


class CarsCursorAPIView(ListAPIView):
    queryset = Cars.objects.all()
    serializer_class = CarsSerializers

    pagination_class = MyCursorPagination

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ['price', 'year']
    search_fields = ['name']
    ordering_fields = ['price', 'year']


class CarBrandViewSet(ModelViewSet):
    queryset = CarBrand.objects.all().prefetch_related('car_set')
    serializer_class = CarBrandSerializers
    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return CarsSerializerForDetail
        return self.serializer_class



class CarsViewSet(ModelViewSet):
    queryset = Cars.objects.all()
    serializer_class = CarsSerializers


class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer





# class CarBrandApiView(ListAPIView):
#     queryset = CarBrand.objects.all()
#     serializer_class = CarBrandSerializers
#     permission_classes = [IsAdminOrReadOnly]
#
#
# class CarsApiView(ListAPIView):
#     serializer_class = CarsSerializers
#     permission_classes = [IsAdminOrReadOnly]
#
#     def get_queryset(self):
#         brand_id = self.kwargs.get('brand_id')
#         if brand_id:
#             return Cars.objects.filter(brand_id=brand_id)
#         return Cars.objects.all()
#
#
# class CarsDetailApiView(RetrieveUpdateDestroyAPIView):
#     queryset = Cars.objects.all()
#     serializer_class = CarsSerializers
#     permission_classes = [IsAdminOrReadOnly]
#
#
# class CarBrandDetailApiView(RetrieveUpdateDestroyAPIView):
#     queryset = CarBrand.objects.all()
#     serializer_class = CarBrandSerializers
#     permission_classes = [IsAdminOrReadOnly]
#
#
# class CommentApiView(ListCreateAPIView):
#     serializer_class = CommentSerializer
#     permission_classes = [IsAuthenticatedCreateOnly]
#
#     def get_queryset(self):
#         car_id = self.kwargs.get('car_id')
#         if car_id:
#             return Comment.objects.filter(car_id=car_id)
#         return Comment.objects.all()
#
#
# class CommentDetailApiView(RetrieveUpdateDestroyAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
#     permission_classes = [IsAdminOrReadOnly]