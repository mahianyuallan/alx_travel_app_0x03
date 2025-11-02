from .tasks import send_booking_confirmation_email

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def perform_create(self, serializer):
        booking = serializer.save()
        # Trigger Celery task
        user_email = booking.user.email
        booking_info = f"Booking ID: {booking.id}, Destination: {booking.destination}, Date: {booking.date}"
        send_booking_confirmation_email.delay(user_email, booking_info)
