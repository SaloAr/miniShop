from django.shortcuts import render
from django.http import JsonResponse
from .models import Product, CartItem

def home(request):
    products = Product.objects.all()
    return render(request, 'shop/home.html', {'products': products})

def add_to_cart(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return JsonResponse({'error': 'Product not found'}, status=404)

        item, created = CartItem.objects.get_or_create(product=product)
        if not created:
            item.quantity += 1
            item.save()

        return JsonResponse({'message': 'Added to cart!'})
    return JsonResponse({'error': 'Invalid request'}, status=400)
