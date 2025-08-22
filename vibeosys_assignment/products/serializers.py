from rest_framework import serializers
from .models import Product, CategoryChoices, UnitChoices


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.ChoiceField(choices=[c.value for c in CategoryChoices])
    unit_of_measure = serializers.ChoiceField(choices=[u.value for u in UnitChoices])

    class Meta:
        model = Product
        fields = [
            "product_id",
            "name",
            "category",
            "description",
            "product_image",
            "sku",
            "unit_of_measure",
            "lead_time",
            "created_date",
            "updated_date",
        ]
        read_only_fields = ["product_id", "created_date", "updated_date"]
