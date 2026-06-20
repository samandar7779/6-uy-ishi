from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView,ListCreateAPIView
from .models import Cars, CarBrand,Comment
from .serializers import CarsSerializers, CarBrandSerializers,CommentSerializer
from .permissions import IsAdminOrReadOnly, IsAuthenticatedCreateOnly


class CarBrandApiView(ListAPIView):
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializers
    permission_classes = [IsAdminOrReadOnly]


class CarsApiView(ListAPIView):
    serializer_class = CarsSerializers
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        brand_id = self.kwargs.get('brand_id')
        if brand_id:
            return Cars.objects.filter(brand_id=brand_id)
        return Cars.objects.all()


class CarsDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Cars.objects.all()
    serializer_class = CarsSerializers
    permission_classes = [IsAdminOrReadOnly]


class CarBrandDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializers
    permission_classes = [IsAdminOrReadOnly]


class CommentApiView(ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedCreateOnly]

    def get_queryset(self):
        car_id = self.kwargs.get('car_id')
        if car_id:
            return Comment.objects.filter(car_id=car_id)
        return Comment.objects.all()


class CommentDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAdminOrReadOnly]