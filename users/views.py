from argparse import Action
from django.shortcuts import render
from rest_framework import viewsets, status
from .models import User
from .serializers import UserSerializer
from rest_framework.response import Response
from rest_framework.decorators import action



class UserViewSet(viewsets.ModelViewSet):
  queryset = User.all_objects.all()
  serializer_class = UserSerializer
  
  @action(detail=True, methods=['post'])
  def toggle_status(self, request, pk=None):
    user = self.get_object()
    user.is_active = 0 if user.is_active == 1 else 1
    user.save()
    return Response({'status': 'user status'})
  
  def update(self, request, *args, **kwargs):
    instance = self.get_object()
    serializer = self.get_serializer(instance, data=request.data, partial=kwargs.pop('partial', False))
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)

  def partial_update(self, request, *args, **kwargs):
    instance = self.get_object()
    serializer = self.get_serializer(instance, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)
  
  def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = 0
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)