from django.core.management.base import BaseCommand
from faker import Faker
from random import randint
from aprel23.models import Cateogry, Mashina

fake_data = Faker("uz_Uz")

class Command(BaseCommand):

    def handle(self, *args, **options):
        print("Mashinalar yaratilmoqda...")
        for _ in range(100):
            Mashina.objects.create(
                name=fake_data.word(),
                brend = fake_data.word(),
                price = randint(10000, 99999)
            )
        self.stdout.write(self.style.SUCCESS("100 ta mashina yaratildi."))