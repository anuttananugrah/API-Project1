from rest_framework import serializers
from api.models import *

class AssignmentSerializer(serializers.Serializer):
    title=serializers.CharField()
    description=serializers.CharField()
    last_date=serializers.DateField()

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model=Teacher
        fields="__all__"

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model=Todo
        fields="__all__"
        read_only=['created_at','status']
    def validate(self, attrs):
        titile_value=attrs.get('title')
        if len(titile_value)<5:
            raise serializers.ValidationError("title shoud be atleast 5 charactor")
        return super().validate(attrs)