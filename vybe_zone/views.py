from django.shortcuts import render
from store.models import Product, ReviewRating
from category.models import Category

def home(request):
    products = Product.objects.all().filter(is_available=True).order_by('modified_date')
    categories = Category.objects.all()[:4]

    # Get the reviews
    reviews = None
    for product in products:
        reviews = ReviewRating.objects.filter(product_id=product.id, status=True)

    context = {
        'products': products,
        'reviews': reviews,
        'categories': categories,
    }
    return render(request, 'home.html', context)

