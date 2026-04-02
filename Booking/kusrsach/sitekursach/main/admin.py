from django.contrib import admin


from .models import MenuItem
from .models import Category
from .models import ChefPerson
from .models import Table
from .models import Booking
from .models import Review
from .models import Customer


# Register your models here.
admin.site.register(MenuItem)
admin.site.register(Category)
admin.site.register(ChefPerson)
admin.site.register(Table)
admin.site.register(Booking)
admin.site.register(Review)
admin.site.register(Customer)