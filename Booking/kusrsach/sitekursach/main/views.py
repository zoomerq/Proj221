from django.shortcuts import render, redirect
from .models import MenuItem, Category, Booking, Customer, Table, Review
from .forms import BookingForm
from django.db.models import Q




def thank_you(request):
    return render(request, 'main/thank_you.html')


def allmenu(request):
    all_menu = MenuItem.objects.all()


def index(request):
    if request.method == 'POST':
        # Получаем данные из формы
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        review_text = request.POST.get('review_text', '').strip()
        kitchen_rating = int(request.POST.get('kitchen_rating', 0))
        comfort_rating = int(request.POST.get('comfort_rating', 0))
        service_rating = int(request.POST.get('service_rating', 0))

        # Проверяем, что обязательные данные присутствуют
        if not name or not phone or not email:
            return render(request, 'main/index.html', {
                'error': 'Пожалуйста, заполните все поля корректно.'
            })

        # Создаем или находим клиента
        customer, created = Customer.objects.get_or_create(email=email)

        if not created:
            if customer.name != name or customer.phone != phone:
                customer.name = name
                customer.phone = phone
                customer.save()
        else:
            customer.name = name
            customer.phone = phone
            customer.save()

        # Создаем новый отзыв
        Review.objects.create(
            customer=customer,
            review_text=review_text,
            kitchen_rating=kitchen_rating,
            comfort_rating=comfort_rating,
            service_rating=service_rating,
        )

        # Перенаправляем пользователя на страницу с подтверждением
        return redirect('thank_you')

    return render(request, 'main/index.html')



def about(request):
    return render(request, 'main/about.html')

def gallery(request):
    return render(request, 'main/gallery.html')


def menu(request):
    # Получить выбранную категорию из GET-запроса или использовать "Закуски" по умолчанию
    selected_category = request.GET.get('category', 'Закуски')

    # Получить список всех категорий для отображения в меню
    categories = Category.objects.all()

    # Фильтровать блюда по выбранной категории
    menu_items = MenuItem.objects.filter(categories__name=selected_category)

    return render(request, 'main/menu.html', {
        'menu_items': menu_items,
        'categories': categories,
        'selected_category': selected_category,
    })


def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            # Создаём или ищем клиента
            customer, created = Customer.objects.get_or_create(
                email=form.cleaned_data['email'],
                defaults={
                    'name': form.cleaned_data['name'],
                    'phone': form.cleaned_data['phone'],
                }
            )

            # Проверяем доступные столы
            guests = form.cleaned_data['guests']
            date = form.cleaned_data['date']
            time = form.cleaned_data['time']

            # Получаем список подходящих столов
            available_tables = Table.objects.filter(
                capacity__gte=1,  # Столы должны иметь хотя бы 1 место
                status='available'
            ).order_by('capacity')

            selected_tables = []
            total_capacity = 0

            for table in available_tables:
                selected_tables.append(table)
                total_capacity += table.capacity
                if total_capacity >= guests:
                    break

            if total_capacity < guests:
                return render(request, 'main/booking.html', {
                    'form': form,
                    'error': 'Недостаточно столов для размещения указанного количества гостей.',
                })

            # Создаём бронирование
            booking = Booking.objects.create(
                customer=customer,
                booking_date=date,
                time=time,
                numberofguests=guests,
                status='pending',
            )

            # Привязываем столы к бронированию
            for table in selected_tables:
                table.status = 'pending'
                table.save()
                booking.tables.add(table)

            # Сохраняем бронирование
            booking.save()

            return render(request, 'main/booking_confirmation.html', {'form': form})
    else:
        form = BookingForm()

    return render(request, 'main/booking.html', {'form': form})


    return render(request, 'main/booking.html', {'form': form})