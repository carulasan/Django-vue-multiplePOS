from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import redirect
import json

from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate,login,logout
from myapp.models import Order
import datetime
import xlwt



def index(request): 
    return render(request,'index.html',)

@csrf_exempt
def exportAllOrders(request):
    print('ok')
    try:
        response = HttpResponse(content_type='application/ms-excel')
        response['Content-Disposition'] = 'attachment; filename="Report_All_Orders.xls"'


        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet('Report')
        rows = Order.objects.all().values_list('product', 'quantity', 'price', 'totalAmmount',) 
        row_num = 1
        font_style = xlwt.XFStyle()
        font_style.font.bold = True
        try:
            total_earned  = 0
            row_num2 = 0
            for num in rows:
                total_earned = total_earned + num[3]
            

            columns_total = ['Total Earned', f'{total_earned}', ]
    
        
            for col_num in range(len(columns_total)):
                ws.write(row_num2, col_num, columns_total[col_num], font_style)
        except :
            print('error in loop')

        # Sheet header, first row

        columns = ['Product', 'Quantity', 'Price', 'Total Amount',]
    
        
        for col_num in range(len(columns)):
            ws.write(row_num, col_num, columns[col_num], font_style)

        # Sheet body, remaining rows
        font_style = xlwt.XFStyle()
        
        
        
        for row in rows:
            row_num += 1
            for col_num in range(len(row)):
                ws.write(row_num, col_num, row[col_num], font_style)
        
        
        wb.save(response)
        return response

    except:
        print('error')  



@csrf_exempt
def export_to_xls(request,date_start_year,date_start_month,date_start_day,date_end_year,date_end_month,date_end_day):

    try:
        response = HttpResponse(content_type='application/ms-excel')
        response['Content-Disposition'] = 'attachment; filename="Report.xls"'


        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet('Report')
        print(date_end_day)
        rows = Order.objects.filter(date_created__gte=datetime.date(date_start_year,date_start_month,date_start_day) , date_created__lte=datetime.date(date_end_year,date_end_month,date_end_day)).values_list('product', 'quantity', 'price', 'totalAmmount') 
        
        row_num = 1
        font_style = xlwt.XFStyle()
        font_style.font.bold = True
        try:
            total_earned  = 0
            row_num2 = 0
            for num in rows:
                total_earned = total_earned + num[3]
            
            month = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
            columns_total = [ f'Total Earned : {total_earned}', ]
            date_end_day = date_end_day - 1
            if f'{date_start_month}{date_start_day}{date_start_year}' == f'{date_end_month}{date_end_day}{date_end_year}':
                 columns_total.append(f'{month[date_start_month - 1]} {date_start_day}, {date_start_year }')
            else:
                columns_total.append(f'{month[date_start_month - 1]} {date_start_day}, {date_start_year } to {month[date_end_month - 1]} {date_end_day}, {date_end_year }')
           
    
        
            for col_num in range(len(columns_total)):
                ws.write(row_num2, col_num, columns_total[col_num], font_style)
        except :
            print('error in loop')

        # Sheet header, first row

        columns = ['Product', 'Quantity', 'Price', 'Total Amount',]
    
        
        for col_num in range(len(columns)):
            ws.write(row_num, col_num, columns[col_num], font_style)

        # Sheet body, remaining rows
        font_style = xlwt.XFStyle()
        
        
        
        for row in rows:
            row_num += 1
            for col_num in range(len(row)):
                ws.write(row_num, col_num, row[col_num], font_style)
        
        
        wb.save(response)
        return response

    except:
        data = {}
        data['status'] = False
        dump = json.dumps(data)
        return HttpResponse(dump,content_type='application/json') 
    
    

   


 




@csrf_exempt
def OrderBetweenTwoDate(request):
    data = {}
    if request.method == 'POST':
        temp = []
        for i in customerOrder.objects.raw('select * from myapp_order'):
            temp.append({
                "id": i.id,
                })
        
    else:
        data['status'] = False
        dump = json.dumps(data)
        return Response({"message": "Got some data!", "data": 'fdfd'})









from rest_framework.decorators import api_view
from rest_framework.response import Response 
@api_view(['POST'])
def user_login(request):
    userdata = []
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username,password)
        user = authenticate(request,username = username , password = password)
        
        if user:
            i =  user
            userdata.append({
                "id": i.id,
                "email": i.email,
                "is_superuser": i.is_superuser,
                "first_name": i.first_name,
                "last_name": i.last_name,
            })
            
            login(request,user)
            return Response({"message": "Got some data!", "data": userdata})
        else:
           return Response({"message": "Got some data!", "data": userdata})
  
    


@api_view(['GET', 'POST'])
def hello_world(request):
    if request.method == 'POST':
        return Response({"message": "Got some data!", "data": request.data})
    return Response({"message": "Hello, world!"})








@csrf_exempt
def create_user_employee(request):
    if request.method == 'POST':
        
        data = {}
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')
        username_info = request.POST.get('username')
        password_info = request.POST.get('password')
        superuser = request.POST.get('is_superuser')
        try:
            instance = User.objects.create_user(first_name=firstname,last_name=lastname, email=email,username=username_info,password =  password_info,is_superuser = superuser )
            print(instance)
            if instance:
                data['status'] = True 
                data['id'] = instance.id
                dump = json.dumps(data)
                return HttpResponse(dump,content_type='application/json')
            else:
                data['status'] = False
                data['id'] = 0
                dump = json.dumps(data)
                return HttpResponse(dump,content_type='application/json')

        except:
            data['status'] = False
            data['id'] = 0
            dump = json.dumps(data)
            return HttpResponse(dump,content_type='application/json')



@csrf_exempt
def update_employee_information(request):
    if request.method == 'POST':
        print('update_information')
        data = {}
        employee_id = request.POST.get('employee_id')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')
        username_info = request.POST.get('username')
        try:
            instance = User.objects.get(id=employee_id)
            if instance:
                try:
                    instance.first_name = firstname
                    instance.last_name = lastname
                    instance.email = email
                    instance.username = username_info
                    # instance.set_password(password_info)
                    instance.save()
                    data['status'] = True
                    data['id'] = instance.id
                    dump = json.dumps(data)
                    return HttpResponse(dump,content_type='application/json')
                except:
                    data['status'] = False
                    dump = json.dumps(data)
                    return HttpResponse(dump,content_type='application/json')
               
            else:
                data['status'] = False
                
                dump = json.dumps(data)
                return HttpResponse(dump,content_type='application/json')

        except:
            data['status'] = False
            dump = json.dumps(data)
            return HttpResponse(dump,content_type='application/json')

    else:
        data['status'] = False
        dump = json.dumps(data)
        return HttpResponse(dump,content_type='application/json')

@csrf_exempt    
def change_password(request):
    data = {}
    if request.method == 'POST':
        employee_id = request.POST.get('employee_id')
        new_password = request.POST.get('new_password')
        try:
            instance = User.objects.get(id=employee_id)
            instance.set_password(new_password)
            instance.save()
            data['status'] = True
            dump = json.dumps(data)
            return HttpResponse(dump,content_type='application/json')
        except:
            data['status'] = False
            dump = json.dumps(data)
            return HttpResponse(dump,content_type='application/json')
    else:
        data['status'] = False
        dump = json.dumps(data)
        return HttpResponse(dump,content_type='application/json')
 
 

 
 
@csrf_exempt
def user_logout(request):
    if request.method == 'POST':
        data = {}
        logout(request)
        data['status'] = True
        dump = json.dumps(data)
        return HttpResponse(dump,content_type='application/json')
    else:
        data['status'] = False
        dump = json.dumps(data)
        return HttpResponse(dump,content_type='application/json')
 


from rest_framework.decorators import api_view
from rest_framework.response import Response       
from myapp.models import customerOrder
@api_view(['GET', 'POST'])
@csrf_exempt
def OrderBetweenTwoDate(request):
    data = {}
    start_date = '2020-08-29'
    end_date = '2020-09-05'
    if request.method == 'POST':
        temp = []
        for i in customerOrder.objects.raw(f"select * from myapp_order where myapp_order.date_created >= {start_date} and myapp_order.date_created <= {end_date}"):
            temp.append({
                    "id": i.id,
                    "customerOrder": i.customerOrder_id,
                    "product": i.product,
                    "quantity": i.quantity,
                    "price": i.price,
                    "totalAmmount":i.totalAmmount,
                    "date_created": i.date_created,
                    "date_updated": i.date_updated
            })
        return Response({"message": "Got some data!", "data": temp})
    else:
        data['status'] = False
        dump = json.dumps(data)
        return Response({"message": "Got some data!", "data": 'fdfd'})
  

from django.contrib.auth.models import User

@api_view(['GET', 'POST'])
@csrf_exempt
def getUserExist(request):
    data = {}
    if request.method == 'GET':
        temp = []
        for i in User.objects.all():
            temp.append({
                "id": i.id,
                })
        le = len(temp)       
        return Response({"message": "Got some data!", "usersLength": le })
    else:
        return Response({"message": "Error!", "usersLength": 0})


from django.core.mail import send_mail
from django.conf import settings
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from django.core.mail import EmailMultiAlternatives

@csrf_exempt
def send_email(request):
    data = {}
    if request.method == 'POST':  
        mysubject = request.POST['subject']
        email_from = request.POST['email_from']
        email_to = request.POST['email_to']
        content = request.POST['content']
        print('sending........................')
        html_content = content
        # email_from = settings.EMAIL_HOST_USER
        data['status'] = True
        msg = EmailMultiAlternatives(mysubject, html_content, email_from, [email_to,])
        msg.attach_alternative(html_content, "text/html")
        msg.send()

        
        dump = json.dumps(data)
        return HttpResponse(dump,content_type='application/json')









# from sendgrid import SendGridAPIClient
# from sendgrid.helpers.mail import Mail

# @csrf_exempt
# def send_email(request):
#     print('working..............')
#     data = {}
#     if request.method == 'POST':  
#         mysubject = request.POST['subject']
#         email_from = request.POST['email_from']
#         email_to = request.POST['email_to']
#         content = request.POST['content']
#         message = Mail(
#             from_email=email_from,
#             to_emails= email_to,
#             subject= mysubject,
#             html_content= content)
#         try:
#             # wilmarstudio1950@gmail.com
#             # wilmarstudio1950@gmail.com
#             #vli.customercareph@gmail.com
#             newkey = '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'
#             old = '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'
#             api_key = newkey
#             sg = SendGridAPIClient(api_key)
#             response = sg.send(message)    
#             print(response.status_code)
#             print(response.body)
#             print(response.headers)
#             data['statustxt'] = 'success'
#             data['status_code'] = response.status_code
           
#         except Exception as e:
#             print(e)
#             data['statustxt'] = 'error'
        
#         dump = json.dumps(data)
#         return HttpResponse(dump,content_type='application/json')
#     else:
#         data['statustxt'] = 'method not allowed'
#         data['status_code'] = 0
#         dump = json.dumps(data)
#         return HttpResponse(dump,content_type='application/json')







# def handler404(request,exception=None): 
#     return redirect('index')

# def handler500(request,exception=None):
#     return redirect('index')
