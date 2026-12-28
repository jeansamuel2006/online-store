from django.db import models

# Champs facultatifs : évite de répéter blank/null
NULLABLE = {'blank': True, 'null': True}


class Category(models.Model):
    """Catégorie de produits."""

    name = models.CharField(max_length=150, verbose_name='Наименование')
    description = models.TextField(verbose_name='Описание', **NULLABLE)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']


class Product(models.Model):
    """Produit du catalogue."""

    name = models.CharField(max_length=150, verbose_name='Наименование')
    description = models.TextField(verbose_name='Описание', **NULLABLE)
    image = models.ImageField(
        upload_to='products/', verbose_name='Изображение', **NULLABLE
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Категория',
        **NULLABLE,
    )
    price = models.PositiveIntegerField(verbose_name='Цена за покупку')
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name='Дата последнего изменения'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ['name']


class Contacts(models.Model):
    """Coordonnées affichées sur la page Contacts (tâche bonus)."""

    name = models.CharField(max_length=150, verbose_name='Название')
    phone = models.CharField(max_length=50, verbose_name='Телефон', **NULLABLE)
    email = models.EmailField(verbose_name='Эл. почта', **NULLABLE)
    address = models.CharField(max_length=255, verbose_name='Адрес', **NULLABLE)
    schedule = models.CharField(
        max_length=255, verbose_name='Режим работы', **NULLABLE
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'
