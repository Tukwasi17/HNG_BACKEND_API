from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import requests
from datetime import datetime


class ClassifyNameView(APIView):
    def get(self, request):
        name = request.query_params.get('name', '').strip()
        if not name:
            return Response({"status": "error", "message": "Missing or empty name parameter"}, status=status.HTTP_400_BAD_REQUEST)
        if not isinstance(name, str):
            return Response({"status": "error", "message": "name is not a string"}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)
        
        # Call Genderize API
        try:
            response = requests.get(f'https://api.genderize.io/?name={name}', timeout=5)
            response.raise_for_status()
            data = response.json()
        except requests.RequestException:
            return Response({"status": "error", "message": "Upstream or server failure"}, status=status.HTTP_502_BAD_GATEWAY)
        
        gender = data.get('gender')
        probability = data.get('probability')
        count = data.get('count')
        
        if gender is None or count == 0:
            return Response({"status": "error", "message": "No prediction available for the provided name"})
        
        sample_size = count
        is_confident = probability >= 0.7 and sample_size >= 100
        processed_at = datetime.utcnow().isoformat() + 'Z'
        
        return Response({
            "status": "success",
            "data": {
                "name": name,
                "gender": gender,
                "probability": probability,
                "sample_size": sample_size,
                "is_confident": is_confident,
                "processed_at": processed_at
            }
        })
