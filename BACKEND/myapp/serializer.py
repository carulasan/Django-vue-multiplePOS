# Serializers define the API representation.
from rest_framework import serializers



from django.contrib.auth.models import User

class User_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url','id','username','password','email','is_superuser','first_name','last_name','date_joined']


from myapp.models import customerOrder
class customerOrder_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = customerOrder
        fields = ['url','id','pending', 'customer','date_due','balance','address','contactNumber','images','preparedBy','totalAmountOrder','date_created','date_updated']


from myapp.models import customerDeposit
class customerDeposit_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = customerDeposit
        fields = ['url','id','customerOrder','deposit','date_created','date_updated']


from myapp.models import Order
class Order_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Order
        fields = ['url','id', 'customerOrder','product','quantity','price','totalAmmount','date_created','date_updated']





from myapp.models import ProductCategory
class ProductCategory_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = ProductCategory
        fields = ['url','id', 'title','date_created','date_updated']

from myapp.models import Product
class Product_serializer(serializers.HyperlinkedModelSerializer):
    # productCategory =  serializers.StringRelatedField()
    class Meta:
        model = Product
        fields = ['url','id', 'productCategory','image','productName','price','quantity','date_created','date_updated']


from myapp.models import FileImage
class FileImage_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = FileImage
        fields = ['url','id','image','date_created','date_updated']

from myapp.models import Supplies
class Supplies_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Supplies
        fields = ['url','id','supplier','preparedBy','status','date_created','date_updated']

from myapp.models import SuppliesItems
class SuppliesItems_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = SuppliesItems
        fields = ['url','id','supplies','quantity','unit','price','totolPrice','productName','date_created','date_updated']



from myapp.models import Expenses
class Expenses_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Expenses
        fields = ['url','id','preparedBy','date_created','date_updated']


from myapp.models import ExpensesItems
class ExpensesItems_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = ExpensesItems
        fields = ['url','id','preparedBy','description','ammount','date_created','date_updated']



from myapp.models import SupplierInformation
class SupplierInformation_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = SupplierInformation
        fields = ['url','id','companyName','address','date_created','date_updated']



from myapp.models import SupplierProducts
class SupplierProducts_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = SupplierProducts
        fields = ['url','id','supplierInformation','unitCost','unit','productName','date_created','date_updated']



from myapp.models import ExpenseKeyword
class ExpenseKeyword_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = ExpenseKeyword
        fields = ['url','id','keyword','date_created','date_updated']


from myapp.models import CompanyInformation
class CompanyInformation_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = CompanyInformation
        fields = ['url','id','companyName','aboutCompany','logo','address','date_created','date_updated']




from myapp.models import AccessLevel
class AccessLevel_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = AccessLevel
        fields = ['url','id','users_instance','moduleName','view','edit','add','delete','printInformation','date_created','date_updated']



from myapp.models import userLogs
class userLogs_serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = userLogs
        fields = ['url','id','userInstance','description','date_created','date_updated']


