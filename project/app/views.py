from django.shortcuts import render ,redirect
from .forms import itemform
from .models import *
# Create your views here.
# def landing(req):
#     if req.method =='POST':
#       form =itemform(req.POST)

#       if form.is_valid():
#         form.save()
#     item =item.objects.all()
#     form = itemform()   
#     return render(req,'landing.html',{'fm':form ,'item':item})



# from .models import Item   # make sure this is the correct model name
# from .forms import itemform

def landing(req):
    if req.method == 'POST':
        form = itemform(req.POST)
        if form.is_valid():
            form.save()
    else:
        form = itemform()

    items = item.objects.all()   # use proper model name here
    return render(req, 'landing.html', {'fm': form, 'items': items})


def addtocart(req, pk):
    # Agar session me 'cart' None hai to [] use karo
    cart = req.session.get('cart')

    if not isinstance(cart, list):   # agar None ya kuch aur mila
        cart = []

    # pk ko int me convert karo (safe side)
    try:
        pk = int(pk)
    except:
        pass

    # item add karo
    cart.append(pk)

    # wapas session me save karo
    req.session['cart'] = cart
    req.session.modified = True  # ensure Django saves it

    print("Current Cart:", cart)

    form = itemform()

    items = item.objects.all()   # use proper model name here
    return render(req, 'landing.html', {'fm': form, 'items': items})


    

def cart(req):
    cart = req.session.get('cart', [])
    l = []

    for i in cart:
        
            item_detail = item.objects.get(id=i)
            d = {
                'id': item_detail.id,
                'name': item_detail.name,   
                'description': item_detail.des,
            }
            l.append(d)  
        

    print("Cart data:", l)
    data = {'data': l}
    count = len(l)

    data = {'data': l, 'count': count}
    return render(req, 'cart.html', data)
   


def removecart(request, pk):
    cart = request.session.get('cart', [])
    if pk in cart:
        cart.remove(pk)   
        request.session['cart'] = cart
    return redirect('cart')
