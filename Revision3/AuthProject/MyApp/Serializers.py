from MyApp.models import User
from rest_framework import serializers


class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'name',
            'email',
            'password'
        ]

        extra_kwargs = {                # providing key arguments for password wheither they can only type not read
            'password':{'write_only':True}
        }


    def create(self,validate_data):
        # Extracting password from validated data
        password = validate_data.pop('password',None)
        instance = self.Meta.model(**validate_data)
        if password is not None:
            instance.set_password(password)
        instance.save()
        return instance
