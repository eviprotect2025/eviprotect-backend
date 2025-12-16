from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from evidenceapp.forms import *

from .models import *

# Create your views here.
class LoginView(View):
    def get(self,request):
        return render(request, 'ADMINISTRATION/login.html')
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        try:
            obj=LoginTable.objects.get(username=username,password=password)
            request.session['user_id']=obj.id
            if obj.usertype=='admin':

                return HttpResponse('''<script>alert("login succesful");window.location='/adminhome'</script>''')
            elif obj.usertype=='court':
                return HttpResponse('''<script>alert('login succesful');window.location='/homecourt'</script>''')
            else:           
                return HttpResponse('''<script>alert("inavalid user");window.location='/'</script>''')
        except LoginTable.DoesNotExist:
                return HttpResponse('''<script>alert("inavalid credentials");window.location='/'</script>''')



    
class AdminHomeView(View):
    def get(self,request):
        return render(request, 'ADMINISTRATION/adminhome.html')
    
class CourtView(View):
    def get(self,request):
        c=courttable.objects.all()
        return render(request, 'ADMINISTRATION/court.html',{'court':c})
    
class accpectcourt(View):
    def get(self,request,id):
        c=courttable.objects.get(id=id)
        c.LOGINID.usertype="court"
        c.LOGINID.save()
        return redirect('/court')
    
class rejectedcourt(View):
    def get(self,request,id):
        c=courttable.objects.get(id=id)
        c.LOGINID.usertype="rejected"
        c.LOGINID.save()
        return redirect('/court')
    
    
class ManageInvestView(View):
    def get(self,request):
        c=Investigatortable.objects.all()
        return render(request, 'ADMINISTRATION/manageinvest.html',{'manageinvest' :c})
    
class accpectInvestigator(View):
    def get(self,request,id):
        c=Investigatortable.objects.get(id=id)
        c.LOGINID.usertype="Investigator"
        c.LOGINID.save()
        return redirect('/manageinvest')
       
class rejectedInvestigator(View):
    def get(self,request,id):
        c=Investigatortable.objects.get(id=id)
        c.LOGINID.usertype="rejected"
        c.LOGINID.save()
        return redirect('/manageinvest')
        
class ViewCrime(View):
    def get(self,request):
        c=Crimetable.objects.all()
        return render(request, 'ADMINISTRATION/viewcrime.html',{'viewcrime':c})

    

class HomeCourtView(View):
    def get(self,request):
        return render(request, 'COURT/homecourt.html')
class RegisterView(View):
    def get(self,request):
        return render(request, 'COURT/register.html')
    def post(self,request):
        c=CourtForm(request.POST)
        if c.is_valid():
            reg=c.save(commit=False)
            court=LoginTable.objects.create(username=reg.email, password=request.POST['password'], usertype='pending')
            reg.LOGINID=court
            reg.save()
            return redirect('/')
    
class ViewEvidence(View):
    def get(self,request):
        c=Evidencetable.objects.get(id=id)
        return render(request, 'COURT/viewevidence.html',{'ViewEvidence':c})
    
class ViewProfile(View):
    def get(self,request):
       
        
        return  render(request, 'COURT/viewprofile.html')  
class ViewReport(View):
    def get(self,request):
        c=Crimetable.objects.all()
        return render(request, 'COURT/viewreport.html',{'viewcrime':c})  
    
           
      
