from django.core.management import BaseCommand

from catalog.models import Category, Product


class Command(BaseCommand):
    """Vide la base puis insère des catégories et produits de test."""

    help = "Remplit la base avec des données de test (produits et catégories)"

    def handle(self, *args, **options):
        # 1) Supprimer toutes les données existantes (produits d'abord : FK)
        Product.objects.all().delete()
        Category.objects.all().delete()

        # 2) Catégories
        categories_data = [
            {'name': 'Электроника',
             'description': 'Телефоны, ноутбуки и гаджеты'},
            {'name': 'Книги',
             'description': 'Художественная и учебная литература'},
            {'name': 'Одежда',
             'description': 'Мужская и женская одежда'},
        ]
        categories = {}
        for data in categories_data:
            category = Category.objects.create(**data)
            categories[category.name] = category

        # 3) Produits
        products_data = [
            {'name': 'Смартфон', 'description': '128 ГБ памяти',
             'price': 120000, 'category': 'Электроника'},
            {'name': 'Ноутбук', 'description': '16 ГБ ОЗУ, SSD 512 ГБ',
             'price': 350000, 'category': 'Электроника'},
            {'name': 'Роман', 'description': 'Бестселлер года',
             'price': 1500, 'category': 'Книги'},
            {'name': 'Футболка', 'description': '100% хлопок',
             'price': 3000, 'category': 'Одежда'},
        ]
        products = [
            Product(
                name=item['name'],
                description=item['description'],
                price=item['price'],
                category=categories[item['category']],
            )
            for item in products_data
        ]
        Product.objects.bulk_create(products)

        self.stdout.write(
            self.style.SUCCESS('База успешно заполнена тестовыми данными.')
        )
