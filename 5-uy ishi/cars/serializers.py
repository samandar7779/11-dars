from rest_framework import serializers

from .models import Cars, CarBrand, Comment

class CarsSerializerForCarBrand(serializers.ModelSerializer):
    class Meta:
        model = Cars
        # fields = '__all__'
        exclude=['model_name']


class CarsSerializerForDetail(serializers.ModelSerializer):
    cars=CarsSerializerForCarBrand(many=True, read_only=True, source='car_set')
    class Meta:
        model = Cars
        fields = '__all__'

class CarBrandSerializers(serializers.ModelSerializer):
    class CarBrandSerializers(serializers.ModelSerializer):
        car = serializers.StringRelatedField(many=True)
        # car=serializers.PrimaryKeyRelatedField(many=True, read_only=True)
        # car=serializers.HyperlinkedModelSerializer(many=True, read_only=True, view_name='cars-detail')
        # car=serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')

        url = serializers.HyperlinkedIdentityField(view_name='carbrand-detail')

        class Meta:
            model=CarBrand
            fields = ['id', 'name', 'country']



class CarsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cars
        fields = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
