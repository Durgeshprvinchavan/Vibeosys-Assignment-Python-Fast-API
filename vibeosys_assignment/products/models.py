from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class CategoryChoices(models.TextChoices):
    FINISHED = "finished", "finished"
    SEMI_FINISHED = "semi-finished", "semi-finished"
    RAW = "raw", "raw"


class UnitChoices(models.TextChoices):
    MTR = "mtr", "mtr"
    MM = "mm", "mm"
    LTR = "ltr", "ltr"
    ML = "ml", "ml"
    CM = "cm", "cm"
    MG = "mg", "mg"
    GM = "gm", "gm"
    UNIT = "unit", "unit"
    PACK = "pack", "pack"


class Product(models.Model):
    product_id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=15, choices=CategoryChoices.choices)
    description = models.CharField(max_length=250, blank=True, null=True)
    product_image = models.URLField(max_length=2000, blank=True, null=True)
    sku = models.CharField(max_length=100, unique=True)
    unit_of_measure = models.CharField(max_length=5, choices=UnitChoices.choices)
    lead_time = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(999)]
    )
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "products"

    def __str__(self):
        return f"{self.product_id} - {self.name}"
