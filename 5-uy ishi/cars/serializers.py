from rest_framework import serializers

from .models import Cars, CarBrand, Comment


class CarBrandSerializers(serializers.ModelSerializer):
    class Meta:
        model = CarBrand
        fields = '__all__'


class CarsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cars
        fields = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
