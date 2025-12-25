from django.shortcuts import render
from rest_framework.views import APIView
from MyApp.models import User
from MyApp.Serializers import UserSerializers
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed
import datetime,jwt
from jwt import ExpiredSignatureError



class Registration(APIView):
    def post(self,request):
        obj = UserSerializers(data = request.data)
        obj.is_valid(raise_exception=True)
        obj.save()
        return Response(obj.data)

class LoginView(APIView):
    def post(self,request):
        email = request.data.get('email')
        password = request.data.get('password')

        user = User.objects.filter(email = email).first()

        if user is None:
            raise AuthenticationFailed("Invalid User...!")
        if not user.check_password(password):
            raise AuthenticationFailed("Incorrect Password..!")

        payload = {
            'id':user.id,
            'exp':datetime.datetime.utcnow()+datetime.timedelta(minutes= 60), # expires the token after 60 minutes
            'iat':datetime.datetime.utcnow()
        }
        token = jwt.encode(payload,'secret',algorithm='HS256')
        response = Response()
        response.set_cookie(key = 'jwt',value = token,httponly= True)
        response.data = {
            'jwt':token
        }
        return response

class UserView(APIView):
    def get(self,request):
        token = request.COOKIES.get('jwt')

        if not token:
            raise AuthenticationFailed("Unauthenticated....!")

        try:
            payload = jwt.decode(token,'secret',algorithms=['HS256'])
        except ExpiredSignatureError:
            raise AuthenticationFailed("Unauthenticated.....!")

        user = User.objects.filter(id = payload['id']).first()
        x = UserSerializers(user)
        return Response(x.data)


class LogoutView(APIView):
    def post(self,request):
        x = Response()
        x.delete_cookie('jwt')
        x.data = {
            'Message':'Logout Successfully...!'
        }
        return x




# Create your views here.
