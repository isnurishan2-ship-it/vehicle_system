from rest_framework import serializers
from .models import Vehicle, Booking
from datetime import date


class VehicleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Vehicle
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):

    total_amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = Booking
        fields = '__all__'

    def validate(self, data):

        # Start date validation
        if data['start_date'] < date.today():
            raise serializers.ValidationError(
                "Start date cannot be in the past"
            )

        # End date validation
        if data['end_date'] <= data['start_date']:
            raise serializers.ValidationError(
                "End date must be after start date"
            )

        # Phone validation
        if len(data['customer_phone']) != 10:
            raise serializers.ValidationError(
                "Phone number must be 10 digits"
            )

        # Prevent double booking
        if Booking.objects.filter(
            vehicle=data['vehicle'],
            start_date__lte=data['end_date'],
            end_date__gte=data['start_date']
        ).exists():
            raise serializers.ValidationError(
                "Vehicle already booked"
            )

        # Calculate total amount
        days = (data['end_date'] - data['start_date']).days
        data['total_amount'] = days * data['vehicle'].price_per_day

        return data