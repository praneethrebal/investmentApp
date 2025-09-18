from decimal import Decimal
import random
from django.contrib import messages
from django.shortcuts import redirect, render,get_object_or_404
from .models import EnquiryForm, SubmitForm,InvestmentDetail,SKGroupSummary
from django.contrib.auth.models import User
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required,user_passes_test
from django.contrib.auth.hashers import make_password


# Create your views here.

def login_view(req):
    if req.method=='POST':
        username=req.POST.get("username")
        password=req.POST.get("password")
        user=authenticate(req,username=username,password=password)
        if user is not None:
            login(req,user)
            if user.is_staff:
                return redirect('admin_dashboard')   
            else:
                return redirect('dashbord')
        else:
            messages.error(req,"Invalid username or password")
    return render(req,'login.html')



def register_view(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")
        # check password match
        if password != confirm:
            messages.error(request, "Passwords do not match")
            return render(request, "register.html")
        # check if username/email already exists
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered")
            return render(request, "register.html")
        # create user
        user = User.objects.create_user(
            username=email,  # using email as username
            email=email,
            password=password,
            first_name=fullname
        )
        user.save()
        messages.success(request, "Account created successfully! Please login.")
        return redirect("login")  # redirect to login page after registration
    return render(request, "register.html")


def home(req):
    return render(req,'index.html')

@login_required
def a_page(request):
    return render(request, "a.html") 


@login_required
def submit_form_view(request):
    if request.method == "POST":
        full_name = request.POST.get('name', '').strip()
        city = request.POST.get('city', '').strip()
        state = request.POST.get('state', '').strip()
        mobile_no = request.POST.get('mobile', '').strip()
        whatsApp_no = request.POST.get('whatsapp', '').strip()
        adhar_no = request.POST.get('adhar', '').strip()
        Bank_account_no = request.POST.get('bankAccount', '').strip()
        pan_no = request.POST.get('pan', '').strip()
        investment_raw = request.POST.get('investment', '').strip()
        try:
            investment = int(investment_raw)
        except (ValueError, TypeError):
            return render(request, 'a.html', {
                'error': 'Please enter a valid numeric investment amount.',
                'formdata': request.POST
            })
        form_entry = SubmitForm.objects.create(
            user=request.user,
            full_name=full_name,
            city=city,
            state=state,
            mobile_no=mobile_no,
            whatsApp_no=whatsApp_no,
            Bank_account_no=Bank_account_no,
            adhar_no=adhar_no,
            pan_no=pan_no,
            investment=investment
        )
        return render(request, 'index.html')
    return render(request, 'a.html')



def adout(request):
    if request.method == "POST":
        name = request.POST.get("name")
        mobile = request.POST.get("mobile")
        altMobile = request.POST.get("altMobile")
        requirement = request.POST.get("requirement")
        enquiry = EnquiryForm.objects.create(
            name=name,
            mobile=mobile,
            altMobile=altMobile,
            Requirement=requirement
        )
        return render(request, "success.html", {"name": name})
    return render(request, "servicesform.html")

# @login_required
# def user_investments_view(req):
#     # Total investment by all users
#     total_investment = SubmitForm.objects.filter(
#         Investment_accpected=True
#     ).aggregate(total=Sum('investment'))['total'] or 0

#     # Total investment by logged-in user
#     my_investment = SubmitForm.objects.filter(
#         user=req.user,
#         Investment_accpected=True
#     ).aggregate(total=Sum('investment'))['total'] or 0

#     # Other investors' investment
#     others_investment = total_investment - my_investment

#     # List of all investments by logged-in user
#     my_investments = SubmitForm.objects.filter(
#         user=req.user,
#         Investment_accpected=True
#     ).order_by("-created_at")
    
#     companies = ["Real State"]
#     detailed_investments = []

#     for _ in range(1):  # generate 5 random rows
#         invested_in = random.choice(companies)
#         investment = random.randint(5000, 50000)  # ₹5k – ₹50k
#         invested_date = timezone.now().date() - timedelta(days=random.randint(10, 100))
#         returns = investment + random.randint(1000, 10000)
#         profits = returns - investment
#         returns_date = invested_date + timedelta(days=random.randint(30, 120))

#         detailed_investments.append({
#             "invested_in": invested_in,
#             "investment": investment,
#             "invested_date": invested_date,
#             "returns": returns,
#             "profits": profits,
#             "returns_date": returns_date,
#         })
        
#     total_investments_sk = 2000000
#     total_returns =350000000 
#     total_profits = 1500000

#     current_running = 30000000

#     available_investment = 20000000
    
#     total_investors=SubmitForm.objects.count()
#     context = {
#         "total_investment": total_investment,
#         "my_investment": my_investment,
#         "others_investment": others_investment,
#         "my_investments": my_investments,
#         "total_investors": total_investors,
#          "detailed_investments": detailed_investments,
#          "total_investments_sk": total_investments_sk,
#         "total_returns": total_returns,
#         "total_profits": total_profits,
#         "current_running": current_running,
#         "available_investment": available_investment,
#     }
    
#     return render(req, "dashboard.html", context)

@login_required
def user_investments_view(req):
    # Total investment by all users
    total_investment = SubmitForm.objects.filter(
        Investment_accpected=True
    ).aggregate(total=Sum('investment'))['total'] or 0

    # Total investment by logged-in user
    my_investment = SubmitForm.objects.filter(
        user=req.user,
        Investment_accpected=True
    ).aggregate(total=Sum('investment'))['total'] or 0

    # Other investors' investment
    others_investment = total_investment - my_investment

    # List of all investments by logged-in user
    my_investments = SubmitForm.objects.filter(
        user=req.user,
        Investment_accpected=True
    ).order_by("-created_at")
    
    # Demo investment details (fake rows just for UI)
    # companies = ["Real Estate"]
    # detailed_investments = []
    # for _ in range(1):
    #     invested_in = random.choice(companies)
    #     investment = random.randint(5000, 50000)
    #     invested_date = timezone.now().date() - timedelta(days=random.randint(10, 100))
    #     returns = investment + random.randint(1000, 10000)
    #     profits = returns - investment
    #     returns_date = invested_date + timedelta(days=random.randint(30, 120))

    #     detailed_investments.append({
    #         "invested_in": invested_in,
    #         "investment": investment,
    #         "invested_date": invested_date,
    #         "returns": returns,
    #         "profits": profits,
    #         "returns_date": returns_date,
    #     })
        
    # # 🔹 Hardcoded SK group values
    # total_investments_sk = 2000000
    # total_returns = 350000000 
    # total_profits = 1500000
    # current_running = 30000000
    # available_investment = 20000000
    detailed_investments = InvestmentDetail.objects.all()
    sk_summary = SKGroupSummary.objects.last()
    total_investments_sk = sk_summary.total_investments if sk_summary else 0
    total_returns = sk_summary.total_returns if sk_summary else 0
    total_profits = sk_summary.total_profits if sk_summary else 0
    current_running = sk_summary.current_running if sk_summary else 0
    available_investment = sk_summary.available_investment if sk_summary else 0

    # Total investors
    total_investors = SubmitForm.objects.count()

    # ✅ My investment % in total pool
    my_investment_percent = (
    (Decimal(my_investment) / Decimal(total_investment) * 100)
    if total_investment > 0 else Decimal(0)
)
    # my_investment_percent = (my_investment / total_investment * 100) if total_investment > 0 else 0

    # ✅ My profit share = my % of half of SK group investment
    # half_sk = total_investments_sk / 2
    half_sk = Decimal(total_investments_sk) / Decimal(2)
    my_profit = (
        (Decimal(my_investment) / Decimal(total_investment) * half_sk)
        if total_investment > 0 else Decimal(0)
    )
    # my_profit = (my_investment / total_investment * half_sk) if total_investment > 0 else 0

    context = {
        "total_investment": total_investment,
        "my_investment": my_investment,
        "others_investment": others_investment,
        "my_investments": my_investments,
        "total_investors": total_investors,
        "detailed_investments": detailed_investments,
        "total_investments_sk": total_investments_sk,
        "total_returns": total_returns,
        "total_profits": total_profits,
        "current_running": current_running,
        "available_investment": available_investment,

        # New calculations
        "my_investment_percent": round(my_investment_percent, 2),
        "my_profit": round(my_profit, 2),
    }
    
    return render(req, "dashboard.html", context)



def success(request):
    return render(request, 'success.html')

def logout_view(request):
    logout(request)
    return redirect('home')

# admin access
# Only staff users can access
def staff_required(user):
    return user.is_staff

@user_passes_test(staff_required)
def admin_dashboard(request):
    # Approve action
    approve_id = request.GET.get('approve_id')
    if approve_id:
        obj = get_object_or_404(SubmitForm, id=approve_id)
        obj.Investment_accpected = True
        obj.save()
        return redirect('admin_dashboard')  # redirect to same page

    all_submissions = SubmitForm.objects.all().order_by('-created_at')
    approved_submissions = SubmitForm.objects.filter(Investment_accpected=True).order_by('-created_at')
    pending_submissions = SubmitForm.objects.filter(Investment_accpected=False).order_by('-created_at')

    context = {
        'all_submissions': all_submissions,
        'approved_submissions': approved_submissions,
        'pending_submissions': pending_submissions,
    }
    return render(request, 'admin_dashboard.html', context)



def forgot_password_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        try:
            user = User.objects.get(username=email)  # assuming username is email
            return redirect("reset_password", username=user.username)
        except User.DoesNotExist:
            messages.error(request, "No account found with this email.")
            return redirect("forgot_password")

    return render(request, "forgetpassword.html")
def reset_password_view(request, username):
    user = get_object_or_404(User, username=username)

    if request.method == "POST":
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect("reset_password", username=username)

        if len(password1) < 6:
            messages.error(request, "Password must be at least 6 characters.")
            return redirect("reset_password", username=username)

        # ✅ Update password securely
        user.password = make_password(password1)
        user.save()

        messages.success(request, "Password updated successfully! Please login.")
        return redirect("login")

    return render(request, "reset_password.html", {"username": username})
        


def adout_page(req):
	return render(req,"aboutt.html")
def contact_page(req):
	return render(req,"contact.html")

    