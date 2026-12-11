from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Topic


class TopicSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.9

    def items(self):
        return Topic.objects.select_related('module', 'module__language').order_by(
            'module__language__order', 'module__order', 'order'
        )

    def lastmod(self, obj):
        return obj.updated_at


class StaticPageSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        return [
            'tutorials:home',
            'tutorials:placement_sheet',
            'tutorials:about',
            'tutorials:contact',
            'tutorials:privacy_policy',
            'tutorials:disclaimer',
            'tutorials:terms',
        ]

    def location(self, item):
        return reverse(item)
