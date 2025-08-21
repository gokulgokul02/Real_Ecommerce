from django.contrib import admin
from app.models import Products,Orders,Payment

# Register your models here.
admin.site.register(Products)
admin.site.register(Orders)
admin.site.register(Payment)