from django.urls import path, include
from . import views

app_name = 'games'

# REMOVED: All static game landing pages (now handled by Hugo Static Web App)
# - Games hub, AI learning, cyber security, financial literacy landing pages
# - Constitution, entrepreneurship, and other landing pages
# - These are now served by Hugo for better SEO and performance

urlpatterns = [
    # NO STATIC LANDING PAGES - All handled by Hugo Static Web App
    # Only actual game functionality remains in robotic_buddy, group_learning, cyber_city apps
]