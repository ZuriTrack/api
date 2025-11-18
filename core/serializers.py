from rest_framework import serializers
from .models import Ticket

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model=Ticket
        fields=["task","completed","timestamp","updated","user"]

