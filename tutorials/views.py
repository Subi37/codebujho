import json
import time
from django.conf import settings
from django.contrib import messages
from django.db.models import Count, Prefetch, Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.cache import cache_page
from django.views.decorators.http import require_POST
from .models import ContactMessage, Language, Module, Topic, TopicRequest


def _safe_json_ld(payload):
    """Serialize a dictionary as safe inline JSON-LD without </script> breakouts."""
    return json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')


def _is_pointer_or_linked_list_topic(topic):
    """Show hex RAM addresses & SVG pointer arrows only for Pointer / Linked List lessons."""
    text = f"{topic.slug} {topic.title} {topic.module.slug}".lower()
    if 'two-pointer' in text:
        return False
    keywords = (
        'pointer',
        'linked-list',
        'linked list',
        'address-of',
        'call-by-reference',
        'unique-ptr',
        'dangling',
        'segmentation-fault',
    )
    return any(k in text for k in keywords)


def _detect_sandbox_mode(slug):
    """Return custom array sandbox algorithm key for sorting/searching topics."""
    if 'bubble-sort' in slug:
        return 'bubble'
    if 'selection-sort' in slug:
        return 'selection'
    if 'insertion-sort' in slug:
        return 'insertion'
    if 'linear-search' in slug:
        return 'linear'
    if 'binary-search' in slug:
        return 'binary'
    return ''


def home(request):
    """Landing page showcasing live RAM X-Ray mini-demo, C/C++/DSA quick-start cards, Big-O table, and syllabus."""
    lang_param = request.GET.get('lang', '').strip().lower()
    if lang_param in ('c', 'cpp', 'dsa'):
        request.session['active_lang'] = lang_param
    active_lang_slug = (
        lang_param if lang_param in ('c', 'cpp', 'dsa') else request.session.get('active_lang', 'c')
    )

    active_language = (
        Language.objects.filter(slug=active_lang_slug).first()
        or Language.objects.order_by('order').first()
    )
    active_tag = request.GET.get('tag', '').strip()
    if active_tag.lower() == 'all':
        active_tag = ''

    regular_topics_qs = Topic.objects.exclude(content_type=Topic.ContentType.ERROR_DECODER).order_by('order', 'id')
    modules = Module.objects.none()
    error_topics = Topic.objects.none()
    first_topic = None

    if active_language:
        modules = (
            Module.objects.filter(language=active_language)
            .exclude(slug__icontains='common-errors')
            .prefetch_related(Prefetch('topics', queryset=regular_topics_qs))
            .order_by('order', 'id')
        )
        if active_tag:
            modules = modules.filter(university_tags__icontains=active_tag)

        error_topics = (
            Topic.objects.filter(
                module__language=active_language,
                content_type=Topic.ContentType.ERROR_DECODER,
            )
            .select_related('module')
            .order_by('order', 'id')
        )
        first_topic = (
            Topic.objects.filter(module__language=active_language)
            .exclude(content_type=Topic.ContentType.ERROR_DECODER)
            .order_by('module__order', 'order', 'id')
            .first()
        )

    # Quick-start summary cards for C, C++, and DSA
    quick_start_tracks = []
    for lg in Language.objects.order_by('order', 'id'):
        topic_qs = Topic.objects.filter(module__language=lg)
        first_lg_topic = (
            topic_qs.exclude(content_type=Topic.ContentType.ERROR_DECODER)
            .order_by('module__order', 'order', 'id')
            .first()
        )
        quick_start_tracks.append({
            'language': lg,
            'topic_count': topic_qs.count(),
            'module_count': lg.modules.exclude(slug__icontains='common-errors').count(),
            'first_topic': first_lg_topic,
        })

    lang_label = active_language.name if active_language else "C, C++ & DSA"
    context = {
        'modules': modules,
        'error_topics': error_topics,
        'first_topic': first_topic,
        'quick_start_tracks': quick_start_tracks,
        'interview_must_count': Topic.objects.filter(is_interview_must=True).count(),
        'seo_title': f"CodeBujho — Visual {lang_label} & Memory Box Visualizer",
        'seo_description': (
            "Master C, C++, and DSA visually with CodeBujho: live interactive dry-run animations, "
            "custom sorting/searching sandbox, Top 50 Placement Sheet, English & সহজ বাংলা guides."
        ),
    }
    return render(request, 'tutorials/home.html', context)


@cache_page(60 * 15)
def topic_detail(request, slug):
    """Interactive visual learning workspace with JSON-LD SEO schema, progress toggle, and custom sandbox."""
    topic = get_object_or_404(Topic.objects.select_related('module', 'module__language'), slug=slug)
    lang = topic.module.language
    request.session['active_lang'] = lang.slug

    ordered_topics = list(
        Topic.objects.filter(module__language=lang)
        .select_related('module')
        .order_by('module__order', 'order', 'id')
        .only('id', 'title', 'slug', 'content_type', 'difficulty', 'module__order', 'module__title')
    )
    prev_topic = None
    next_topic = None
    for idx, item in enumerate(ordered_topics):
        if item.id == topic.id:
            if idx > 0:
                prev_topic = ordered_topics[idx - 1]
            if idx + 1 < len(ordered_topics):
                next_topic = ordered_topics[idx + 1]
            break

    exclude_ids = {topic.id}
    if prev_topic:
        exclude_ids.add(prev_topic.id)
    if next_topic:
        exclude_ids.add(next_topic.id)
    same_mod_candidates = [t for t in ordered_topics if t.id not in exclude_ids and t.module_id == topic.module_id]
    other_mod_candidates = [t for t in ordered_topics if t.id not in exclude_ids and t.module_id != topic.module_id]
    related_topics = (same_mod_candidates + other_mod_candidates)[:3]
    if len(related_topics) < 3:
        fallback = [t for t in ordered_topics if t.id != topic.id and t not in related_topics]
        related_topics = (related_topics + fallback)[:3]

    viva_list = topic.get_parsed_viva_questions()
    canonical_url = request.build_absolute_uri(topic.get_absolute_url())

    tech_article_schema = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": topic.title,
        "description": topic.get_seo_description(),
        "articleSection": f"{lang.name} - {topic.module.title}",
        "proficiencyLevel": topic.difficulty,
        "programmingLanguage": "C++" if lang.slug == "cpp" else ("C / C++" if lang.slug == "dsa" else "C"),
        "datePublished": topic.created_at.isoformat(),
        "dateModified": topic.updated_at.isoformat(),
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": canonical_url,
        },
        "author": {
            "@type": "Organization",
            "name": "CodeBujho",
        },
        "publisher": {
            "@type": "Organization",
            "name": "CodeBujho",
        },
    }

    faq_schema = None
    if viva_list:
        faq_schema = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": qa["question"],
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": qa["answer"],
                    },
                }
                for qa in viva_list
                if qa.get("question") and qa.get("answer")
            ],
        }

    context = {
        'topic': topic,
        'topic_language': lang,
        'active_topic_id': topic.id,
        'active_module_id': topic.module_id,
        'prev_topic': prev_topic,
        'next_topic': next_topic,
        'related_topics': related_topics,
        'viva_list': viva_list,
        'sandbox_mode': _detect_sandbox_mode(topic.slug),
        'show_pointer_addresses': _is_pointer_or_linked_list_topic(topic),
        'tech_article_jsonld': _safe_json_ld(tech_article_schema),
        'faq_jsonld': _safe_json_ld(faq_schema) if faq_schema else '',
        'seo_title': topic.get_seo_title(),
        'seo_description': topic.get_seo_description(),
        'og_type': 'article',
    }
    return render(request, 'tutorials/topic_detail.html', context)


def placement_sheet(request):
    """Dedicated Top 50 Placement & Interview Sheet grouped by track with difficulty & progress checkboxes."""
    must_topics = list(
        Topic.objects.filter(is_interview_must=True)
        .select_related('module', 'module__language')
        .order_by('module__language__order', 'module__order', 'order', 'id')
    )

    grouped_tracks = []
    track_map = {}
    for t in must_topics:
        lg = t.module.language
        if lg.slug not in track_map:
            entry = {'language': lg, 'topics': []}
            track_map[lg.slug] = entry
            grouped_tracks.append(entry)
        track_map[lg.slug]['topics'].append(t)

    easy_count = sum(1 for t in must_topics if t.difficulty == Topic.Difficulty.EASY)
    medium_count = sum(1 for t in must_topics if t.difficulty == Topic.Difficulty.MEDIUM)
    hard_count = sum(1 for t in must_topics if t.difficulty == Topic.Difficulty.HARD)

    context = {
        'grouped_tracks': grouped_tracks,
        'total_must': len(must_topics),
        'easy_count': easy_count,
        'medium_count': medium_count,
        'hard_count': hard_count,
        'seo_title': 'Top 50 Placement & Interview Sheet (C, C++ & DSA) | CodeBujho',
        'seo_description': (
            'Curated Top 50 placement and coding interview sheet covering C pointers, C++ OOP/STL, '
            'sorting, binary search, linked lists, trees, and BFS/DFS with live progress tracking.'
        ),
    }
    return render(request, 'tutorials/placement_sheet.html', context)


def search_topics(request):
    """Full search page across C, C++, and DSA Concepts, Lab Programs, and Error Decoders."""
    query = request.GET.get('q', '').strip()
    results = Topic.objects.none()
    if query:
        results = (
            Topic.objects.select_related('module', 'module__language')
            .filter(
                Q(title__icontains=query)
                | Q(module__title__icontains=query)
                | Q(module__language__name__icontains=query)
                | Q(english_explanation__icontains=query)
                | Q(bengali_explanation__icontains=query)
                | Q(code_snippet__icontains=query)
            )
            .order_by('module__language__order', 'module__order', 'order', 'id')
        )

    context = {
        'query': query,
        'results': results,
        'seo_title': f"Search: {query} | CodeBujho" if query else "Search C, C++ & DSA Tutorials | CodeBujho",
        'seo_description': "Search visual C, C++, and DSA tutorials, RAM pointer diagrams, sorting/searching animations, and error decoders.",
    }
    return render(request, 'tutorials/search.html', context)


def search_api(request):
    """Fast JSON search endpoint for the navbar instant search dropdown."""
    query = request.GET.get('q', '').strip()
    if len(query) < 2:
        return JsonResponse({'results': []})

    matches = (
        Topic.objects.select_related('module', 'module__language')
        .filter(
            Q(title__icontains=query)
            | Q(module__title__icontains=query)
            | Q(module__language__name__icontains=query)
            | Q(code_snippet__icontains=query)
        )
        .order_by('module__language__order', 'module__order', 'order', 'id')[:10]
    )

    payload = [
        {
            'title': item.title,
            'slug': item.slug,
            'url': item.get_absolute_url(),
            'module': item.module.title,
            'language_slug': item.module.language.slug,
            'language_name': 'C++' if item.module.language.slug == 'cpp' else ('DSA' if item.module.language.slug == 'dsa' else 'C'),
            'content_type': item.content_type,
        }
        for item in matches
    ]
    return JsonResponse({'results': payload})


@require_POST
def request_topic(request):
    """Allow students to submit new program/topic requests without login (honeypot + rate limited)."""
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'

    # 1. CSS Honeypot check (`website_url`): bots filling hidden fields are silently rejected
    honeypot = request.POST.get('website_url', '').strip()
    if honeypot:
        if is_ajax:
            return JsonResponse({'ok': True, 'message': 'Thank you! Your request has been queued.'})
        messages.success(request, 'Thank you! Your program request has been received.')
        return redirect(request.META.get('HTTP_REFERER', reverse('tutorials:home')))

    # 2. Session-based rate limiting: max 2 requests every 10 minutes (600s)
    now_ts = time.time()
    recent_timestamps = [
        float(ts)
        for ts in request.session.get('topic_request_timestamps', [])
        if isinstance(ts, (int, float)) and (now_ts - float(ts)) < 600
    ]
    if len(recent_timestamps) >= 2:
        err_msg = 'Rate limit reached: you can submit at most 2 program requests every 10 minutes.'
        if is_ajax:
            return JsonResponse({'ok': False, 'error': err_msg}, status=429)
        messages.error(request, err_msg)
        return redirect(request.META.get('HTTP_REFERER', reverse('tutorials:home')))

    # 3. Strict input & choice validation
    raw_topic = request.POST.get('topic_name', '').strip()
    topic_name = ' '.join(raw_topic.split())
    language_choice = request.POST.get('language_choice', TopicRequest.LanguageChoice.C).strip()
    valid_choices = {choice[0] for choice in TopicRequest.LanguageChoice.choices}
    if language_choice not in valid_choices:
        if is_ajax:
            return JsonResponse({'ok': False, 'error': 'Please choose a valid language track.'}, status=400)
        messages.error(request, 'Please choose a valid language track.')
        return redirect(request.META.get('HTTP_REFERER', reverse('tutorials:home')))

    if len(topic_name) < 3 or len(topic_name) > 120:
        err_msg = 'Topic name must be between 3 and 120 characters.'
        if is_ajax:
            return JsonResponse({'ok': False, 'error': err_msg}, status=400)
        messages.error(request, err_msg)
        return redirect(request.META.get('HTTP_REFERER', reverse('tutorials:home')))

    TopicRequest.objects.create(
        topic_name=topic_name,
        language_choice=language_choice,
    )

    recent_timestamps.append(now_ts)
    request.session['topic_request_timestamps'] = recent_timestamps
    request.session.modified = True

    if is_ajax:
        return JsonResponse({
            'ok': True,
            'message': f'Request received! "{topic_name}" ({language_choice}) has been added to our syllabus queue.',
        })

    messages.success(
        request,
        f'Thank you! Your request for "{topic_name}" ({language_choice}) has been received.',
    )
    return redirect(request.META.get('HTTP_REFERER', reverse('tutorials:home')))


def about_page(request):
    return render(
        request,
        'pages/about.html',
        {
            'seo_title': 'About Us | CodeBujho',
            'seo_description': 'Learn about CodeBujho and our mission to teach C, C++, and DSA visually through interactive dry-run diagrams.',
        },
    )


def contact_page(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        if name and email and subject and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message_text,
            )
            messages.success(
                request,
                'Thank you for reaching out! Your message has been received and our team will respond shortly.',
            )
            return redirect('tutorials:contact')
        messages.error(request, 'Please fill in all fields before submitting the form.')

    return render(
        request,
        'pages/contact.html',
        {
            'seo_title': 'Contact Us | CodeBujho',
            'seo_description': 'Contact CodeBujho for syllabus requests, bug reports, or college lab program suggestions.',
        },
    )


def privacy_policy_page(request):
    return render(
        request,
        'pages/privacy_policy.html',
        {
            'seo_title': 'Privacy Policy | CodeBujho',
            'seo_description': 'Privacy Policy for CodeBujho including cookie usage, analytics, and advertising disclosures.',
        },
    )


def disclaimer_page(request):
    return render(
        request,
        'pages/disclaimer.html',
        {
            'seo_title': 'Disclaimer | CodeBujho',
            'seo_description': 'Educational disclaimer for CodeBujho visual C, C++, and DSA programming tutorials.',
        },
    )


def terms_page(request):
    return render(
        request,
        'pages/terms.html',
        {
            'seo_title': 'Terms & Conditions | CodeBujho',
            'seo_description': 'Terms and Conditions for using CodeBujho C, C++, and DSA visual tutorials.',
        },
    )


def robots_txt(request):
    sitemap_url = request.build_absolute_uri(reverse('django.contrib.sitemaps.views.sitemap'))
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        f"Sitemap: {sitemap_url}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


def ads_txt(request):
    """Serve dynamic /ads.txt content configured via settings.ADS_TXT_CONTENT."""
    content = getattr(
        settings,
        'ADS_TXT_CONTENT',
        '# CodeBujho ads.txt placeholder\n',
    )
    return HttpResponse(content, content_type="text/plain")
