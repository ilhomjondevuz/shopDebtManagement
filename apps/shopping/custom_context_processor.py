from .models import ShoppingConfig


def shoppingContextProcessor(request):
    object = ShoppingConfig.objects.first()
    context = {
        'shopping': object,
    }
    return context