import os
import django
from django.core.files import File
from django.core.files.temp import NamedTemporaryFile
from urllib.request import urlopen
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from booking_app.models import (
    Country, City, Service, Hotel, HotelImage,
    Room, RoomImage, Review, Booking, UserProfile
)


def clear_data():
    """Очистка существующих данных"""
    print("Очистка базы данных...")
    Booking.objects.all().delete()
    Review.objects.all().delete()
    RoomImage.objects.all().delete()
    Room.objects.all().delete()
    HotelImage.objects.all().delete()
    Hotel.objects.all().delete()
    Service.objects.all().delete()
    City.objects.all().delete()
    Country.objects.all().delete()
    UserProfile.objects.filter(is_superuser=False).delete()
    print("База данных очищена!")


def create_countries():
    """Создание стран"""
    print("\nСоздание стран...")
    countries_data = [
        {'name_en': 'Kyrgyzstan', 'name_ru': 'Кыргызстан', 'name_ky': 'Кыргызстан'},
        {'name_en': 'Kazakhstan', 'name_ru': 'Казахстан', 'name_ky': 'Казакстан'},
        {'name_en': 'Uzbekistan', 'name_ru': 'Узбекистан', 'name_ky': 'Өзбекстан'},
        {'name_en': 'Turkey', 'name_ru': 'Турция', 'name_ky': 'Түркия'},
        {'name_en': 'UAE', 'name_ru': 'ОАЭ', 'name_ky': 'БАӨ'},
        {'name_en': 'Russia', 'name_ru': 'Россия', 'name_ky': 'Россия'},
    ]

    countries = []
    for data in countries_data:
        country = Country.objects.create(
            country_name=data['name_en'],
            country_name_en=data['name_en'],
            country_name_ru=data['name_ru'],
            country_name_ky=data['name_ky']
        )
        countries.append(country)
        print(f"  ✓ Создана страна: {country.country_name}")

    return countries


def create_cities(countries):
    """Создание городов"""
    print("\nСоздание городов...")
    cities_data = [
        {'name_en': 'Bishkek', 'name_ru': 'Бишкек', 'name_ky': 'Бишкек', 'country': 0},
        {'name_en': 'Issyk-Kul', 'name_ru': 'Иссык-Куль', 'name_ky': 'Ысык-Көл', 'country': 0},
        {'name_en': 'Almaty', 'name_ru': 'Алматы', 'name_ky': 'Алматы', 'country': 1},
        {'name_en': 'Tashkent', 'name_ru': 'Ташкент', 'name_ky': 'Ташкент', 'country': 2},
        {'name_en': 'Istanbul', 'name_ru': 'Стамбул', 'name_ky': 'Стамбул', 'country': 3},
        {'name_en': 'Dubai', 'name_ru': 'Дубай', 'name_ky': 'Дубай', 'country': 4},
    ]

    cities = []
    for data in cities_data:
        city = City.objects.create(
            city_name=data['name_en'],
            city_name_en=data['name_en'],
            city_name_ru=data['name_ru'],
            city_name_ky=data['name_ky']
        )
        cities.append(city)
        print(f"  ✓ Создан город: {city.city_name}")

    return cities


def create_services():
    """Создание услуг"""
    print("\nСоздание услуг...")
    services_data = [
        {'name_en': 'WiFi', 'name_ru': 'WiFi', 'name_ky': 'WiFi'},
        {'name_en': 'Swimming Pool', 'name_ru': 'Бассейн', 'name_ky': 'Бассейн'},
        {'name_en': 'Spa', 'name_ru': 'Спа', 'name_ky': 'Спа'},
        {'name_en': 'Restaurant', 'name_ru': 'Ресторан', 'name_ky': 'Ресторан'},
        {'name_en': 'Parking', 'name_ru': 'Парковка', 'name_ky': 'Токтоочу жай'},
        {'name_en': 'Gym', 'name_ru': 'Тренажерный зал', 'name_ky': 'Спорт зал'},
    ]

    services = []
    for data in services_data:
        service = Service.objects.create(
            service_name=data['name_en'],
            service_name_en=data['name_en'],
            service_name_ru=data['name_ru'],
            service_name_ky=data['name_ky']
        )
        services.append(service)
        print(f"  ✓ Создана услуга: {service.service_name}")

    return services


def create_hotels(countries, cities, services):
    """Создание отелей"""
    print("\nСоздание отелей...")
    hotels_data = [
        {
            'name_en': 'Hyatt Regency Bishkek',
            'name_ru': 'Hyatt Regency Бишкек',
            'name_ky': 'Hyatt Regency Бишкек',
            'country': 0, 'city': 0,
            'street_en': '191 Abdrakhmanov Street',
            'street_ru': 'улица Абдрахманова 191',
            'street_ky': 'Абдрахманов көчөсү 191',
            'postal': 720000,
            'stars': 5,
            'desc_en': 'Luxury hotel in the heart of Bishkek with stunning mountain views. Features modern rooms, multiple restaurants, and conference facilities.',
            'desc_ru': 'Роскошный отель в самом центре Бишкека с потрясающим видом на горы. Современные номера, несколько ресторанов и конференц-залы.',
            'desc_ky': 'Бишкектин борборунда жайгашкан люкс мейманкана. Заманбап бөлмөлөр, бир нече ресторан жана конференц-залдар.',
            'services': [0, 1, 2, 3, 4, 5]
        },
        {
            'name_en': 'Orion Hotel Bishkek',
            'name_ru': 'Орион Отель Бишкек',
            'name_ky': 'Орион Мейманкана Бишкек',
            'country': 0, 'city': 0,
            'street_en': '272 Chui Avenue',
            'street_ru': 'проспект Чуй 272',
            'street_ky': 'Чүй проспектиси 272',
            'postal': 720001,
            'stars': 4,
            'desc_en': 'Comfortable hotel with excellent location on main avenue. Perfect for business and leisure travelers.',
            'desc_ru': 'Комфортабельный отель с отличным расположением на главном проспекте. Идеально для деловых и туристических поездок.',
            'desc_ky': 'Негизги проспекттеги ыңгайлуу мейманкана. Иш жана эс алуу үчүн эң сонун.',
            'services': [0, 3, 4, 5]
        },
        {
            'name_en': 'Aurora Resort Issyk-Kul',
            'name_ru': 'Аврора Резорт Иссык-Куль',
            'name_ky': 'Аврора Резорт Ысык-Көл',
            'country': 0, 'city': 1,
            'street_en': 'Cholpon-Ata Beach',
            'street_ru': 'Пляж Чолпон-Ата',
            'street_ky': 'Чолпон-Ата пляжы',
            'postal': 722000,
            'stars': 4,
            'desc_en': 'Beach resort on beautiful Issyk-Kul Lake. Direct beach access, water sports, and mountain activities.',
            'desc_ru': 'Пляжный курорт на прекрасном озере Иссык-Куль. Прямой выход на пляж, водные виды спорта и горные развлечения.',
            'desc_ky': 'Ысык-Көл көлүндөгү пляж курорту. Түздөн-түз пляжга чыгуу, суу спорттору жана тоо көңүл ачуулары.',
            'services': [0, 1, 2, 3, 4]
        },
        {
            'name_en': 'The Ritz-Carlton Almaty',
            'name_ru': 'Ритц-Карлтон Алматы',
            'name_ky': 'Ритц-Карлтон Алматы',
            'country': 1, 'city': 2,
            'street_en': '97A Esentai Avenue',
            'street_ru': 'проспект Есентай 97А',
            'street_ky': 'Есентай даңгылы 97А',
            'postal': 50000,
            'stars': 5,
            'desc_en': 'Five-star luxury in Almaty\'s financial district. World-class dining, spa, and impeccable service.',
            'desc_ru': 'Пятизвездочная роскошь в финансовом районе Алматы. Рестораны мирового класса, спа и безупречный сервис.',
            'desc_ky': 'Алматынын финансы районунда беш жылдызчалуу люкс. Дүйнөлүк деңгээлдеги тамактануу, спа жана мыкты кызмат.',
            'services': [0, 1, 2, 3, 4, 5]
        },
        {
            'name_en': 'Hilton Tashkent City',
            'name_ru': 'Хилтон Ташкент Сити',
            'name_ky': 'Хилтон Ташкент Сити',
            'country': 2, 'city': 3,
            'street_en': '1 Navoi Street',
            'street_ru': 'улица Навои 1',
            'street_ky': 'Навои көчөсү 1',
            'postal': 100000,
            'stars': 5,
            'desc_en': 'Modern luxury hotel in historic Tashkent. Rooftop restaurant with panoramic city views.',
            'desc_ru': 'Современный роскошный отель в историческом Ташкенте. Ресторан на крыше с панорамным видом на город.',
            'desc_ky': 'Тарыхый Ташкенттеги заманбап люкс мейманкана. Чатырдагы ресторан шаардын көрүнүшү менен.',
            'services': [0, 1, 2, 3, 4, 5]
        },
        {
            'name_en': 'Four Seasons Istanbul',
            'name_ru': 'Фор Сизонс Стамбул',
            'name_ky': 'Фор Сизонс Стамбул',
            'country': 3, 'city': 4,
            'street_en': 'Tevkifhane Sokak No:1 Sultanahmet',
            'street_ru': 'улица Тевкифхане 1, Султанахмет',
            'street_ky': 'Тевкифхане көчөсү 1, Султанахмет',
            'postal': 34122,
            'stars': 5,
            'desc_en': 'Historic boutique hotel in Old City. Walking distance to Blue Mosque and Hagia Sophia.',
            'desc_ru': 'Исторический бутик-отель в Старом городе. В пешей доступности Голубая мечеть и Айя-София.',
            'desc_ky': 'Эски шаардагы тарыхый бутик мейманкана. Көк мечитке жана Айя-Софияга жөө басып жетүүгө болот.',
            'services': [0, 2, 3, 4]
        },
    ]

    hotels = []
    for data in hotels_data:
        hotel = Hotel.objects.create(
            hotel_name=data['name_en'],
            hotel_name_en=data['name_en'],
            hotel_name_ru=data['name_ru'],
            hotel_name_ky=data['name_ky'],
            country=countries[data['country']],
            city=cities[data['city']],
            street=data['street_en'],
            street_en=data['street_en'],
            street_ru=data['street_ru'],
            street_ky=data['street_ky'],
            postal_code=data['postal'],
            hotel_stars=data['stars'],
            description=data['desc_en'],
            description_en=data['desc_en'],
            description_ru=data['desc_ru'],
            description_ky=data['desc_ky']
        )

        # Добавление услуг
        for service_idx in data['services']:
            hotel.hotel_service.add(services[service_idx])

        hotels.append(hotel)
        print(f"  ✓ Создан отель: {hotel.hotel_name}")

    return hotels


def create_rooms(hotels):
    """Создание номеров"""
    print("\nСоздание номеров...")

    room_types_data = [
        ('Люкс', 'Suite', 'Люкс', 'Люкс'),
        ('Полулюкс', 'Junior Suite', 'Полулюкс', 'Жарым люкс'),
        ('Семейный', 'Family Room', 'Семейный', 'Үй-бүлөлүк'),
        ('Эконом', 'Economy', 'Эконом', 'Эконом'),
        ('Одноместный', 'Single', 'Одноместный', 'Бир орундуу'),
    ]

    room_status_data = [
        ('Свободен', 'Available', 'Свободен', 'Бош'),
        ('Занят', 'Occupied', 'Занят', 'Ээлеген'),
        ('Забронирован', 'Reserved', 'Забронирован', 'Броньдалган'),
    ]

    rooms = []
    room_prices = {
        'Люкс': 15000,
        'Полулюкс': 10000,
        'Семейный': 8000,
        'Эконом': 5000,
        'Одноместный': 4000,
    }

    for hotel in hotels:
        base_price = 3000 if hotel.hotel_stars <= 3 else 5000 if hotel.hotel_stars == 4 else 10000

        for i, (room_type_ru, room_type_en, _, room_type_ky) in enumerate(room_types_data):
            status_ru, status_en, _, status_ky = room_status_data[i % len(room_status_data)]

            room = Room.objects.create(
                hotel=hotel,
                price=base_price + room_prices[room_type_ru],
                room_number=100 + i + 1,
                room_type=room_type_ru,
                room_type_en=room_type_en,
                room_type_ru=room_type_ru,
                room_type_ky=room_type_ky,
                room_status=status_ru,
                room_status_en=status_en,
                room_status_ru=status_ru,
                room_status_ky=status_ky,
                description=f'{room_type_en} with modern amenities',
                description_en=f'{room_type_en} with modern amenities and comfortable furniture',
                description_ru=f'{room_type_ru} с современными удобствами и комфортной мебелью',
                description_ky=f'{room_type_ky} заманбап шарттар жана ыңгайлуу эмерек менен'
            )
            rooms.append(room)

    print(f"  ✓ Создано {len(rooms)} номеров")
    return rooms


def create_users():
    """Создание пользователей"""
    print("\nСоздание пользователей...")

    countries = list(Country.objects.all())

    users_data = [
        {'username': 'azamat_client', 'email': 'azamat@mail.ru', 'first_name': 'Azamat',
         'last_name': 'Sultanov', 'age': 28, 'role': 'client', 'phone': '+996555123456'},
        {'username': 'elena_owner', 'email': 'elena@mail.ru', 'first_name': 'Elena',
         'last_name': 'Ivanova', 'age': 35, 'role': 'owner', 'phone': '+996555234567'},
        {'username': 'nurlan_client', 'email': 'nurlan@mail.ru', 'first_name': 'Nurlan',
         'last_name': 'Bekmuratov', 'age': 42, 'role': 'client', 'phone': '+996555345678'},
        {'username': 'maria_client', 'email': 'maria@mail.ru', 'first_name': 'Maria',
         'last_name': 'Petrova', 'age': 31, 'role': 'client', 'phone': '+996555456789'},
        {'username': 'timur_owner', 'email': 'timur@mail.ru', 'first_name': 'Timur',
         'last_name': 'Asanov', 'age': 45, 'role': 'owner', 'phone': '+996555567890'},
        {'username': 'aida_client', 'email': 'aida@mail.ru', 'first_name': 'Aida',
         'last_name': 'Karimova', 'age': 26, 'role': 'client', 'phone': '+996555678901'},
    ]

    users = []
    for i, data in enumerate(users_data):
        user = UserProfile.objects.create_user(
            username=data['username'],
            email=data['email'],
            password='password123',
            first_name=data['first_name'],
            last_name=data['last_name'],
            age=data['age'],
            user_role=data['role'],
            phone_number=data['phone'],
            country=countries[i % len(countries)]
        )
        users.append(user)
        print(f"  ✓ Создан пользователь: {user.username} ({user.user_role})")

    return users


def create_reviews(users, hotels):
    """Создание отзывов"""
    print("\nСоздание отзывов...")

    reviews_data = [
        {'rating': 9, 'comment_en': 'Excellent hotel! Great service and beautiful rooms.',
         'comment_ru': 'Отличный отель! Прекрасный сервис и красивые номера.',
         'comment_ky': 'Мыкты мейманкана! Сонун кызмат жана сулуу бөлмөлөр.'},
        {'rating': 8, 'comment_en': 'Very comfortable stay. Would definitely recommend.',
         'comment_ru': 'Очень комфортное пребывание. Определенно рекомендую.',
         'comment_ky': 'Абдан ыңгайлуу болдум. Сунушташым анык.'},
        {'rating': 7, 'comment_en': 'Good hotel, nice location but a bit pricey.',
         'comment_ru': 'Хороший отель, отличное расположение, но немного дорого.',
         'comment_ky': 'Жакшы мейманкана, жери сонун, бирок бир аз кымбат.'},
        {'rating': 9, 'comment_en': 'Amazing view and wonderful staff. Highly recommended!',
         'comment_ru': 'Потрясающий вид и замечательный персонал. Очень рекомендую!',
         'comment_ky': 'Укмуштуудай көрүнүш жана сонун кызматкерлер. Абдан сунуштайм!'},
        {'rating': 8, 'comment_en': 'Clean rooms, good breakfast, friendly staff.',
         'comment_ru': 'Чистые номера, хороший завтрак, дружелюбный персонал.',
         'comment_ky': 'Таза бөлмөлөр, жакшы эртең мененки тамак, ынтымактуу кызматкерлер.'},
        {'rating': 6, 'comment_en': 'Decent hotel but rooms need renovation.',
         'comment_ru': 'Приличный отель, но номера нуждаются в ремонте.',
         'comment_ky': 'Жакшы мейманкана, бирок бөлмөлөр оңдоого муктаж.'},
    ]

    reviews = []
    for i, hotel in enumerate(hotels):
        user = users[i % len(users)]
        data = reviews_data[i % len(reviews_data)]

        review = Review.objects.create(
            user=user,
            hotel=hotel,
            rating=data['rating'],
            comment=data['comment_en'],
            comment_en=data['comment_en'],
            comment_ru=data['comment_ru'],
            comment_ky=data['comment_ky']
        )
        reviews.append(review)
        print(f"  ✓ Создан отзыв от {user.username} для {hotel.hotel_name}")

    return reviews


def create_bookings(users, hotels, rooms):
    """Создание бронирований"""
    print("\nСоздание бронирований...")

    today = date.today()
    bookings = []

    booking_data = [
        {'days_from_now': 5, 'duration': 3},
        {'days_from_now': 10, 'duration': 5},
        {'days_from_now': 15, 'duration': 7},
        {'days_from_now': 20, 'duration': 4},
        {'days_from_now': 25, 'duration': 2},
        {'days_from_now': 30, 'duration': 6},
    ]

    for i, data in enumerate(booking_data):
        user = users[i % len(users)]
        hotel = hotels[i % len(hotels)]
        room = rooms[i * 5 % len(rooms)]  # Выбираем разные номера

        check_in = today + timedelta(days=data['days_from_now'])
        check_out = check_in + timedelta(days=data['duration'])

        booking = Booking.objects.create(
            user=user,
            hotel=hotel,
            room=room,
            check_in=check_in,
            check_out=check_out
        )
        bookings.append(booking)
        print(f"  ✓ Создано бронирование: {user.username} -> {hotel.hotel_name}, комната {room.room_number}")

    return bookings


def main():
    print("=" * 60)
    print("НАЧАЛО ЗАПОЛНЕНИЯ БАЗЫ ДАННЫХ")
    print("=" * 60)

    # Очистка данных
    clear_data()

    # Создание данных
    countries = create_countries()
    cities = create_cities(countries)
    services = create_services()
    hotels = create_hotels(countries, cities, services)
    rooms = create_rooms(hotels)
    users = create_users()
    reviews = create_reviews(users, hotels)
    bookings = create_bookings(users, hotels, rooms)

    print("\n" + "=" * 60)
    print("СТАТИСТИКА:")
    print("=" * 60)
    print(f"Стран: {len(countries)}")
    print(f"Городов: {len(cities)}")
    print(f"Услуг: {len(services)}")
    print(f"Отелей: {len(hotels)}")
    print(f"Номеров: {len(rooms)}")
    print(f"Пользователей: {len(users)}")
    print(f"Отзывов: {len(reviews)}")
    print(f"Бронирований: {len(bookings)}")
    print("=" * 60)
    print("✅ БАЗА ДАННЫХ УСПЕШНО ЗАПОЛНЕНА!")
    print("=" * 60)


if __name__ == '__main__':
    main()