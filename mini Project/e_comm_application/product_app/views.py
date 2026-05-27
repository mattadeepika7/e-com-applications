from django.shortcuts import render, redirect
from .models import Product


# ========================
# VIEW + SEARCH PRODUCTS
# ========================
def view_product(request):
    query = request.GET.get('search')

    if query:
        data = Product.objects.filter(p_name__icontains=query)
    else:
        data = Product.objects.all()

    return render(request, 'view_product.html', {'data': data})


# ========================
# ADD PRODUCT
# ========================
def add_product(request):
    if request.method == "POST":
        Product.objects.create(
            p_name=request.POST['p_name'],
            p_type=request.POST['p_type'],
            price=request.POST['price'],
            quantity=request.POST['quantity']
        )
    return redirect('/products/view_product/')


# ========================
# DELETE PRODUCT
# ========================
def delete_product(request, id):
    Product.objects.get(id=id).delete()
    return redirect('/products/view_product/')


# ========================
# UPDATE PRODUCT
# ========================
def update_product(request, id):
    product = Product.objects.get(id=id)

    if request.method == "POST":
        product.p_name = request.POST['p_name']
        product.p_type = request.POST['p_type']
        product.price = request.POST['price']
        product.quantity = request.POST['quantity']
        product.save()

        return redirect('/products/view_product/')

    return render(request, 'update_product.html', {'data': product})


def add_to_cart(request, id):
    cart = request.session.get('cart', [])

    if id not in cart:
        cart.append(id)

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('/products/cart/')
def cart_page(request):
    cart = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart)

    return render(request, 'cart.html', {'products': products})
def cart_page(request):
    cart = request.session.get('cart', [])

    products = Product.objects.filter(id__in=cart)

    total = 0

    for p in products:
        total += float(p.price)

    return render(request, 'cart.html', {
        'products': products,
        'total': total
    })
def remove_from_cart(request, id):
    cart = request.session.get('cart', [])

    if id in cart:
        cart.remove(id)

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('/products/cart/')