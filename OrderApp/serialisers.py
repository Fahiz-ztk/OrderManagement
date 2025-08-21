from rest_framework import serializers
from .models import *


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "role", "password"]
        extra_kwargs = {"password": {"write_only": True}, "role": {"read_only": True}}

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"],
            role="CUSTOMER",
        )
        return user

class AdminUserSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required=False)
    class Meta:
        model = User
        fields = ["id", "username", "email", "role"]  

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id','product', 'quantity', 'price']
        read_only_fields = ['price', 'order']


class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemSerializer(many=True,required=False)
    customer = serializers.SlugRelatedField(
        read_only=True,
        slug_field='username'
    )
    total_amount = serializers.SerializerMethodField()

    
    def get_total_amount(self, obj):
        return sum(item.price * item.quantity for item in obj.order_items.all())

    class Meta:
        model = Order
        fields = ["customer","order_date","status","order_items","total_amount"]
        read_only_fields = ['customer', 'order_date']

    def create(self, validated_data):
        items_data = validated_data.pop('order_items')
        order = Order.objects.create(customer=self.context['request'].user, **validated_data)
        for item_data in items_data:
            OrderItem.objects.create(
                order=order,
                product=item_data['product'],
                quantity=item_data['quantity'],
                price=item_data['product'].price
            )
        return order