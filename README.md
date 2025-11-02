# alx_travel_app_0x03

## Background Task Management with Celery and Email Notifications

### Features
- Integrated Celery with RabbitMQ as the broker.
- Configured email backend for booking confirmations.
- Booking creation triggers an asynchronous email notification.

### Setup
1. Start RabbitMQ: `docker run -d --name rabbitmq -p 5672:5672 rabbitmq`
2. Run Celery: `celery -A alx_travel_app worker --loglevel=info`
3. Run Django: `python manage.py runserver`
4. Create a booking to test email delivery.
