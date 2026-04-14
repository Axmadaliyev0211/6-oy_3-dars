from django.shortcuts import render
from django.http import HttpRequest,HttpResponse


cars = [
    {
        "id": 1,
        "model": "Tesla Model 3",
        "brand": "Tesla",
        "year": 2024,
        "engine": "Electric",
        "price": "42,000 USD",
        "company": "Tesla Inc.",
        "address": "1 Tesla Road, Austin, Texas, USA",
        "phone": "+1 (888) 518-3752",
        "email": "info@tesla.com",
        "description": "Tesla kompaniyasining eng ommabop elektr sedani. Avtopilot tizimi va yuqori tezlikka ega."
    },
    {
        "id": 2,
        "model": "Toyota Camry",
        "brand": "Toyota",
        "year": 2025,
        "engine": "Hybrid 2.5L",
        "price": "28,000 USD",
        "company": "Toyota Motor Corporation",
        "address": "1 Toyota-cho, Toyota City, Aichi Prefecture, Japan",
        "phone": "+81 565-28-2121",
        "email": "global@toyota.com",
        "description": "Ishonchli va tejamkor oilaviy sedan. Dunyodagi eng kop sotiladigan avtomobillardan biri."
    },
    {
        "id": 3,
        "model": "BMW M5",
        "brand": "BMW",
        "year": 2025,
        "engine": "4.4L V8 Twin-Turbo",
        "price": "120,000 USD",
        "company": "Bayerische Motoren Werke AG",
        "address": "Petuelring 130, 80809 Munich, Germany",
        "phone": "+49 89 382-0",
        "email": "info@bmw.com",
        "description": "Sport va hashamatning mukammal uygunligi. 700 ot kuchiga ega kuchli sedan."
    },
    {
        "id": 4,
        "model": "Mercedes-Benz G-Class",
        "brand": "Mercedes-Benz",
        "year": 2024,
        "engine": "4.0L V8 Biturbo",
        "price": "150,000 USD",
        "company": "Mercedes-Benz Group AG",
        "address": "Mercedesstraße 120, 70372 Stuttgart, Germany",
        "phone": "+49 711 17-0",
        "email": "contact@mercedes-benz.com",
        "description": "G-Wagon nomi bilan mashhur, yoltanlamas va hashamatli avtomobil. Kopchilikning orzusi."
    }
]




def home(request: HttpRequest):
    context = {
        'cars': cars
    }
    return render(request, 'main/index.html', context)


def car_detail(request, car_id):
    for car in cars:
        if car.get('id') == car_id:
            context = {
                'car': car
            }
            
            return render(request, 'main/detail.html', context)
    return HttpResponse('Bunday car mavjud emas', status=404)

def car_we(request, car_id):
    for car in cars:
        if car.get('id') == car_id:
            context = {
                'car': car
            }
            
            return render(request, 'main/we.html', context)
    return HttpResponse('Kompaniya haqida malumot topilmadi', status=404)
