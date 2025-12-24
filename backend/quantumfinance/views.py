from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import random

@csrf_exempt
def optimize_portfolio(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=400)

    data = json.loads(request.body)
    stocks = data.get("stocks", [])
    investment = data.get("investment", 0)

    if len(stocks) == 0:
        return JsonResponse({"error": "No stocks sent"}, status=400)

    selection = [0] * len(stocks)
    best = random.randint(0, len(stocks)-1)
    selection[best] = 1

    return JsonResponse({
        "selection": selection,
        "investment": investment
    })

