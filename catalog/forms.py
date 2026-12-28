from django.forms import ModelForm

from catalog.models import Product


class ProductForm(ModelForm):
    """Formulaire d'ajout/modification d'un produit."""

    class Meta:
        model = Product
        fields = ['name', 'description', 'image', 'category', 'price']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Style Bootstrap sur tous les champs
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
        # Champs obligatoires
        self.fields['name'].required = True
        self.fields['price'].required = True
