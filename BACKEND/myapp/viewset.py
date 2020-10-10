from rest_framework import routers, serializers, viewsets


from rest_framework.permissions import IsAuthenticated




from myapp.serializer import User_serializer
from django.contrib.auth.models import User
class User_viewsets(viewsets.ModelViewSet):   
        # permission_classes = (IsAuthenticated,)
        queryset = User.objects.all()
        serializer_class = User_serializer





from myapp.serializer import customerOrder_serializer
from myapp.models import customerOrder
class customerOrder_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = customerOrder.objects.all()
        serializer_class = customerOrder_serializer




from myapp.serializer import customerDeposit_serializer
from myapp.models import customerDeposit
class customerDeposit_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = customerDeposit.objects.all()
        serializer_class = customerDeposit_serializer



from myapp.serializer import Order_serializer
from myapp.models import Order
class Order_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = Order.objects.all() 
        serializer_class = Order_serializer







from myapp.serializer import ProductCategory_serializer
from myapp.models import ProductCategory
class ProductCategory_viewsets(viewsets.ModelViewSet):
        permission_classes = (IsAuthenticated,)
        queryset = ProductCategory.objects.all() 
        serializer_class = ProductCategory_serializer

from myapp.serializer import Product_serializer
from myapp.models import Product
class Product_viewsets(viewsets.ModelViewSet):
        permission_classes = (IsAuthenticated,)
        queryset = Product.objects.all() 
        serializer_class = Product_serializer


from myapp.serializer import FileImage_serializer
from myapp.models import FileImage
class FileImage_viewsets(viewsets.ModelViewSet):
        permission_classes = (IsAuthenticated,)
        queryset = FileImage.objects.all() 
        serializer_class = FileImage_serializer


from myapp.serializer import Supplies_serializer
from myapp.models import Supplies
class Supplies_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = Supplies.objects.all() 
        serializer_class = Supplies_serializer


from myapp.serializer import SuppliesItems_serializer
from myapp.models import SuppliesItems
class SuppliesItems_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = SuppliesItems.objects.all() 
        serializer_class = SuppliesItems_serializer



from myapp.serializer import Expenses_serializer
from myapp.models import Expenses
class Expenses_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = Expenses.objects.all() 
        serializer_class = Expenses_serializer



from myapp.serializer import ExpensesItems_serializer
from myapp.models import ExpensesItems
class ExpensesItems_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = ExpensesItems.objects.all() 
        serializer_class = ExpensesItems_serializer




from myapp.serializer import SupplierInformation_serializer
from myapp.models import SupplierInformation
class SupplierInformation_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = SupplierInformation.objects.all() 
        serializer_class = SupplierInformation_serializer



from myapp.serializer import SupplierProducts_serializer
from myapp.models import SupplierProducts
class SupplierProducts_viewsets(viewsets.ModelViewSet):
        # permission_classes = (IsAuthenticated,)
        queryset = SupplierProducts.objects.all() 
        serializer_class = SupplierProducts_serializer



from myapp.serializer import ExpenseKeyword_serializer
from myapp.models import ExpenseKeyword
class ExpenseKeyword_viewsets(viewsets.ModelViewSet):
        permission_classes = (IsAuthenticated,)
        queryset = ExpenseKeyword.objects.all() 
        serializer_class = ExpenseKeyword_serializer


from myapp.serializer import CompanyInformation_serializer
from myapp.models import CompanyInformation
class CompanyInformation_viewsets(viewsets.ModelViewSet):
        permission_classes = (IsAuthenticated,)
        queryset = CompanyInformation.objects.all() 
        serializer_class = CompanyInformation_serializer

from myapp.serializer import AccessLevel_serializer
from myapp.models import AccessLevel
class AccessLevel_viewsets(viewsets.ModelViewSet):  
        # permission_classes = (IsAuthenticated,)    
        queryset = AccessLevel.objects.all() 
        serializer_class = AccessLevel_serializer



from myapp.serializer import userLogs_serializer
from myapp.models import userLogs
class userLogs_viewsets(viewsets.ModelViewSet):  
        # permission_classes = (IsAuthenticated,)    
        queryset = userLogs.objects.all().order_by('-id')
        serializer_class = userLogs_serializer






