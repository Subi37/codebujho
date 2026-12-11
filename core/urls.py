from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.decorators.cache import cache_page
from tutorials.sitemaps import StaticPageSitemap, TopicSitemap
from tutorials.views import ads_txt, robots_txt

sitemaps = {
    'topics': TopicSitemap,
    'static': StaticPageSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', cache_page(60 * 15)(sitemap), {'sitemaps': sitemaps, 'template_name': 'tutorials/sitemap.xml'}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', robots_txt, name='robots_txt'),
    path('ads.txt', ads_txt, name='ads_txt'),
    path('', include('tutorials.urls')),
]
