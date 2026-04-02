from django.db import models

# Модель для блюд
class MenuItem(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.FloatField()
    photo = models.ImageField(upload_to='menuimages/', blank=True)
    categories = models.ManyToManyField('Category', related_name='menu_items')
    chefs = models.ManyToManyField('ChefPerson', related_name='menu_items', blank=True)

    def __str__(self):
        return self.name

# Модель для категорий
class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

# Модель для шеф-повара
class ChefPerson(models.Model):
    name = models.CharField(max_length=255)
    bio = models.TextField()
    experience = models.FloatField()
    specialization = models.CharField(max_length=255)

    def __str__(self):
        return self.name

# Модель для столов
class Table(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('canceled', 'Canceled'),
    ]
    table_number = models.IntegerField()
    capacity = models.IntegerField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='available')

    def __str__(self):
        return f"Table {self.table_number} - {self.status}"



# Модель для бронирования
class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('canceled', 'Canceled'),
    ]
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE, related_name="bookings")
    booking_date = models.DateField()
    time = models.TimeField()
    numberofguests = models.IntegerField(default='1')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    tables = models.ManyToManyField(Table, related_name='booking_tables')  # changed related_name to 'booking_tables'

    def __str__(self):
        return f"Booking {self.id}"

class Review(models.Model):
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE, related_name="reviews")
    review_text = models.TextField()
    comfort_rating = models.FloatField(default=0)  # Значение по умолчанию
    kitchen_rating = models.FloatField(default=0)  # Значение по умолчанию
    service_rating = models.FloatField(default=0)  # Значение по умолчанию
    review_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review {self.id} - {self.customer.name}"


# Модель для клиента
class Customer(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    def __str__(self):
        return self.name
