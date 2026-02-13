from rest_framework import viewsets, status, filters, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from django.db.models import Q, Count

from django_filters import rest_framework as rest_filters

from . import models
from . import serializers
from .permissions import IsSalerOrAdmin, DenyAll

class TableFilter(rest_filters.FilterSet):
    owner = rest_filters.CharFilter(lookup_expr='icontains')
    sold_by = rest_filters.CharFilter(field_name='sold_by__username', lookup_expr='icontains')

    class Meta:
        model = models.Table
        fields = ['number', 'owner', 'sold_by']

class TableViewSet(viewsets.ModelViewSet):
    queryset = models.Table.objects.all()
    serializer_class = serializers.TableSerializer
    filter_backends = [filters.SearchFilter, rest_filters.DjangoFilterBackend]
    search_fields = ['number', 'owner']
    filterset_class = TableFilter

    def perform_create(self, serializer):
        serializer.save(sold_by=self.request.user)

    def get_permissions(self):
        if self.action == 'create':
            user = self.request.user
            is_vendedor = user.groups.filter(name='Vendedores').exists()

            if is_vendedor or user.is_staff:
                return [permissions.IsAuthenticated()]
            
            return [DenyAll()]

        if self.action in ['destroy', 'update', 'partial_update']:
            return [IsSalerOrAdmin()]
        return [permissions.IsAuthenticated()]

class TicketFilter(rest_filters.FilterSet):
    owner = rest_filters.CharFilter(lookup_expr='icontains')
    sold_by = rest_filters.CharFilter(field_name='sold_by__username', lookup_expr='icontains')
    table_owner = rest_filters.CharFilter(field_name='table__owner', lookup_expr='icontains')

    class Meta:
        model = models.Ticket
        fields = ['owner', 'table__number', 'table_owner', 'sold_by']

class TicketViewSet(viewsets.ModelViewSet):
    queryset = models.Ticket.objects.all()
    serializer_class = serializers.TicketSerializer
    filter_backends = [filters.SearchFilter, rest_filters.DjangoFilterBackend]
    search_fields = ['owner', 'table__number']
    filterset_class = TicketFilter

    def perform_create(self, serializer):
        serializer.save(sold_by=self.request.user)

    def get_permissions(self):
        if self.action == 'create':
            user = self.request.user
            is_vendedor = user.groups.filter(name='Vendedores').exists()

            if is_vendedor or user.is_staff:
                return [permissions.IsAuthenticated()]
            
            return [DenyAll()]
        
        if self.action in ['destroy', 'update', 'partial_update']:
            return [IsSalerOrAdmin()]
        return [permissions.IsAuthenticated()]

class CheckInFilter(rest_filters.FilterSet):
    validated_by = rest_filters.CharFilter(field_name='validated_by__username', lookup_expr='icontains')
    owner = rest_filters.CharFilter(field_name='ticket__owner', lookup_expr='icontains')
    table_number = rest_filters.CharFilter(field_name='ticket__table__number', lookup_expr='icontains')
    table_owner = rest_filters.CharFilter(field_name='ticket__table__owner', lookup_expr='icontains')
    sold_by = rest_filters.CharFilter(field_name='ticket__sold_by__username', lookup_expr='icontains')

    class Meta:
        model = models.CheckIn
        fields = ['validated_by', 'owner', 'table_number', 'table_owner', 'sold_by']

class CheckInViewSet(viewsets.ModelViewSet):
    queryset = models.CheckIn.objects.all()
    serializer_class = serializers.CheckInSerializer
    filter_backends = [rest_filters.DjangoFilterBackend]
    filterset_class = CheckInFilter

    def perform_create(self, serializer):
        serializer.save(validated_by=self.request.user)

    def get_permissions(self):
        if self.action == 'create':
            user = self.request.user
            is_security = user.groups.filter(name='Seguranças').exists()

            if is_security or user.is_staff:
                return [permissions.IsAuthenticated()]
            
            return [DenyAll()]
        if self.action in ['destroy', 'update', 'partial_update']:
            return [permissions.IsAdminUser()]
        return [permissions.IsAuthenticated()]

class DashboardView(APIView):
    ''' View for dashboard '''
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, format=None):
        total_tables = models.Table.objects.count()
        paid_tables = models.Table.objects.filter(isPaid=True).count()

        total_tickets = models.Ticket.objects.count()
        detached_tickets = models.Ticket.objects.filter(table__isnull=True).count()
        total_checkins = models.CheckIn.objects.count()
        detached_tickets_checkins = models.CheckIn.objects.filter(ticket__table__isnull=True).count()

        data = {
            "dashboard": {
                "total_tables": total_tables,
                "paid_tables": paid_tables,
                "total_tickets": total_tickets,
                "detached_tickets": detached_tickets,
                "total_checkins": total_checkins,
                "detached_tickets_checkins": detached_tickets_checkins
            }
        }

        return Response(data)