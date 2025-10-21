from django.urls import path,include
from main_api.views import CompanyViewSet,EmployeeViewSet
from rest_framework import routers


router = routers.DefaultRouter()
router.register(prefix=r'companies',viewset=CompanyViewSet)
router.register(prefix=r'employees',viewset=EmployeeViewSet)


urlpatterns =[
    path('',include(router.urls))
]

# companies/{companyId}/employees