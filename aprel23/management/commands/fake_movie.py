
from django.core.management.base import BaseCommand
from faker import Faker
from random import randint
from aprel23.models import Movie

fake_data = Faker("uz_Uz")

class Command(BaseCommand):

    def handle(self, *args, **options):
        print("Lcenterlar yaratilmoqda...")
        for _ in range(100):
            Movie.objects.create(
                name=fake_data.word(),
                company = fake_data.word(),
                views_count=randint(10000, 99999),
                
            )
        self.stdout.write(self.style.SUCCESS("100 ta Movielar yaratildi."))