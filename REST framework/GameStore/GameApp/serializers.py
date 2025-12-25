from rest_framework import serializers
from GameApp.models import GameStore_Db


class GameStoreSerializers(serializers.ModelSerializer):
    class Meta:
        model = GameStore_Db
        fields = (
            'Game_Id',
            'Game_Name',
            'Genre',
            'Price',
            'Release_Date'
        )
