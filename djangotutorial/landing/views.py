from django.views.generic import TemplateView

class HomePageView(TemplateView):
    """Renders the home page"""
    template_name = "landing/home.html"
