from django.db import models
from django.contrib.auth.models import User


class AccessLevel(models.Model):   
    users_instance = models.ForeignKey(User,on_delete=models.CASCADE)
    moduleName =  models.CharField(max_length=255,null=True,blank=True)
    view =  models.BooleanField(default=False)
    edit =  models.BooleanField(default=False)
    add =  models.BooleanField(default=False)
    delete =  models.BooleanField(default=False)
    printInformation =  models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


# class customerOrder(models.Model):
#     customer = models.CharField(max_length=255,null=True,blank=True)
#     preparedBy = models.CharField(max_length=255,null=True,blank=True)
#     images = models.CharField(max_length=255,null=True,blank=True)
#     totalAmountOrder = models.DecimalField(default=0,decimal_places=2,max_digits=10)
#     date_created = models.DateTimeField(auto_now_add=True)
#     date_updated = models.DateTimeField(auto_now=True)
    


class customerOrder(models.Model):
    customer = models.CharField(max_length=255,null=True,blank=True)
    contactNumber = models.CharField(max_length=255,null=True,blank=True)
    address = models.CharField(max_length=255,null=True,blank=True)
    preparedBy = models.CharField(max_length=255,null=True,blank=True)
    images = models.CharField(max_length=255,null=True,blank=True) #optional
    totalAmountOrder = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    balance = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    date_due = models.CharField(max_length=255,null=True,blank=True)
    pending = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f'{self.customer} {self.id}'


class customerDeposit(models.Model):
    customerOrder = models.ForeignKey('customerOrder',on_delete = models.CASCADE)
    deposit = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    
class Order(models.Model):
    customerOrder = models.ForeignKey('customerOrder',on_delete = models.CASCADE)
    product = models.CharField(max_length=255,null=True,blank=True) #Plastic Lamination - 20
    quantity = models.DecimalField(default=0,decimal_places=0,max_digits=10)
    price = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    totalAmmount = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    


class ProductCategory(models.Model):
    title = models.CharField(max_length=255,null=True,blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f'{self.title}'

class Product(models.Model):
    productCategory = models.ForeignKey('ProductCategory',on_delete = models.CASCADE)
    image = models.CharField(max_length=255,null=True,blank=True) #image_id_from_file_image
    productName = models.CharField(max_length=255,null=True,blank=True)
    quantity = models.DecimalField(default=0,decimal_places=0,max_digits=10)
    price = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class FileImage(models.Model):
    image = models.FileField(upload_to='MediaFiles')
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class Supplies(models.Model):
    supplier = models.CharField(max_length=255,null=True,blank=True)
    preparedBy = models.CharField(max_length=255,null=True,blank=True)
    status = models.BooleanField(default=False)   
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

class SuppliesItems(models.Model):
    supplies = models.ForeignKey('Supplies',on_delete = models.CASCADE)
    quantity = models.DecimalField(default=0,decimal_places=0,max_digits=10)
    productName = models.CharField(max_length=255,null=True,blank=True)
    unit = models.CharField(max_length=255,null=True,blank=True) #box
    price = models.DecimalField(default=0,decimal_places=2,max_digits=10)  
    totolPrice = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class Expenses(models.Model):
    preparedBy = models.CharField(max_length=255,null=True,blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

class ExpensesItems(models.Model):
    preparedBy = models.ForeignKey('Expenses',on_delete = models.CASCADE)
    description = models.CharField(max_length=255,null=True,blank=True)
    ammount = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class SupplierInformation(models.Model):
    companyName =  models.CharField(max_length=255,null=True,blank=True)
    address = models.CharField(max_length=255,null=True,blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class SupplierProducts(models.Model):
    supplierInformation = models.ForeignKey('SupplierInformation',on_delete = models.CASCADE)
    productName =  models.CharField(max_length=255,null=True,blank=True)
    unit = models.CharField(max_length=255,null=True,blank=True) #box
    unitCost = models.DecimalField(default=0,decimal_places=2,max_digits=10)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class ExpenseKeyword(models.Model):   
    keyword =  models.CharField(max_length=255,null=True,blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)


class CompanyInformation(models.Model):   
    companyName =  models.CharField(max_length=255,null=True,blank=True)
    address =  models.CharField(max_length=255,null=True,blank=True)
    aboutCompany =  models.TextField(max_length=1050,null=True,blank=True)
    logo =  models.CharField(max_length=255,null=True,blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

class userLogs(models.Model):   
    userInstance =  models.ForeignKey(User,on_delete = models.CASCADE)
    description =  models.CharField(max_length=255,null=True,blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    


        
    
    


    
    
    
    








