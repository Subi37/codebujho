from django.conf import settings
from django.db.models import Prefetch
from .models import Language, Module, Topic


SYLLABUS_FILTER_OPTIONS = [
    ("All", "All Syllabi"),
    ("MAKAUT 1st/2nd Sem", "MAKAUT 1st/2nd Sem"),
    ("B.Sc CS", "B.Sc CS"),
    ("Diploma", "Diploma"),
]


def syllabus_navigation(request):
    """Provide active language, syllabus filter, collapsible modules, and Common Errors Decoder topics."""
    languages = list(Language.objects.order_by('order', 'id'))

    requested_lang = request.GET.get('lang', '').strip().lower()
    active_lang_slug = requested_lang if requested_lang in ('c', 'cpp', 'dsa') else None

    # If on a topic detail page, match the topic's own language so the sidebar highlights it
    if not active_lang_slug and request.resolver_match and request.resolver_match.url_name == 'topic_detail':
        topic_slug = request.resolver_match.kwargs.get('slug')
        if topic_slug:
            lang_slug = (
                Topic.objects.filter(slug=topic_slug)
                .values_list('module__language__slug', flat=True)
                .first()
            )
            if lang_slug:
                active_lang_slug = lang_slug

    if not active_lang_slug:
        active_lang_slug = request.session.get('active_lang', 'c')

    active_language = next((lg for lg in languages if lg.slug == active_lang_slug), None)
    if not active_language and languages:
        active_language = languages[0]
        active_lang_slug = active_language.slug

    active_tag = request.GET.get('tag', '').strip()
    if active_tag.lower() == 'all':
        active_tag = ''

    regular_topics_qs = (
        Topic.objects.exclude(content_type=Topic.ContentType.ERROR_DECODER)
        .order_by('order', 'id')
        .only('id', 'module_id', 'title', 'slug', 'content_type', 'order', 'is_premium')
    )

    modules_qs = Module.objects.none()
    error_topics = Topic.objects.none()

    if active_language:
        modules_qs = (
            Module.objects.filter(language=active_language)
            .exclude(slug__icontains='common-errors')
            .prefetch_related(Prefetch('topics', queryset=regular_topics_qs))
            .order_by('order', 'id')
        )
        if active_tag:
            modules_qs = modules_qs.filter(university_tags__icontains=active_tag)

        error_topics = (
            Topic.objects.filter(
                module__language=active_language,
                content_type=Topic.ContentType.ERROR_DECODER,
            )
            .select_related('module')
            .order_by('order', 'id')
        )

    return {
        'all_languages': languages,
        'active_language': active_language,
        'active_lang_slug': active_lang_slug,
        'syllabus_filter_options': SYLLABUS_FILTER_OPTIONS,
        'active_syllabus_tag': active_tag or 'All',
        'sidebar_modules': modules_qs,
        'sidebar_error_topics': error_topics,
        'total_topics_count': Topic.objects.count(),
        'ENABLE_ADS': settings.ENABLE_ADS,
    }
