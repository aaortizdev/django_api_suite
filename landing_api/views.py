from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from firebase_admin import db
from datetime import datetime

class LandingAPI(APIView):
    name = 'Landing API'
    collection_name = 'landing'

    def get(self, request):
        #referencia a la colección
        ref = db.reference(f'{self.collection_name}')
        data = ref.get() #get obtiene todos los elementos de la colección
        #Devuelve un arreglo JSON
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        data=request.data
        ref = db.reference(f'{self.collection_name}')
        current_time = datetime.now()
        current_format= current_time.strftime("%d/%m/%Y, %I:%M:%S %p").lower().replace('am', 'a. m.').replace('pm', 'p. m.')
        data.update({'timestamp':current_format})
        #push
        new_resource = ref.push(data)
        return Response({"id":new_resource.key}, status=status.HTTP_201_CREATED)


    

    




    

