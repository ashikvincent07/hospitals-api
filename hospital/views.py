from django.shortcuts import render
from django.views.generic import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.http import JsonResponse

from json import loads

from hospital.models import Hospital

@method_decorator(csrf_exempt, name="dispatch")
class HospitalCreateListView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        Hospital.objects.create(**data)

        return JsonResponse({"message" : "Hospital created", "data" : data, "status" : "201 created"})
    
    def get(self, request, *args, **kwargs):

        qs = Hospital.objects.all()

        if "location" in request.GET:
            search_location = request.GET.get("location")
            qs = qs.filter(location=search_location)

        if "department" in request.GET:
            search_department = request.GET.get("department")
            qs = qs.filter(department=search_department)

        if "is_emergency" in request.GET:
            search_is_emergency = request.GET.get("is_emergency")
            qs = qs.filter(is_emergency=search_is_emergency)

        if "available_beds_gt" in request.GET:
            search_available_beds = (request.GET.get("available_beds_gt"))
            qs = qs.filter(available_beds__gt=search_available_beds)

        elif "available_beds_lt" in request.GET:
            search_available_beds = (request.GET.get("available_beds_lt"))
            qs = qs.filter(available_beds__lt=search_available_beds)

            

        data = list(qs.values())

        return JsonResponse({"data" : data, "status" : "200 ok"})
    

    #  "name": "METRO Scans and Hospital",
    # "location": "Nellikkunnu",
    # "department": "Radiology & Internal Medicine",
    # "doctor_incharge": "Dr. Abdul Aziz",
    # "total_beds": 180,
    # "available_beds": 22,
    # "contact_number": "04872433000",
    # "is_emergency": true
    


@method_decorator(csrf_exempt, name="dispatch")
class HospitalRetrieveUpdateDeleteView(View):


    def get(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        data = list(Hospital.objects.filter(id=id).values())

        return JsonResponse({"data" : data, "status" : "200 ok"})
    

    def put(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        data = loads(request.body)

        Hospital.objects.filter(id=id).update(**data)

        updated_data = list(Hospital.objects.filter(id=id).values())

        return JsonResponse({"updated_data" : updated_data, "status" : "200 ok"})


    def delete(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        qs = Hospital.objects.get(id=id)

        name = qs.name

        qs.delete()

        return JsonResponse({"message" : f"{name} deleted", "status" : "200 ok"}) 



