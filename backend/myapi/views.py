from rest_framework.views import APIView
from rest_framework.response import Response
import re

# Create your views here.

class HelloView(APIView):
    def get(self,request):
        return Response({"message":"hello welcome !"})
    
class LoginView(APIView):
    def post(self,request):
        email = str(request.data.get("email","")).strip().lower()
        username = str(request.data.get("username","")).strip()
        password = str(request.data.get("password","")).strip()

        if not email:
            return Response({"error": "Email is required"}, status=400)
        
        if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email):
            return Response({"error": "Invalid email format"}, status=400)

        if not username:
            return Response({"error": "Username is required"}, status=400)
        
        if not re.match(r"^[A-Za-z0-9_]+$", username):
            return Response({"error": "Invalid username"}, status=400)

        if len(password) < 8:
            return Response({"error": "Password must be at least 8 characters"}, status=400)
        
        return Response({"message": f"Login successful for {username} ({email})"})
    
    