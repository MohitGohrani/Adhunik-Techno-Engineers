from django.shortcuts import render
from .models  import *
from .forms import ServiceRequestForm
from django.shortcuts import redirect
# Create your views here.
def home(request):
    top_bar=topbar.objects.first()
    carousel=Slider.objects.all()
    about_section=AboutUs.objects.first()
    feature_section=feature.objects.first()
    service_section=Service.objects.all()
    price_section=engagementmodels.objects.all()
    contact_section=ContactUs.objects.first()
    testimonial_section=Testimonial.objects.all()
    team_section=Team.objects.all()
    vendor_section=vendors.objects.all()
    facts_section=facts.objects.all()
    FAQ_section=FAQ.objects.all()
    FAQ_section2=FAQ_gallery.objects.all()
    OngoingProject_section=OngoingProject.objects.all()
    CompletedProject_section=CompletedProject.objects.all()
    homeheadings_section=Home.objects.first()

    if request.method == 'POST':
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('formsubmit')  # or return render with success message
    else:
        form = ServiceRequestForm()
    return render(request,'index.html',{'form': form,'topbar_con':top_bar,'carousel_con':carousel,'about_con':about_section,'feature_con':feature_section,'service_con':service_section,'price_con':price_section,'contact_con':contact_section,'testimonial_con':testimonial_section,'team_con':team_section,'vendor_con':vendor_section,'facts_con':facts_section,'FAQ_con':FAQ_section,'FAQ_con2':FAQ_section2,'ongoingproject_con':OngoingProject_section,'completedproject_con':CompletedProject_section,'homeheadings_con':homeheadings_section})

def about(request):
    top_bar=topbar.objects.first()
    vendor_section=vendors.objects.all()
    about_section=AboutUs.objects.first()
    mission_section=About_mission.objects.all()
    team_section=Team.objects.all()
    feature_section=feature.objects.first()
    homeheadings_section=Home.objects.first()
    aboutheadings_section=about_heading.objects.first()
    return render(request,'about.html',{'topbar_con':top_bar,'aboutheadings_con':aboutheadings_section,'vendor_con':vendor_section,'about_con':about_section,'mission_con':mission_section,'team_con':team_section,'feature_con':feature_section,'homeheadings_con':homeheadings_section})

def service(request):
    top_bar=topbar.objects.first()
    vendor_section=vendors.objects.all()
    service_section=Service.objects.all()
    testimonial_section=Testimonial.objects.all()
    homeheadings_section=Home.objects.first()
    return render(request,'service.html',{'topbar_con':top_bar,'vendor_con':vendor_section,'service_con':service_section,'testimonial_con':testimonial_section,'homeheadings_con':homeheadings_section})

def completedproject(request):
    top_bar=topbar.objects.first()
    return render(request,'completedproject.html',{'topbar_con':top_bar})

def ongoingproject(request):
    top_bar=topbar.objects.first()
    return render(request,'ongoingproject.html',{'topbar_con':top_bar})

def contact(request):
    top_bar=topbar.objects.first()
    vendor_section=vendors.objects.all()
    contact_section=ContactUs.objects.first()
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('formsubmit')  # or return render with success message
    else:
        form = ServiceRequestForm()
    return render(request,'contact.html',{'form': form,'topbar_con':top_bar,'vendor_con':vendor_section,'contact_con':contact_section})

def success(request):
    return render(request,'success.html')
# def blog(request):
#     return render(request,'index.html')



# def detail(request):
#     return render(request,'index.html')


    # def feature(request):
    # return render(request,'service.html')

# def team(request):
#     return render(request,'index.html')

# def testimonial(request):
#     return render(request,'index.html')

# def quote(request):
#     return render(request,'index.html')

# def price(request):
#     return render(request,'index.html')




    