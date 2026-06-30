from django.db import models


class Provider(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Rate(models.Model):
    provider = models.ForeignKey(
        Provider,
        on_delete=models.CASCADE,
        related_name="rates"
    )

    rate_type = models.CharField(max_length=100)
    rate_value = models.DecimalField(max_digits=8, decimal_places=4)

    effective_date = models.DateField()

    ingestion_ts = models.DateTimeField()

    source_url = models.URLField()

    raw_response_id = models.CharField(max_length=100, unique=True)

    currency = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["provider"]),
            models.Index(fields=["effective_date"]),
            models.Index(fields=["rate_type"]),
        ]

    def __str__(self):
        return f"{self.provider.name} - {self.rate_type}"


class RawIngestion(models.Model):
    payload = models.JSONField()

    status = models.CharField(
        max_length=20,
        default="SUCCESS"
    )

    error_message = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)