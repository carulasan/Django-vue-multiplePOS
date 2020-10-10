"""myproject URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from rest_framework import routers, serializers, viewsets
from django.conf import settings
from django.conf.urls.static import static

router = routers.DefaultRouter()

from myapp.viewset import customerOrder_viewsets,Order_viewsets
from myapp.viewset import User_viewsets,ProductCategory_viewsets,Product_viewsets
from myapp.viewset import FileImage_viewsets
from myapp.viewset import customerDeposit_viewsets
router.register(r'user', User_viewsets)
router.register(r'customer', customerOrder_viewsets)
router.register(r'customerDeposit', customerDeposit_viewsets)
router.register(r'orders', Order_viewsets)

router.register(r'ProductCategory', ProductCategory_viewsets)
router.register(r'Product', Product_viewsets)
router.register(r'FilesImages', FileImage_viewsets)
from myapp.viewset import  SuppliesItems_viewsets ,Supplies_viewsets
router.register(r'Supplies', Supplies_viewsets)
router.register(r'SupplyItems', SuppliesItems_viewsets)

from myapp.viewset import  Expenses_viewsets ,ExpensesItems_viewsets
router.register(r'ExpensesInstance', Expenses_viewsets)
router.register(r'ExpensesItems', ExpensesItems_viewsets)

from myapp.viewset import  SupplierInformation_viewsets ,SupplierProducts_viewsets
router.register(r'SupplierInformation', SupplierInformation_viewsets)
router.register(r'SupplierProducts', SupplierProducts_viewsets)
from myapp.viewset import ExpenseKeyword_viewsets
router.register(r'ExpenseKeyword', ExpenseKeyword_viewsets)
from myapp.viewset import CompanyInformation_viewsets
router.register(r'CompanyInformation', CompanyInformation_viewsets)
from myapp.viewset import AccessLevel_viewsets
router.register(r'AccessLevel', AccessLevel_viewsets)

from myapp.viewset import userLogs_viewsets
router.register(r'userLogs', userLogs_viewsets)




from django.conf.urls import handler400,handler500,handler404
from myapp import views

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from django.views.generic import TemplateView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', include('myapp.urls')),
    # path('', TemplateView.as_view(template_name="index.html")),
    path('api-auth/', include('rest_framework.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
  
] 
urlpatterns +=  static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


# handler404 = views.handler404
# handler500 = views.handler500


    

