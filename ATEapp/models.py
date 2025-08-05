from django.db import models
from datetime import datetime
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.template.backends import django
from django.utils.text import slugify
import string
import random
from django.conf import settings
# Create your models here.
date_format = '%Y-%m-%d %H:%M:%S'

# Create your models here.
def generate_random_string(N):
    res = ''.join(random.choices(string.ascii_uppercase +
                                 string.digits, k=N))
    return res

def generate_slug(text,modelname):
    new_slug = slugify(text)
    # from home.models import BlogModel

    if modelname.objects.filter(slug=new_slug).first():
        return generate_slug(text + generate_random_string(5),modelname)
    return new_slug




class BaseModel(models.Model):
    RECORD_STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Deleted', 'Deleted'),
    ]
    created_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, blank=True, null=True, related_name='%(class)s_created')
    updated_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, blank=True, null=True, related_name='%(class)s_updated')
    create_date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    update_date = models.DateTimeField(auto_now=True, blank=True, null=True)
    record_status = models.CharField(max_length=20, choices=RECORD_STATUS_CHOICES, default='Active')

    class Meta:
        abstract = True


class UserTypeMaster(BaseModel):
    usertype_id = models.AutoField(primary_key=True)
    usertype_text = models.CharField(max_length=100, blank=False, null=False)
    user_type = models.CharField(max_length=20, blank=False, null=False, unique=True)
    status = models.PositiveSmallIntegerField(default=1, blank=True, null=True)
    

    def __str__(self):
        return self.usertype_text

    def userlist(self):
        return UserMaster.objects.filter(user_type=self.user_type, status='1')

    class Meta:
        db_table = "UserTypeMaster"



class AccessTypeMaster(BaseModel):
    accesstype_id = models.AutoField(primary_key=True)
    accesstype_text = models.CharField(max_length=100, blank=False, null=False)
    access_type = models.CharField(max_length=20, blank=False, null=False, unique=True)
    status = models.PositiveSmallIntegerField(default=1, blank=True, null=True)
    

    def __str__(self):
        return self.accesstype_text

    def userlist(self):
        return UserMaster.objects.filter(access_type=self.access_type, status='1')

    class Meta:
        db_table = "AccessTypeMaster"


class UserMaster(BaseModel):
    user_id = models.ForeignKey(User, on_delete=models.PROTECT,null=True, blank=True)
    first_name = models.CharField(max_length=50, blank=True, null=True)
    last_name = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(unique=True)
    mobile_no = models.CharField(max_length=10, blank=True, null=True)
    status = models.PositiveSmallIntegerField(default=1, blank=True, null=True)
    

    class Meta:
        db_table = 'UserMaster'

    def __str__(self):
        return self.email

class UserMasterDetails(BaseModel):
    Usermasterdetail_id = models.AutoField(primary_key=True)
    usermaster = models.ForeignKey(UserMaster, on_delete=models.PROTECT,blank=True,null=True)
    from_date = models.DateField(auto_now_add=True, blank=True, null=True)
    to_date = models.DateField(default=datetime.strptime('9999-12-31 00:00:00', date_format), blank=True, null=True)
    access_type = models.ForeignKey(to="AccessTypeMaster", to_field="accesstype_id", on_delete=models.PROTECT, null=True)
    user_type = models.ForeignKey(to="UserTypeMaster", to_field="user_type", on_delete=models.PROTECT,null=True)
    image = models.ImageField(upload_to="profile_pics", blank=True, null=True)
    mobile = models.CharField(max_length=300, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    facebook = models.CharField(max_length=300, blank=True, null=True)
    instagram = models.CharField(max_length=300, blank=True, null=True)
    linkedin = models.CharField(max_length=300, blank=True, null=True)
    

    paid_or_free = models.PositiveSmallIntegerField(default=0, blank=True, null=True) #0=Free 1=Paid

    status = models.PositiveSmallIntegerField(default=1, blank=True, null=True)
    
    

    class Meta:
        db_table = 'UserMasterDetails'

    def __str__(self):
        return str(self.usermaster.user_id)
# blogs model start
# class blogs(BaseModel):
#     blogs_topline=models.CharField(max_length=255,blank=True, null=True)
#     blogs_text=models.TextField(blank=True, null=True)
#     Blog_Bnner_img = models.ImageField(upload_to="BP", blank=True, null=True)
#     Blog_Bnner_head = models.CharField(max_length=255,blank=True, null=True)
#     Blog_Bnner_text1= models.CharField(max_length=255,blank=True, null=True)
#     Blog_Bnner_text2= models.CharField(max_length=255,blank=True, null=True)

# class blogs_slider(BaseModel):
#     slider_img=models.ImageField(upload_to="BP", blank=True, null=True)
#     slider_heading1=models.CharField(max_length=255,blank=True, null=True)
#     slider_text1=models.TextField(blank=True, null=True)
#     icon_auratech=models.ImageField(upload_to="BP", blank=True, null=True)
#     slider_heading2=models.CharField(max_length=255,blank=True, null=True)
#     slider_date=models.DateTimeField(auto_now_add=True, blank=True, null=True)
# blogs models end


# contactus models start
class ContactUs(BaseModel):
    ContactUs_id = models.AutoField(primary_key=True)
    ContactUs_Name = models.CharField(max_length=255,blank=True, null=True)
    ContactUs_heading = models.CharField(max_length=255,blank=True, null=True)
    ContactUs_subheading1 = models.CharField(max_length=255,blank=True, null=True)
    ContactUs_Subheading2 = models.CharField(max_length=255,blank=True, null=True)
    ContactUs_description = models.TextField(max_length=255,blank=True, null=True)
    ContactUs_mobile_number_header = models.CharField(max_length=255,blank=True, null=True)
    ContactUs_Mobile_Number = models.TextField(max_length=255,blank=True, null=True)

    # ContactUs_Emailid_header = models.CharField(max_length=255,blank=True, null=True)

    # ContactUs_logo = models.ImageField(upload_to="BP", blank=True, null=True)
    # ContactUs_Address1_head = models.CharField(max_length=255,blank=True, null=True)
    # ContactUs_Address1 = models.TextField(blank=True, null=True)
    # ContactUs_Address2_head = models.CharField(max_length=255,blank=True, null=True)
    # ContactUs_Address2 = models.TextField(blank=True, null=True)
    # ContactUs_EMAIL_ID = models.CharField(max_length=255,blank=True, null=True)
    
    # contactus_Websitehead=models.CharField(max_length=255,blank=True, null=True)
    # contactus_Websitename=models.CharField(max_length=255,blank=True, null=True)
    # ContactUs_Whatsup_Number = models.CharField(max_length=255,blank=True, null=True)
    # Bio = models.TextField(blank=True, null=True)
    # Facebook = models.CharField(max_length=300, blank=True, null=True)
    # Instagram = models.CharField(max_length=300, blank=True, null=True)
    # Linkedin = models.CharField(max_length=300, blank=True, null=True)
    # Youtube = models.CharField(max_length=300, blank=True, null=True)
    # ContactUs_Form_EMAIL = models.CharField(max_length=300, blank=True, null=True)
    # status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    # contactus models end
    
    class Meta:
        db_table = 'ContactUs'

    def __str__(self):
        return str(self.ContactUs_Name)
 

class topbar(BaseModel):
    topbar_address=models.CharField(max_length=255,blank=True, null=True)
    topbar_phoneno=models.TextField(blank=True, null=True)
    topbar_mail=models.CharField(max_length=255,blank=True, null=True)
    topbar_twitter= models.CharField(max_length=255,blank=True, null=True)
    topbar_instagram= models.CharField(max_length=255,blank=True, null=True)
    topbar_linkedin= models.CharField(max_length=255,blank=True, null=True)
    topbar_facebook= models.CharField(max_length=255,blank=True, null=True)
    topbar_youtube= models.CharField(max_length=255,blank=True, null=True)
    topbar_logout= models.CharField(max_length=255,blank=True, null=True)

# class nav_bar(BaseModel):
#     name = models.CharField(max_length=100)
#     slug = models.SlugField(unique=True)

#     def __str__(self):
#         return self.name
    



class Slider(BaseModel):
    Slider_id = models.AutoField(primary_key=True)
    Slider_topline = models.CharField(max_length=255,blank=True, null=True)
    Slider_maintext = models.CharField(max_length=255,blank=True, null=True)
    Slider_lastline = models.TextField(blank=True, null=True)
    Slider_image1 = models.ImageField(upload_to="Hero_img", blank=True, null=True)
    Slider_image2 = models.ImageField(upload_to="Hero_img", blank=True, null=True)
    Slider_button = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    Slider_button_text = models.CharField(max_length=255,blank=True, null=True)
    Slider_button_link = models.CharField(max_length=255,blank=True, null=True)
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
    class Meta:
        db_table = 'Slider'

    def __str__(self):
        return str(self.Slider_id)+"_"+ str(self.Slider_topline)

# class Slider2(BaseModel):
#     carousel_image= models.ImageField(upload_to="AboutUs", blank=True, null=True)

# about models start
class AboutUs(BaseModel):
    AboutUs_id = models.AutoField(primary_key=True)
    AboutUs_Top_Line = models.CharField(max_length=255,blank=True, null=True)
    AboutUs_Home_Description = models.TextField(blank=True, null=True)
    AboutUs_para = models.TextField(blank=True, null=True)
    AboutUs_Description = models.TextField(blank=True, null=True)

    AboutUs_Home_Image1 = models.ImageField(upload_to="AboutUs", blank=True, null=True)
    AboutUs_Home_Image2 = models.ImageField(upload_to="AboutUs", blank=True, null=True)
    AboutUs_Home_Image3 = models.ImageField(upload_to="AboutUs", blank=True, null=True)

    AboutUs_point1=models.TextField(blank=True, null=True)
    AboutUs_point2=models.TextField(blank=True, null=True)
    AboutUs_point3=models.TextField(blank=True, null=True)
    AboutUs_point4=models.TextField(blank=True, null=True)
    AboutUs_phonenohead=models.CharField(max_length=255, blank=True, null=True)
    AboutUs_phoneno=models.IntegerField(blank=True, null=True)
    AboutUs_More_Button = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    AboutUs_More_Button_text = models.CharField(max_length=255,blank=True, null=True)
    AboutUs_More_Button_link = models.CharField(max_length=255,blank=True, null=True)
    AboutUs_Satisfied_Clients_Number = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    AboutUs_Years_Experience_Number = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    AboutUs_Associate_Brands_Number = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
    Sider_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    class Meta:
        db_table = 'AboutUs'

    def __str__(self):
        return str(self.AboutUs_Top_Line)
    
class about_heading(BaseModel):
    about_mission_topline=models.CharField(max_length=255,blank=True, null=True)
    about_mission_text=models.CharField(max_length=255,blank=True, null=True)
    about_mission_remarks=models.CharField(max_length=255,blank=True, null=True)
    # about models end

class Home(BaseModel):
    # features_topline=models.CharField(max_length=255,blank=True, null=True)
    # feature_heading=models.CharField(max_length=255,blank=True, null=True)
    services_topline=models.CharField(max_length=255,blank=True, null=True)
    services_heading=models.CharField(max_length=255,blank=True, null=True)
    consultation=models.CharField(max_length=255,blank=True, null=True)
    consultation_para=models.TextField(blank=True, null=True)
    consultation_phoneno=models.TextField(blank=True, null=True)
    ongoingprojects_topline=models.CharField(max_length=255,blank=True, null=True)
    ongoingprojects_heading=models.CharField(max_length=255,blank=True, null=True)
    completedprojects_topline=models.CharField(max_length=255,blank=True, null=True)
    completedprojects_heading=models.CharField(max_length=255,blank=True, null=True)
    engagementmodels_topline=models.CharField(max_length=255,blank=True, null=True)
    engagementmodels_heading=models.CharField(max_length=255,blank=True, null=True)
    testimonial_topline=models.CharField(max_length=255,blank=True, null=True)
    testimonial_heading=models.CharField(max_length=255,blank=True, null=True)
    team_topline=models.CharField(max_length=255,blank=True, null=True)
    team_heading=models.CharField(max_length=255,blank=True, null=True)
    FAQ_topline=models.CharField(max_length=255,blank=True, null=True)
    FAQ_heading=models.CharField(max_length=255,blank=True, null=True)
    

 # features model start
class feature(BaseModel):
        feature_topline=models.CharField(max_length=255,blank=True, null=True)
        feature_heading=models.TextField(blank=True, null=True)
        feature_img= models.ImageField(upload_to="feature", blank=True, null=True)
        feature_point1=models.TextField(blank=True, null=True)
        feature_text1=models.TextField(blank=True, null=True)
        feature_point2=models.TextField(blank=True, null=True)
        feature_text2=models.TextField(blank=True, null=True)
        feature_point3=models.TextField(blank=True, null=True)
        feature_text3=models.TextField(blank=True, null=True)
        feature_point4=models.TextField(blank=True, null=True)
        feature_text4=models.TextField(blank=True, null=True)

        def __str__(self):
            return str(self.feature_topline)

class engagementmodels(BaseModel):
    heading=models.CharField(max_length=255,blank=True, null=True)
    subheading=models.CharField(max_length=255,blank=True, null=True)
    point1=models.TextField(blank=True, null=True)
    point2=models.TextField(blank=True, null=True)
    point3=models.TextField(blank=True, null=True)
    point4=models.TextField(blank=True, null=True)
    button_text=models.CharField(max_length=255,blank=True, null=True)
    def __str__(self):
        return str(self.heading)

       
# class feature_cards(BaseModel):
#         icon_card=models.CharField(max_length=255,blank=True, null=True)
#         cards_head=models.CharField(max_length=255,blank=True, null=True)
#         cards_text=models.TextField(blank=True, null=True)
#         cards_button=models.TextField(blank=True, null=True)
# feature models end

# carrers models start
# class carrers_content(BaseModel):
#     carrer_top=models.CharField(max_length=255,blank=True, null=True)
#     carrer_head1=models.CharField(max_length=255,blank=True, null=True)
#     carrer_text=models.TextField(blank=True, null=True)

# class carrer_section2(BaseModel):
#     heading1 = models.CharField(max_length=255,blank=True, null=True)
#     content1 = models.TextField(blank=True, null=True)
#     heading2 = models.CharField(max_length=255,blank=True, null=True)
#     content2 = models.TextField(blank=True, null=True)
#     heading3 = models.CharField(max_length=255,blank=True, null=True)
#     content3 = models.TextField(blank=True, null=True)
#     heading4 = models.CharField(max_length=255,blank=True, null=True)
#     content4 = models.TextField(blank=True, null=True)
#     heading5 = models.CharField(max_length=255,blank=True, null=True)
#     content5 = models.TextField(blank=True, null=True)
#     heading6 = models.CharField(max_length=255,blank=True, null=True)
#     content6 = models.TextField(blank=True, null=True)
#     carrer_img=models.ImageField(upload_to="carrer", blank=True, null=True)   
# class carrer_image(BaseModel):
#     carrer_img=models.ImageField(upload_to="carrer", blank=True, null=True)

# carrers model end

# project models start
# class currentproject(BaseModel):
#     currentproject_top=models.TextField(blank=True, null=True)
#     currentproject_head=models.CharField(max_length=255,blank=True, null=True)
      
# class currentproject_cards(BaseModel):
#     currentproject_image=models.ImageField(upload_to="cp", blank=True, null=True)
#     currentproject_address=models.CharField(max_length=255,blank=True, null=True)
#     currentproject_city=models.CharField(max_length=255,blank=True, null=True)
#     currentproject_button=models.CharField(max_length=255,blank=True, null=True)
      

# class ourteam_section1(BaseModel):
#     ourteam_top=models.CharField(max_length=255,blank=True, null=True)
#     ourteam_heading=models.CharField(max_length=255,blank=True, null=True)
#     ourteam_text=models.TextField(blank=True, null=True)
# our team models
class vendors(BaseModel):
    vendors_img=models.ImageField(upload_to="Vendors", blank=True, null=True)
    vendors_remarks=models.CharField(max_length=255,blank=True, null=True)


    def __str__(self):
        return str(self.vendors_img)
    
class facts(BaseModel):
    facts_name=models.CharField(max_length=255,blank=True, null=True)
    facts_counts=models.TextField(max_length=255,blank=True, null=True)
    facts_remarks=models.CharField(max_length=255,blank=True, null=True)
    

    def __str__(self):
        return str(self.facts_name)
    

class Team(BaseModel):
    Team_id = models.AutoField(primary_key=True)
    Team_Name = models.CharField(max_length=255,blank=True, null=True)
    Team_Designation = models.CharField(max_length=255,blank=True, null=True)
    Team_Description = models.TextField(blank=True, null=True)

    Team_Image = models.ImageField(upload_to="Team", blank=True, null=True)
    Mobile_Number = models.CharField(max_length=300, blank=True, null=True)
    Bio = models.TextField(blank=True, null=True)
    Facebook = models.CharField(max_length=300, blank=True, null=True)
    twitter=models.CharField(max_length=300, blank=True, null=True)
    Instagram = models.CharField(max_length=300, blank=True, null=True)
    Linkedin = models.CharField(max_length=300, blank=True, null=True)
    
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
    Sider_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    class Meta:
        db_table = 'Team'

    def __str__(self):
        return str(self.Team_Name)
# class ourteam_section2(BaseModel):
#     ourteam_img=models.ImageField(upload_to="cp", blank=True, null=True)
#     team_name=models.CharField(max_length=255,blank=True, null=True)
#     team_profession=models.CharField(max_length=255,blank=True, null=True)
#     icon1=models.TextField(blank=True, null=True)
#     icon2=models.TextField(blank=True, null=True)
#     icon3=models.TextField(blank=True, null=True)
#     icon4=models.TextField(blank=True, null=True)

# class completedproject_section1(BaseModel):
#     completedproject_top=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_text=models.TextField(blank=True, null=True)

# class completedproject_section2(BaseModel):
#     completedproject_head1=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_img1=models.ImageField(upload_to="cp", blank=True, null=True)
#     completedproject_imghead1=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_text1=models.TextField(blank=True, null=True)
#     completedproject_button1=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_head2=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_img2=models.ImageField(upload_to="cp", blank=True, null=True)
#     completedproject_imghead2=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_text2=models.TextField(blank=True, null=True)
#     completedproject_button2=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_head3=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_img3=models.ImageField(upload_to="cp", blank=True, null=True)
#     completedproject_imghead3=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_text3=models.TextField(blank=True, null=True)
#     completedproject_button3=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_head4=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_img4=models.ImageField(upload_to="cp", blank=True, null=True)
#     completedproject_imghead4=models.CharField(max_length=255,blank=True, null=True)
#     completedproject_text4=models.TextField(blank=True, null=True)
#     completedproject_button4=models.CharField(max_length=255,blank=True, null=True)
 # project models end

class Client(BaseModel):
    Client_id = models.AutoField(primary_key=True)
    Client_Top_Line = models.CharField(max_length=255,blank=True, null=True)
    Client_Description = models.TextField(blank=True, null=True)

    Client_Image = models.ImageField(upload_to="Clients", blank=True, null=True)
    
    
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
    Sider_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    class Meta:
        db_table = 'Client'

    def __str__(self):
        return str(self.Client_Top_Line)


# class Product(BaseModel):
#     Product_id = models.AutoField(primary_key=True)
#     Product_Top_Line = models.CharField(max_length=255,blank=True, null=True)
#     Product_Home_Description = models.CharField(max_length=255,blank=True, null=True)
#     Product_Description = models.TextField(blank=True, null=True)
#     Product_Slug=models.SlugField(max_length = 250, null = False, blank = False, unique=True)
#     Product_Image = models.ImageField(upload_to="Products", blank=True, null=True)
    
    
#     status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
#     Sider_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
#     class Meta:
#         db_table = 'Product'

#     def __str__(self):
#         return str(self.Product_Top_Line)

# service model

# class service_section1(BaseModel):
#     service_top=models.CharField(max_length=255,blank=True, null=True)
#     service_head=models.CharField(max_length=255,blank=True, null=True)

class Service(BaseModel):
    service_id = models.AutoField(primary_key=True)
    service_card_Top_Line = models.CharField(max_length=255,blank=True, null=True)
    service_card_Description = models.TextField(blank=True, null=True)
    # Slug=models.SlugField(max_length = 250, null = False, blank = False, unique=True)    
    Description = models.TextField(blank=True, null=True)    
    Image = models.ImageField(upload_to="Solutions", blank=True, null=True) 
    service_button= models.TextField(blank=True, null=True)    
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)   
    Sider_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    class Meta:
        db_table = 'Service'

    def __str__(self):
        return str(self.service_card_Top_Line)
    
class OngoingProject(BaseModel):
    OngoingProject_projectimage= models.ImageField(upload_to="op", blank=True, null=True) 
    OngoingProject_projectname=models.CharField(max_length=255,blank=True, null=True)
    OngoingProject_address=models.CharField(max_length=255,blank=True, null=True)
    OngoingProject_key1=models.CharField(max_length=255,blank=True, null=True)
    OngoingProject_key2=models.CharField(max_length=255,blank=True, null=True)
    OngoingProject_key3=models.CharField(max_length=255,blank=True, null=True)
    OngoingProject_key4=models.CharField(max_length=255,blank=True, null=True)

    def __str__(self):
        return str(self.OngoingProject_projectname)
    
class CompletedProject(BaseModel):
    CompletedProject_projectimage= models.ImageField(upload_to="cp", blank=True, null=True) 
    CompletedProject_projectname=models.CharField(max_length=255,blank=True, null=True)
    CompletedProject_address=models.CharField(max_length=255,blank=True, null=True)
    CompletedProject_key1=models.CharField(max_length=255,blank=True, null=True)
    CompletedProject_key2=models.CharField(max_length=255,blank=True, null=True)
    CompletedProject_key3=models.CharField(max_length=255,blank=True, null=True)

    def __str__(self):
        return str(self.CompletedProject_projectname)
    
class About_mission(BaseModel):
    About_mission_heading=models.CharField(max_length=255,blank=True, null=True)
    About_mission_para=models.TextField(blank=True, null=True)    
    About_mission_remarks=models.TextField(blank=True, null=True)  


# class Team(BaseModel):
#     Team_id = models.AutoField(primary_key=True)
#     Team_Name = models.CharField(max_length=255,blank=True, null=True)
#     Team_Designation = models.CharField(max_length=255,blank=True, null=True)
#     Team_Description = models.TextField(blank=True, null=True)

#     Team_Image = models.ImageField(upload_to="Team", blank=True, null=True)
#     Mobile_Number = models.CharField(max_length=300, blank=True, null=True)
#     Bio = models.TextField(blank=True, null=True)
#     Facebook = models.CharField(max_length=300, blank=True, null=True)
#     Instagram = models.CharField(max_length=300, blank=True, null=True)
#     Linkedin = models.CharField(max_length=300, blank=True, null=True)
    
#     status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
#     Sider_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
#     class Meta:
#         db_table = 'Team'

#     def __str__(self):
#         return str(self.Team_Name)

class VisiterLog(BaseModel):
    Visiter_Log_id  = models.AutoField(primary_key=True)
    Visiter_Latitude= models.CharField(max_length=255,blank=True, null=True)
    Visiter_Longitude= models.CharField(max_length=255,blank=True, null=True)
    Visiter_Date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    Visiter_Device=models.TextField(blank=True, null=True)
    Visiter_Device_ID=models.TextField(blank=True, null=True)
    Visiter_IP=models.TextField(blank=True, null=True)
    Visiter_Page=models.TextField(blank=True, null=True)
    Visiter_OS=models.TextField(blank=True, null=True)

    
    
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    

    class Meta:
        db_table = 'Visiter_Log'

    def __str__(self):
        return str(self.Visiter_Log_id)



class ContactUs_Form(BaseModel):
    ContectUs_Submit_id  = models.AutoField(primary_key=True)
    ContectUs_Submit_Latitude= models.CharField(max_length=255,blank=True, null=True)
    ContectUs_Submit_Longitude= models.CharField(max_length=255,blank=True, null=True)
    ContectUs_Submit_Date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    ContectUs_Submit_Device=models.TextField(blank=True, null=True)
    ContectUs_Submit_Device_ID=models.TextField(blank=True, null=True)
    ContectUs_Submit_IP=models.TextField(blank=True, null=True)
    ContectUs_Submit_Page=models.TextField(blank=True, null=True)
    ContectUs_Submit_OS=models.TextField(blank=True, null=True)
    ContactUs_title=models.CharField(max_length=255,blank=True, null=True)
    ContectUs_para=models.TextField(blank=True, null=True)
    ContectUs_name=models.TextField(blank=True, null=True)
    ContectUs_email=models.TextField(blank=True, null=True)
    ContectUs_project=models.TextField(blank=True, null=True)
    ContectUs_number= models.CharField(max_length=255,blank=True, null=True)
    ContectUs_cono=models.TextField(blank=True, null=True)
    ContectUs_subject=models.TextField(blank=True, null=True)
    ContectUs_message=models.TextField(blank=True, null=True)
    ContactUs_button=models.CharField(max_length=255,blank=True, null=True)


    
    
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    

    class Meta:
        db_table = 'ContectUs_Submit'

    def __str__(self):
        return str(self.ContectUs_Submit_id)


    
class FAQ(BaseModel):
    Qus = models.TextField(unique=True)
    Ans = models.TextField()
    Qus_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
    class Meta:
        db_table = 'FAQ'

    def __str__(self):
        return str(self.Qus)
    
class FAQ_gallery(BaseModel):
    FAQ_image=models.ImageField(upload_to="faq", blank=True, null=True)
    FAQ_remarks=models.CharField(max_length=255,blank=True, null=True)


    
# class testimonialbrand_section1(BaseModel):
#     testimonialbrand_top=models.CharField(max_length=255,blank=False, null=False)
#     testimonialbrand_head=models.CharField(max_length=255,blank=False, null=False)

# class testimonialbrand_section2(BaseModel):
#     testimonialbrand_image=models.ImageField(upload_to="Testimonial_pics", blank=True, null=True)


# class Testimonial_section1(BaseModel):
#     Testimonial_top=models.CharField(max_length=255,blank=False, null=False)
#     Testimonial_head=models.CharField(max_length=255,blank=False, null=False)
#     Testimonial_text=models.TextField(blank=True, null=True)

class Testimonial(BaseModel):
    Testimonial_id = models.AutoField(primary_key=True)
    Testimonial_author = models.CharField(max_length=255,blank=False, null=False)
    Testimonial_subtext = models.CharField(max_length=255,blank=True, null=True)
    Testimonial_quote = models.TextField(blank=True, null=True)
    Testimonial_image = models.ImageField(upload_to="Testimonial_pics", blank=True, null=True)
    Testimonial_profession = models.CharField(max_length=255,blank=True, null=True)
    status = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    
    Testimonial_srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    class Meta:
        db_table = 'Testimonial'

    def __str__(self):
        return str(self.Testimonial_id)+"_"+self.Testimonial_author




class GalleryMaster(BaseModel):
    GalleryMaster_ID = models.AutoField(primary_key=True)
    GalleryName = models.CharField(max_length=255,)
    GalleryDescription = models.TextField(max_length=4000,)
    Gallery_Img = models.FileField(upload_to="Gallery",blank=True,null=True)   
    srno = models.PositiveSmallIntegerField(default=0, blank=True, null=True)
    status = models.PositiveSmallIntegerField(default=1, blank=True, null=True)
    
    
    
   
    class Meta:
        db_table = 'GalleryMaster'
    def __str__(self):
        return str(self.GalleryName)
    
class Submit_form(BaseModel):
    SERVICE_CHOICES = [
        ('Plumbing Systems', 'Plumbing Systems'),
        ('Fire Fighting Solutions', 'Fire Fighting Solutions'),
        ('Fire Alarm Systems', 'Fire Alarm Systems'),
        ('HVAC Solutions', 'HVAC Solutions'),
        ('Electrical Installations', 'Electrical Installations'),
        ('Civil Turnkey Projects', 'Civil Turnkey Projects'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.service}"


# class footer(BaseModel):
#     icon_name=models.CharField(max_length=255,blank=True, null=True)
#     icon_text=models.TextField(blank=True, null=True)
#     footer_signup_button=models.CharField(max_length=255,blank=True, null=True)
#     Footer_heading=models.CharField(max_length=255,blank=True, null=True)
#     footer_address=models.TextField(blank=True, null=True)
#     footer_mail=models.TextField(blank=True, null=True)
#     footer_mobile=models.TextField(blank=True, null=True)
#     footer_Quicklinks= models.CharField(max_length=255,blank=True, null=True)
#     Quicklinks_point1=models.CharField(max_length=255,blank=True, null=True)
#     Quicklinks_point2=models.CharField(max_length=255,blank=True, null=True)
#     Quicklinks_point3=models.CharField(max_length=255,blank=True, null=True)
#     Quicklinks_point4=models.CharField(max_length=255,blank=True, null=True)
#     footer_Popularlinks= models.CharField(max_length=255,blank=True, null=True)
#     Popularlinks_point1=models.CharField(max_length=255,blank=True, null=True)
#     Popularlinks_point2=models.CharField(max_length=255,blank=True, null=True)
#     Popularlinks_point3=models.CharField(max_length=255,blank=True, null=True)
    
    





# Create your models here.
