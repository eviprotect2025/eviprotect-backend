
from django.urls import  path

from evidenceapp.views import *

urlpatterns = [
    path('', LoginView.as_view(), name='login'), 
    path('adminhome', AdminHomeView.as_view(), name='adminhome'),
    path('court', CourtView.as_view(),name='court' ),
    path('manageinvest', ManageInvestView.as_view(), name='manageinvest'),
    path('viewcrime',ViewCrime.as_view(),name='viewcrime'),
    path('homecourt', HomeCourtView.as_view(),name='homecourt' ),
    path('register', RegisterView.as_view(),name='register'),
    path('viewevidence', ViewEvidence.as_view(),name='viewevidence'),
    path('viewprofile', ViewProfile.as_view(),name='viewprofile'),
    path('viewreport', ViewReport.as_view(),name='viewreport'),
    path('accpectcourt/<int:id>', accpectcourt.as_view(),name='accpectcourt'),
    path('rejectedcourt/<int:id>', rejectedcourt.as_view(),name='rejectedcourt'),
    path('accpectInvestigator/<int:id>', accpectInvestigator.as_view(),name='accpectInvestigator'),
    path('rejectInvestigator/<int:id>', rejectedInvestigator.as_view(),name='rejectInvestigator'),



    
    

]


