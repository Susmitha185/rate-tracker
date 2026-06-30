from pathlib import Path

import pandas as pd
from django.core.management.base import BaseCommand
from django.db import transaction

from rates.models import Provider, Rate


class Command(BaseCommand):
    help = "Import providers and rates from rates_seed.parquet"

    def handle(self, *args, **options):

        file_path = Path("rates_seed.parquet")

        if not file_path.exists():
            self.stdout.write(
                self.style.ERROR("Parquet file not found.")
            )
            return

        self.stdout.write("Reading parquet file...")

        df = pd.read_parquet(file_path)

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully loaded {len(df)} records."
            )
        )

        # -----------------------------
        # Create Providers
        # -----------------------------
        providers = (
            df["provider"]
            .dropna()
            .astype(str)
            .str.strip()
            .str.title()
            .unique()
        )

        Provider.objects.bulk_create(
            [
                Provider(name=name)
                for name in providers
            ],
            ignore_conflicts=True,
        )

        provider_map = {
            provider.name: provider
            for provider in Provider.objects.all()
        }

        self.stdout.write(
            self.style.SUCCESS(
                f"Providers available: {len(provider_map)}"
            )
        )

        # -----------------------------
        # Create Rates
        # -----------------------------
        batch = []
        batch_size = 5000
        inserted = 0

        for _, row in df.iterrows():

            provider_name = (
                str(row["provider"])
                .strip()
                .title()
            )

            provider = provider_map.get(provider_name)

            if provider is None:
                continue

            batch.append(
                Rate(
                    provider=provider,
                    rate_type=str(row["rate_type"]),
                    rate_value=row["rate_value"],
                    effective_date=pd.to_datetime(
                        row["effective_date"]
                    ).date(),
                    ingestion_ts=pd.to_datetime(
                        row["ingestion_ts"]
                    ),
                    source_url=str(row["source_url"]),
                    raw_response_id=str(row["raw_response_id"]),
                    currency=str(row["currency"]),
                )
            )

            if len(batch) >= batch_size:
                try:
                    with transaction.atomic():
                        Rate.objects.bulk_create(
                            batch,
                            ignore_conflicts=True,
                            batch_size=batch_size,
                        )
                    inserted += len(batch)
                    self.stdout.write(
                        f"Inserted {inserted} rates..."
                    )
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(str(e))
                    )

                batch = []

        if batch:
            try:
                with transaction.atomic():
                    Rate.objects.bulk_create(
                        batch,
                        ignore_conflicts=True,
                        batch_size=batch_size,
                    )
                inserted += len(batch)
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(str(e))
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Finished importing approximately {inserted} rate records."
            )
        )

        self.stdout.write(
            self.style.SUCCESS("Import completed successfully.")
        )