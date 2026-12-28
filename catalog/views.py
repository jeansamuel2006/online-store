from django.shortcuts import render

from catalog.models import Product, Contacts


def home(request):
    """Page d'accueil.

    Tâche bonus : affiche en console les 5 derniers produits créés.
    """
    latest_products = Product.objects.order_by('-created_at')[:5]
    print('5 derniers produits créés :')
    for product in latest_products:
        print(f' - {product.name} ({product.price})')
    return render(request, 'catalog/home.html')


def contacts(request):
    """Page de contacts.

    Affiche les coordonnées saisies dans l'admin (modèle Contacts) et
    gère le formulaire de retour (message de confirmation à l'envoi).
    """
    context = {'contacts': Contacts.objects.all()}
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        context['feedback'] = (
            f'Спасибо, {name}! Ваше сообщение отправлено.'
            if name else 'Спасибо! Ваше сообщение отправлено.'
        )
    return render(request, 'catalog/contacts.html', context)
