from django.shortcuts import render

# Create your views here.
def return_school_financials(request):
    return render(request, 'financials/school_financials.html')