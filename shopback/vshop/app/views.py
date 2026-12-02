from pathlib import Path

import yaml
from django.http import Http404
from django.shortcuts import render


BASE_DIR = Path(__file__).resolve().parent.parent
NAVIGATION_FILE = BASE_DIR / "data" / "navigation.yaml"


def load_navigation():
    try:
        with NAVIGATION_FILE.open("r", encoding="utf-8") as navigation_file:
            navigation = yaml.safe_load(navigation_file)
    except (OSError, yaml.YAMLError):
        return {"menu": [], "categories": []}
    return navigation if isinstance(navigation, dict) else {"menu": [], "categories": []}
# 1
def home(request):
    navigation = load_navigation()
    return render(request, "pages/index.html", {
        "menu": navigation.get("menu", []),
        "categories": navigation.get("categories", []),
    })

# 2
def about(request):
    return render(request, "pages/about.html")
# درباره ما

# 3
def product_list(request):
    return render (request,'pages/product_list.html')
# محصولات پرفروش

# 4
def contanct_use (request):
    return render (request ,"pages/contanct_use.html")
# تماس با ما

# 5
def supermarket(request):
    return render (request,"pages/supermarket.html")
# اخبار

# 6
def login(request):
    return render (request,"pages/login.html")
# ورود کاربر

# 7
def profile(request):
    prof = [
            {
                "title":"سفارشات",
                "url":"/orders/",
            },
            {
                "title":"کامنت ها",
                "url":"/comments/",
            },
            {
                "title":"علاقه مندی ها",
                "url":"/favorites/",
            },
            {
                "title":"آدرس های من",
                "url":"/addresses/",
            },
            {
                "title":"پنل کاربری",
                "url":"/user/",
            },
            {
                "title":"خروج از حساب کاربری",
                "url":"/logout/",
            },

    ]


    return render (request,"pages/profile.html",{"menu":prof})
# پس از ورود کاربر

# 8
def orders(request):
    return render (request ,"pages/orders.html")
# سفارشات

# 9
def comments(request):
    return render (request ,"pages/comments.html")
# کامنت ها

# 10
def favorites(request):
    return render (request,"pages/favorites.html")
# علاقه مندی ها

# 11
def ticketing_modal(request):
    return render (request ,"pages/ticketing_modal.html")
# پشتیبانی

# 12
def checkout(request):
    return render (request ,"pages/checkout.html")
# سبد خرید

# 13
def categories(request):
    navigation = load_navigation()
    return render(request, "pages/categories.html", {
        "menu": navigation.get("menu", []),
        "categories": navigation.get("categories", []),
    })
# کتگوری ها

# 14
def  digital(request):
    return render (request ,"pages/digital.html")
# کتگوری دیجیتال

# 15
def art_culture(request):
    return render (request ,"pages/art_culture.html")
#  فرهنگی


# 16
def fashion (request):
    return render (request,"pages/fashion.html")
# لباس و پوشاک

# 17
def addresses (request):
    return render (request ,"pages/addresses.html")
# آدرس های من

# 18
def user (request):
    return render (request,"pages/user.html")
# مشخصات کاربر (بخش تغییر مشخصات)

# 19
def logout (request):
    return render (request,"pages/logout.html")
#  خروج از حساب کاربری

# 20
def rules_and_conditions (request):
    return render (request ,"pages/rules_and_conditions.html")
#  قوانین و شرایط استفاده


def category_detail(request, category, subcategory=None):
    navigation = load_navigation()
    category_data = next((item for item in navigation.get("categories", []) if item.get("url", "/").strip("/").split("/")[0] == category), None)
    if category_data is None:
        raise Http404("Category not found")
    if subcategory is not None:
        valid_subcategories = [item.get("url", "/").strip("/").split("/")[-1] for item in category_data.get("children", [])]
        if subcategory not in valid_subcategories:
            raise Http404("Subcategory not found")
    return render(request, "pages/product_list.html", {
        "menu": navigation.get("menu", []),
        "categories": navigation.get("categories", []),
        "selected_category": category,
        "selected_subcategory": subcategory,
    })
