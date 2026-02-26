from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import DynamicForm
from .serializers import DynamicFormSerializer
from django.shortcuts import get_object_or_404


class FormListCreateView(APIView):

    def get(self, request):
        forms = DynamicForm.objects.all()
        serializer = DynamicFormSerializer(forms, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DynamicFormSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FormDetailView(APIView):

    def get(self, request, pk):
        form = get_object_or_404(DynamicForm, pk=pk)
        serializer = DynamicFormSerializer(form)
        return Response(serializer.data)

    def put(self, request, pk):
        form = get_object_or_404(DynamicForm, pk=pk)
        serializer = DynamicFormSerializer(form, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        form = get_object_or_404(DynamicForm, pk=pk)
        form.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)