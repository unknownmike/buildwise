from django.http import HttpResponse, Http404


def home(request):
    return HttpResponse("<h1>BuildWise</h1><p>Home Repair Booking A System.</p>")


def about(request):
    return HttpResponse("<h1>About BuildWise</h1><p>For Better Enhancement.</p>")


def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"Item number {item_id}")