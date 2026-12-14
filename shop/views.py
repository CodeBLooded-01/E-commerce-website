import os
import json
from math import ceil

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt

from .models import Product, Contact, Order, OrderUpdate
from payTm import Checksum


PAYTM_MERCHANT_KEY = os.getenv("PAYTM_MERCHANT_KEY")
PAYTM_MERCHANT_ID = os.getenv("PAYTM_MERCHANT_ID")
PAYTM_CALLBACK_URL = os.getenv("PAYTM_CALLBACK_URL")


def index(request):
    allprod = []
    categories = Product.objects.values_list('category', flat=True).distinct()

    for category in categories:
        products = Product.objects.filter(category=category)
        count = products.count()
        slides = ceil(count / 4) if count else 0
        if count:
            allprod.append([products, range(1, slides), slides])

    return render(request, 'shop/index.html', {'allprod': allprod})


def searchMatch(query, item):
    query = (query or '').strip().lower()
    return (
        query in item.product_name.lower()
        or query in item.desc.lower()
        or query in item.category.lower()
    )


def search(request):
    query = request.GET.get('search', '').strip().lower()
    if len(query) < 4:
        return render(request, 'shop/search.html', {
            'msg': 'Please enter a search query containing at least four characters.'
        })

    allprod = []
    categories = Product.objects.values_list('category', flat=True).distinct()

    for category in categories:
        products = Product.objects.filter(category=category)
        matches = [item for item in products if searchMatch(query, item)]
        count = len(matches)
        slides = ceil(count / 4) if count else 0
        if count:
            allprod.append([matches, range(1, slides), slides])

    return render(request, 'shop/search.html', {
        'allprod': allprod,
        'msg': '' if allprod else 'No products matched your search.'
    })


def about(request):
    return render(request, 'shop/about.html')


def contact(request):
    if request.method == 'POST':
        contact_entry = Contact(
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            desc=request.POST.get('desc', '')
        )
        contact_entry.save()
        return render(request, 'shop/contact.html', {'thank': True})

    return render(request, 'shop/contact.html')


def tracker(request):
    if request.method == 'POST':
        order_id = request.POST.get('orderId', '')
        email = request.POST.get('email', '')

        try:
            order = Order.objects.filter(order_id=order_id, email=email).first()
            if not order:
                return HttpResponse(
                    json.dumps({'status': 'noitem'}),
                    content_type='application/json'
                )

            order_updates = OrderUpdate.objects.filter(order_id=order_id).order_by('time_Stamp')
            updates = [
                {
                    'text': item.update_desc,
                    'time': item.time_Stamp.strftime('%a, %b %d %Y')
                }
                for item in order_updates
            ]
            response = {
                'status': 'success',
                'updates': updates,
                'itemjson': order.items_json
            }
            return HttpResponse(json.dumps(response, default=str), content_type='application/json')
        except (TypeError, ValueError):
            return HttpResponse(
                json.dumps({'status': 'noitem'}),
                content_type='application/json',
                status=400
            )

    return render(request, 'shop/tracker.html')


def productView(request, myid):
    product = get_object_or_404(Product, id=myid)
    return render(request, 'shop/prodView.html', {'product': product})


def checkout(request):
    if request.method == 'POST':
        if not all([PAYTM_MERCHANT_KEY, PAYTM_MERCHANT_ID, PAYTM_CALLBACK_URL]):
            return HttpResponse(
                'Payment gateway is not configured. Set the Paytm environment variables before checkout.',
                status=503
            )

        name = request.POST.get('name', '')
        items_json = request.POST.get('itemsjson', '')
        amount = request.POST.get('amount', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address1', '') + ' ' + request.POST.get('address2', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')
        phone = request.POST.get('phone', '')

        order = Order(
            items_json=items_json,
            amount=amount,
            name=name,
            email=email,
            address=address,
            city=city,
            state=state,
            zip_code=zip_code,
            phone=phone
        )
        order.save()

        OrderUpdate.objects.create(
            order_id=order.order_id,
            update_desc='The order has been placed.'
        )

        param_dict = {
            'MID': PAYTM_MERCHANT_ID,
            'ORDER_ID': str(order.order_id),
            'TXN_AMOUNT': str(amount),
            'CUST_ID': email,
            'INDUSTRY_TYPE_ID': 'Retail',
            'WEBSITE': 'WEBSTAGING',
            'CHANNEL_ID': 'WEB',
            'CALLBACK_URL': PAYTM_CALLBACK_URL
        }
        param_dict['CHECKSUMHASH'] = Checksum.generate_checksum(
            param_dict,
            PAYTM_MERCHANT_KEY
        )
        return render(request, 'shop/paytm.html', {'param_dict': param_dict})

    return render(request, 'shop/checkout.html')


@csrf_exempt
def handlerequest(request):
    if request.method != 'POST':
        return HttpResponse('Payment callback must use POST.', status=405)

    response_dict = request.POST.dict()
    checksum = response_dict.get('CHECKSUMHASH')

    if not PAYTM_MERCHANT_KEY or not checksum:
        return HttpResponse('Payment response could not be verified.', status=400)

    checksum_payload = response_dict.copy()
    verified = Checksum.verify_checksum(
        checksum_payload,
        PAYTM_MERCHANT_KEY,
        checksum
    )
    if not verified:
        return HttpResponse('Payment response checksum validation failed.', status=400)

    if response_dict.get('RESPCODE') == '01':
        response_dict['verification_status'] = 'verified_success'
    else:
        response_dict['verification_status'] = 'verified_not_successful'

    return render(request, 'shop/paymentstatus.html', {'response': response_dict})
