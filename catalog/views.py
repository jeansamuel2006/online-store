from django.shortcuts import render


def home(request):
    """Контроллер главной страницы интернет-магазина."""
    return render(request, 'catalog/home.html')


def contacts(request):
    """Контроллер страницы контактов.

    Обрабатывает форму обратной связи: при POST-запросе принимает
    данные формы и выводит сообщение об успешной отправке.
    """
    context = {}
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        context['feedback'] = (
            f'Спасибо, {name}! Ваше сообщение отправлено.'
            if name else 'Спасибо! Ваше сообщение отправлено.'
        )
    return render(request, 'catalog/contacts.html', context)
