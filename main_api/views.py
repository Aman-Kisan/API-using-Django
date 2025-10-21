from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import viewsets
from main_api.models import Company,Employee
from main_api.serializers import CompanySerializer,EmployeeSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer       


# Create your views here.
class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()            # fetching all datas/ instances of class/ tuples
    # print(queryset)
    # for company in queryset:
    #     print(company,'\t',type(company))
    serializer_class = CompanySerializer        # serializing the data into JSON format 

    renderer_classes = [JSONRenderer]       #  overriding the renderer_classes attribute in view or viewset class to disable the browsable API

    # companies/{companyId}/employees       employees is the function name here
    @action(detail=True,methods=['get'])            
    def employees(self,request,pk=None):

        try:
            company = Company.objects.get(pk=pk)
            emps = Employee.objects.filter(company=company)
            emps_serializer = EmployeeSerializer(emps,many=True,context={'request':request})
            return Response(emps_serializer.data)
        except Exception as e:
            print(e)
            return Response(
                {
                    'message':'company might not exist !! Error'
                }
            )

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    renderer_classes = [JSONRenderer]           #  overriding the renderer_classes attribute in view or viewset class to disable the browsable API