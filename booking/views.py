
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render, get_object_or_404
from .models import Villa, Booking, Feedback, ContactEnquiry
from datetime import date



def home(request):
    return render(request, 'booking/home.html')


def villa_list(request):
    search = request.GET.get('search')

    if search:
        villas = Villa.objects.filter(location__icontains=search)
    else:
        villas = Villa.objects.all()

    return render(request, 'booking/villa_list.html', {
        'villas': villas
    })


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'booking/register.html', {
                'error': 'Username already exists!'
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('user_login')

    return render(request, 'booking/register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        return render(request, 'booking/login.html', {
            'error': 'Invalid username or password!'
        })

    return render(request, 'booking/login.html')


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required(login_url='user_login')
def book_villa(request):
    villas = Villa.objects.all()
    success = False
    total_price = 0

    if request.method == 'POST':
        villa_id = request.POST.get('villa')
        check_in = request.POST.get('check_in')
        check_out = request.POST.get('check_out')
        guests = request.POST.get('guests')

        villa = Villa.objects.get(id=villa_id)

        start_date = date.fromisoformat(check_in)
        end_date = date.fromisoformat(check_out)

        if end_date <= start_date:
            return render(request, 'booking/booking.html', {
                'villas': villas,
                'error': 'Check-out date must be after check-in date.'
            })

        existing_booking = Booking.objects.filter(
            villa=villa,
            check_in__lt=end_date,
            check_out__gt=start_date
        ).exists()

        if existing_booking:
            return render(request, 'booking/booking.html', {
                'villas': villas,
                'error': 'Sorry! This Villa is already booked for these dates.'
            })

        days = (end_date - start_date).days
        total_price = days * villa.price_per_day

        Booking.objects.create(
            customer_name=request.POST.get('customer_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            villa=villa,
            check_in=start_date,
            check_out=end_date,
            guests=guests
        )

        success = True

    return render(request, 'booking/booking.html', {
        'villas': villas,
        'success': success,
        'total_price': total_price
    })


@login_required(login_url='user_login')
def my_bookings(request):
    bookings = Booking.objects.filter(
        email__iexact=request.user.email.strip()
    ).order_by('-booking_date')

    return render(request, 'booking/my_bookings.html', {
        'bookings': bookings
    })


@login_required(login_url='user_login')
def cancel_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        email__iexact=request.user.email
    )

    if request.method == 'POST':
        booking.delete()

    return redirect('my_bookings')

@login_required(login_url='user_login')
def feedback(request):

    villas = Villa.objects.all()

    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        email = request.POST.get('email')
        villa_id = request.POST.get('villa')
        rating = request.POST.get('rating')
        message = request.POST.get('message')

        villa = Villa.objects.get(id=villa_id) if villa_id else None

        Feedback.objects.create(
            customer_name=customer_name,
            email=email,
            villa=villa,
            rating=rating,
            message=message
        )

        return render(request, 'booking/feedback.html', {
            'villas': villas,
            'success': True
        })

    return render(request, 'booking/feedback.html', {
        'villas': villas
    })

def contact(request):

    if request.method == 'POST':
        ContactEnquiry.objects.create(
            customer_name=request.POST.get('customer_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message')
        )

        return render(request, 'booking/contact.html', {
            'success': True
        })

    return render(request, 'booking/contact.html')
