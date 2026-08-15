from django.shortcuts import render

# Create your views here.
#Vistas basadas en clase
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response


import uuid

# Simulación de base de datos local en memoria
data_list = []

# Añadiendo algunos datos de ejemplo para probar el GET
data_list.append({'id': str(uuid.uuid4()), 'name': 'User01', 'email': 'user01@example.com', 'is_active': True})
data_list.append({'id': str(uuid.uuid4()), 'name': 'User02', 'email': 'user02@example.com', 'is_active': True})
data_list.append({'id': str(uuid.uuid4()), 'name': 'User03', 'email': 'user03@example.com', 'is_active': False}) # Ejemplo de item inactivo

class DemoRestApi(APIView):
    name = "Demo REST API"


    def get(self, request):
        active_items = [item for item in data_list if item.get('is_active',False)]
        return Response(active_items, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data

        if 'name' not in data or 'email' not in data:
            return Response({'error':'Faltan campos requeridos.'}, status=status.HTTP_400_BAD_REQUEST)

        data['id'] = str(uuid.uuid4())
        data['is_active'] = True
        data_list.append(data)

        return Response({'message':'Dato guardado correctamente','data':data}, status=status.HTTP_201_CREATED)

class DemoRestApiItem(APIView):
   name = "Demo REST API Item"

   def put(self, request, item_id):
      item = next((item for item in data_list if item['id'] == item_id), None)

      if not item:
         return Response({'error': 'Elemento no encontrado.'}, status = status.HTTP_404_NOT_FOUND)

      data = request.data
      if 'name' not in data or 'email' not in data: 
         return Response({'error': 'Faltan los campos requeridos para reemplazar (name, email).'}, status = status.HTTP_400_BAD_REQUEST)

      #Reemplamos los datos
      item['name'] = data['name']
      item['email'] = data['email']
      item['is_active'] = data.get('is_active', item.get('is_active', True))

      return Response({'mensaje': 'Elemento reemplazado por completo exitosamente', 'data': item}, status=status.HTTP_200_OK)

   def patch(self, request, item_id):
      item = next((item for item in data_list if item['id'] == item_id), None)

      if not item:
         return Response({'error': 'Elemento no encontrado.'}, status = status.HTTP_404_NOT_FOUND)
      data = request.data

      if 'name' in data:
         item['name'] = data['name']
      if 'email' in data:
         item['email'] = data['email']
      if 'is_active' in data:
         item['is_active'] = data['is_active']

      return Response({'mensaje': 'Elemento actualizado con éxito', 'data': item}, status=status.HTTP_200_OK)

   def delete(self, request, item_id):
      item = next((item for item in data_list if item['id'] == item_id), None)

      if not item:
         return Response({'error': 'Elemento no encontrado.'}, status = status.HTTP_404_NOT_FOUND)

      data = request.data
      item['is_active'] = False

      return Response({'mensaje': 'Elemento eliminado lógicamente con éxito'}, status=status.HTTP_200_OK) 