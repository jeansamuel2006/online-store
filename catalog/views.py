from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect

from catalog.forms import ProductForm
from catalog.models import Product, Contacts


def home(request):
    """Page d'accueil : liste paginée de tous les produits."""
    products = Product.objects.all()
    paginator = Paginator(products, 6)
    page_obj = paginator.get_page(request.GET.get('page'))

    # Tâche bonus : afficher en console les 5 derniers produits créés
    latest_products = Product.objects.order_by('-created_at')[:5]
    print('5 derniers produits créés :')
    for product in latest_products:
        print(f' - {product.name} ({product.price})')

    return render(request, 'catalog/home.html', {'page_obj': page_obj})


def product_detail(request, pk):
    """Page détail : récupère le produit par son pk via l'ORM."""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'catalog/product_detail.html', {'product': product})


def product_create(request):
    """Formulaire d'ajout d'un nouveau produit (tâche bonus)."""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            return redirect('catalog:product_detail', pk=product.pk)
    else:
        form = ProductForm()
    return render(request, 'catalog/product_form.html', {'form': form})


def contacts(request):
    """Page de contacts : coordonnées (admin) + formulaire de retour."""
    context = {'contacts': Contacts.objects.all()}
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        context['feedback'] = (
            f'Спасибо, {name}! Ваше сообщение отправлено.'
            if name else 'Спасибо! Ваше сообщение отправлено.'
        )
    return render(request, 'catalog/contacts.html', context)
