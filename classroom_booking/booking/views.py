from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Room, Booking
from datetime import date
from .forms import SignUpForm
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404

@login_required
def edit_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)

    if request.method == 'POST':
        room_id = request.POST['room']
        date_ = request.POST['date']
        start = request.POST['start_time']
        end = request.POST['end_time']
        purpose = request.POST['purpose']

        booking.room_id = room_id
        booking.date = date_
        booking.start_time = start
        booking.end_time = end
        booking.purpose = purpose
        booking.save()
        return redirect('dashboard')

    rooms = Room.objects.all()
    return render(request, 'booking/edit_booking.html', {
        'booking': booking,
        'rooms': rooms
    })

@login_required
def delete_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)

    if request.method == 'POST':
        booking.delete()
        return redirect('dashboard')

    return render(request, 'booking/delete_booking.html', {'booking': booking})



def custom_logout(request):
    logout(request)
    return redirect('home')


class BookingLoginView(LoginView):
    template_name = 'booking/login.html'

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto-login after signup
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'booking/signup.html', {'form': form})

# Homepage view
def home(request):
    rooms = Room.objects.all().order_by('name')
    selected_date = request.GET.get('date') or date.today().isoformat()
    booked_rooms = Booking.objects.filter(date=selected_date).values_list('room_id', flat=True)

    return render(request, 'booking/home.html', {
        'rooms': rooms,
        'booked_rooms': set(booked_rooms),
        'selected_date': selected_date,
    })

# Dashboard after login (show user's bookings)
@login_required
def dashboard(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-date')
    return render(request, 'booking/dashboard.html', {'bookings': bookings})

# View available rooms by date
@login_required
def check_availability(request):
    available_rooms = []
    selected_date = request.GET.get('date')
    
    if selected_date:
        booked_rooms = Booking.objects.filter(date=selected_date).values_list('room', flat=True)
        available_rooms = Room.objects.exclude(id__in=booked_rooms)

    return render(request, 'booking/check_availability.html', {
        'available_rooms': available_rooms,
        'selected_date': selected_date
    })

# Book a room
@login_required
def book_room(request, room_id=None):
    if request.method == 'POST':
        room_id = request.POST['room']
        date_ = request.POST['date']
        start = request.POST['start_time']
        end = request.POST['end_time']
        purpose = request.POST['purpose']

        Booking.objects.create(
            user=request.user,
            room_id=room_id,
            date=date_,
            start_time=start,
            end_time=end,
            purpose=purpose
        )
        return redirect('dashboard')
    
    rooms = Room.objects.all()
    return render(request, 'booking/book_room.html', {
        'rooms': rooms,
        'selected_room_id': room_id
    })

# Check out from a booking
@login_required
def checkout(request, booking_id):
    booking = Booking.objects.get(id=booking_id, user=request.user)
    booking.is_checked_out = True
    booking.save()
    return redirect('dashboard')
