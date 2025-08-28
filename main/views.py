from rest_framework.generics import get_object_or_404, ListCreateAPIView, ListAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from django_filters.rest_framework import DjangoFilterBackend
from drf_yasg import openapi
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Q
from .serializers import *
from .models import *

# class WaterListAPIView(APIView):
#     def get(self, request):
#         waters = Water.objects.all()
#         serializer = WaterSerializer(waters, many=True)
#         return Response(serializer.data)

class WaterListAPIView(APIView):
    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                name='search',
                description='Search by name or phone_number',
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
            ),
            # openapi.Parameter(
            #     name='published',
            #     description='Filter by published status',
            #     in_=openapi.IN_QUERY,
            #     type=openapi.TYPE_BOOLEAN,
            # ),
            openapi.Parameter(
                name='ordering',
                description='Ordering by created_at(asc, desc)',
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                enum=['created_at','-created_at'],
            )
        ]
    )
    def get(self, request):
        clients = Client.objects.all()



        search = request.GET.get('search')
        if search:
            clients = clients.filter(Q(name__icontains=search) | Q(phone_number__icontains=search))

            ordering = request.GET.get('ordering')
            if ordering:
                try:
                    clients = clients.order_by(ordering)
                except Exception as e:
                    return Response(
                        {
                            'succes':False,
                            'error':'Ordering only by title, created_at, views with (asc, desc)'
                        },
                        status=status.HTTP_400_BAD_REQUEST)

        serializer = ClientSerializer(clients, many=True)
        return Response(serializer.data)



class WaterPostAPIView(APIView):

    @swagger_auto_schema(
        request_body=WaterSerializer
    )
    def post(self, request):
        serializer = WaterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WaterRetrieveUpdateDestroyAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Water, pk=pk)

    def get(self, request, pk):
        water = self.get_object(pk)
        serializer = WaterSerializer(water)
        return Response(serializer.data)

    def put(self, request, pk):
        water = get_object_or_404(Water, pk=pk)
        serializer = WaterSerializer(water, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        water = get_object_or_404(Water, pk=pk)
        water.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class ClientListAPIView(APIView):
    def get(self, request):
        clients = Client.objects.all()
        serializer = ClientSerializer(clients, many=True)
        return Response(serializer.data)

class ClientPostSerializer(APIView):
    @swagger_auto_schema(
        request_body=ClientSerializer
    )
    def post(self, request):
        serializer = ClientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ClientRetrieveUpdateDeleteAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Client, pk=pk)

    def get(self, request, pk):
        client = self.get_object(pk)
        serializer = ClientSerializer(client)
        return Response(serializer.data)

    def put(self, request, pk):
        client = get_object_or_404(Water, pk=pk)
        serializer = ClientSerializer(client, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        client = get_object_or_404(Water, pk=pk)
        client.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class OrderListCreateView(ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['water', 'client']
    ordering_fields = ['created_at']


class DriverListAPIView(ListAPIView):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer
    permission_classes = [IsAuthenticated]


class DriverRetrieveAPIView(RetrieveAPIView):
    serializer_class = DriverSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Driver.objects.filter(user=self.request.user)




