from rest_framework import serializers

from .models import Table, Ticket, CheckIn

class TableSerializer(serializers.HyperlinkedModelSerializer):
    ''' Serializer for Table model '''
    sold_by = serializers.ReadOnlyField(source='sold_by.username')
    class Meta:
        model = Table
        fields = '__all__'

class SimpleTableSerializer(serializers.Serializer):
    ''' Serializer simplified for Table model '''
    url = serializers.HyperlinkedIdentityField(view_name='table-detail')
    number = serializers.ReadOnlyField()
    owner = serializers.ReadOnlyField()

class TicketSerializer(serializers.HyperlinkedModelSerializer):
    ''' Serializer for Ticket model '''
    is_validated = serializers.SerializerMethodField()
    sold_by = serializers.ReadOnlyField(source='sold_by.username')
    table = SimpleTableSerializer(read_only=True)

    class Meta:
        model = Ticket
        fields = '__all__'

    def get_is_validated(self, obj):
        return hasattr(obj, 'checkin')

class CheckInSerializer(serializers.HyperlinkedModelSerializer):
    ''' Serializer for CheckIn model '''
    validated_by = serializers.ReadOnlyField(source='validated_by.username')
    class Meta:
        model = CheckIn
        fields = '__all__'
        read_only_fields = ['checkin_time']
    
    def validate_ticket(self, value):
        if CheckIn.objects.filter(ticket=value).exists():
            raise serializers.ValidationError("Esse ingresso já foi validado")
        return value