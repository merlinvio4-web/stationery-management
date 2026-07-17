from bson import ObjectId
from django.db import models
from django.urls import reverse


def generate_object_id():
    return str(ObjectId())


class Category(models.Model):
    id = models.CharField(
        primary_key=True,
        max_length=24,
        editable=False,
        db_column='_id',
        default=generate_object_id,
    )
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

    @property
    def item_count(self):
        return self.items.count()


class Item(models.Model):
    UNIT_CHOICES = [
    
        ('Box', 'Box'),
        ('Pack', 'Pack'),
        ('Set', 'Set'),
    ]

    name = models.CharField(max_length=150)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='items'
    )
    quantity = models.PositiveIntegerField(default=0)
    unit = models.CharField(max_length=20, choices=UNIT_CHOICES, default='Pcs')
    low_stock_threshold = models.PositiveIntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    @property
    def status(self):
        if self.quantity == 0:
            return 'Out of Stock'
        elif self.quantity <= self.low_stock_threshold:
            return 'Low Stock'
        return 'In Stock'

    @property
    def status_class(self):
        return {
            'In Stock': 'badge-green',
            'Low Stock': 'badge-yellow',
            'Out of Stock': 'badge-red',
        }[self.status]

    def get_absolute_url(self):
        return reverse('item_list')
# Create your models here.
