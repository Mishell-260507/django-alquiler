import json
import random
import string
import os
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = 'Genera un reto personalizado por alumno'

    def add_arguments(self, parser):
        parser.add_argument('--alumno', type=str, required=True)
        parser.add_argument('--codigo', type=str, required=True)

    def handle(self, *args, **kwargs):
        alumno = kwargs['alumno']
        codigo = kwargs['codigo']

        token = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
        retos = random.sample(range(1, 101), 10)

        data = {
            "alumno": alumno,
            "codigo": codigo,
            "token": token,
            "retos_asignados": retos,
            "rama": f"alumno/{alumno.lower().replace(' ', '-')}-{token[:4]}"
        }

        os.makedirs("retos", exist_ok=True)

        filename = f"retos/{alumno}-{codigo}.json"

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        self.stdout.write(self.style.SUCCESS(f"Archivo generado: {filename}"))
        self.stdout.write(self.style.SUCCESS(f"Token: {token}"))
