from django.core.management.base import BaseCommand
from faker import Faker
from random import randint
from aprel23.models import Phone

fake_data = Faker("uz_Uz")

class Command(BaseCommand):

    def handle(self, *args, **options):
        print("phonelar yaratilmoqda...")
        for _ in range(100):
            Phone.objects.create(
                name=fake_data.word(),
                brend = fake_data.word(),
                price=randint(10000, 99999),
                is_active=True if randint(0,1) else False
            )
        self.stdout.write(self.style.SUCCESS("100 ta phone yaratildi."))