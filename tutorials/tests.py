import json
import re
from django.core.cache import cache
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from tutorials.models import ContactMessage, Language, Module, Topic, TopicRequest


class CodeBujhoPlatformTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_full_c_syllabus')
        call_command('seed_full_cpp_syllabus')
        call_command('seed_full_dsa_syllabus')

    def setUp(self):
        cache.clear()

    def test_all_languages_modules_topics_and_interview_flags(self):
        self.assertEqual(Language.objects.count(), 3)
        self.assertEqual(Module.objects.count(), 22)
        self.assertEqual(Topic.objects.count(), 88)
        self.assertEqual(Topic.objects.filter(content_type='Error Decoder').count(), 8)
        self.assertEqual(Topic.objects.filter(is_interview_must=True).count(), 50)

        # Idempotent re-run
        call_command('seed_full_c_syllabus')
        call_command('seed_full_cpp_syllabus')
        call_command('seed_full_dsa_syllabus')
        self.assertEqual(Language.objects.count(), 3)
        self.assertEqual(Module.objects.count(), 22)
        self.assertEqual(Topic.objects.count(), 88)
        self.assertEqual(Topic.objects.filter(is_interview_must=True).count(), 50)

    def test_all_88_topics_quality_quizzes_steps_routes_and_jsonld(self):
        ld_pattern = re.compile(
            r'<script type="application/ld\+json">(.*?)</script>',
            re.DOTALL,
        )
        for topic in Topic.objects.select_related('module', 'module__language').all():
            en_words = len(re.sub(r'<[^>]+>', ' ', topic.english_explanation).split())
            bn_words = len(re.sub(r'<[^>]+>', ' ', topic.bengali_explanation).split())
            self.assertGreaterEqual(en_words, 350, f"Low EN word count on {topic.slug}: {en_words}")
            self.assertGreaterEqual(bn_words, 95, f"Low BN word count on {topic.slug}: {bn_words}")
            self.assertEqual(len(topic.viva_questions), 3, f"Expected 3 viva Qs on {topic.slug}")
            self.assertEqual(len(topic.quiz_json), 3, f"Expected 3 quiz MCQs on {topic.slug}")

            steps = topic.visual_config_json.get('steps', [])
            self.assertGreaterEqual(len(steps), 2, f"Too few visualizer steps on {topic.slug}")
            num_lines = len(topic.code_snippet.splitlines())
            for st in steps:
                self.assertIn('active_line', st)
                self.assertIn('ram_blocks', st)
                self.assertIn('console_output', st)
                self.assertLessEqual(st['active_line'], num_lines, f"Line out of range in {topic.slug}")

            res = self.client.get(topic.get_absolute_url())
            self.assertEqual(res.status_code, 200, f"HTTP failure on {topic.slug}")
            body = res.content.decode('utf-8')
            schemas = [json.loads(raw) for raw in ld_pattern.findall(body)]
            schema_types = {obj.get('@type') for obj in schemas}
            self.assertIn('TechArticle', schema_types, f"Missing TechArticle JSON-LD on {topic.slug}")
            self.assertIn('FAQPage', schema_types, f"Missing FAQPage JSON-LD on {topic.slug}")

    def test_public_pages_language_switcher_placement_sheet_and_seo(self):
        for url in [
            reverse('tutorials:home'),
            reverse('tutorials:home') + '?lang=cpp',
            reverse('tutorials:home') + '?lang=dsa',
            reverse('tutorials:home') + '?lang=c&tag=MAKAUT+1st%2F2nd+Sem',
            reverse('tutorials:placement_sheet'),
            reverse('tutorials:search'),
            reverse('tutorials:about'),
            reverse('tutorials:contact'),
            reverse('tutorials:privacy_policy'),
            reverse('tutorials:disclaimer'),
            reverse('tutorials:terms'),
            reverse('django.contrib.sitemaps.views.sitemap'),
            reverse('robots_txt'),
        ]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, f"Failed on {url}")

        home_res = self.client.get(reverse('tutorials:home'))
        self.assertContains(home_res, 'id="hero-mini-demo"')
        self.assertContains(home_res, 'id="big-o-cheatsheet"')
        self.assertContains(home_res, 'C Programming')
        self.assertContains(home_res, 'C++ Programming')
        self.assertContains(home_res, '>DSA<')

        cpp_home = self.client.get(reverse('tutorials:home') + '?lang=cpp')
        self.assertContains(cpp_home, 'std::vector Dynamic Resizing')
        self.assertContains(cpp_home, 'Common C++ Programming Errors Decoder')

        dsa_home = self.client.get(reverse('tutorials:home') + '?lang=dsa')
        self.assertContains(dsa_home, 'Bubble Sort Visualized')
        self.assertContains(dsa_home, 'Breadth-First Search (BFS) with Queue')

        sheet_res = self.client.get(reverse('tutorials:placement_sheet'))
        self.assertContains(sheet_res, 'Top 50 Placement')
        self.assertContains(sheet_res, 'data-sheet-row')
        self.assertContains(sheet_res, 'dsa-binary-search')
        self.assertNotContains(sheet_res, 'id="ad-space-below-content"')

        home_res_ads_off = self.client.get(reverse('tutorials:home'))
        self.assertNotContains(home_res_ads_off, 'id="ad-space-below-content"')

        sitemap_res = self.client.get(reverse('django.contrib.sitemaps.views.sitemap'))
        self.assertContains(sitemap_res, 'CodeBujho')
        self.assertContains(sitemap_res, '/placement-sheet/')
        self.assertContains(sitemap_res, '/topic/dsa-bubble-sort/')

        robots_res = self.client.get(reverse('robots_txt'))
        self.assertContains(robots_res, 'Sitemap:')

        ads_res = self.client.get(reverse('ads_txt'))
        self.assertEqual(ads_res.status_code, 200)
        self.assertTrue(ads_res['Content-Type'].startswith('text/plain'))
        self.assertContains(ads_res, 'CodeBujho')

        with override_settings(ADS_TXT_CONTENT='google.com, pub-1234567890, DIRECT, f08c47fec0942fa0'):
            ads_override = self.client.get(reverse('ads_txt'))
            self.assertContains(ads_override, 'google.com, pub-1234567890, DIRECT, f08c47fec0942fa0')

        not_found_res = self.client.get('/topic/does-not-exist-anywhere-404/')
        self.assertEqual(not_found_res.status_code, 404)
        self.assertContains(not_found_res, 'Error 0x404', status_code=404)
        self.assertContains(not_found_res, '?lang=c', status_code=404)
        self.assertContains(not_found_res, '?lang=cpp', status_code=404)
        self.assertContains(not_found_res, '?lang=dsa', status_code=404)

    def test_topic_detail_progress_and_custom_sandbox(self):
        topic = Topic.objects.get(slug='cpp-std-vector-dynamic-resizing')
        response = self.client.get(topic.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'CodeBujho')
        self.assertContains(response, 'id="brand-logo-svg"')
        self.assertContains(response, 'Visual Memory Boxes')
        self.assertContains(response, 'Predict the Output')
        self.assertContains(response, 'Share on WhatsApp')
        self.assertContains(response, 'id="mark-completed-btn"')
        self.assertContains(response, 'id="sidebar-progress-box"')
        self.assertContains(response, 'id="navbar-streak-badge"')
        self.assertContains(response, 'id="navbar-progress-pill"')
        self.assertContains(response, 'id="focus-mode-btn"')
        self.assertContains(response, 'id="dry-run-toggle-btn"')
        self.assertContains(response, 'id="dry-run-tbody"')
        self.assertContains(response, 'id="viz-explanation-banner"')
        self.assertContains(response, 'id="viz-listen-btn"')
        self.assertContains(response, 'id="bug-challenge-section"')
        self.assertContains(response, 'id="bug-code-editor"')
        self.assertContains(response, 'id="orb-fx-layer"')
        self.assertContains(response, 'data-show-addresses="false"')
        self.assertContains(
            response,
            'CodeBujho is an independent educational visual learning platform and is not officially affiliated with or endorsed by MAKAUT or any university.',
        )
        self.assertContains(response, 'CodeBujho. All rights reserved.')
        self.assertContains(response, 'id="cookie-privacy-banner"')
        self.assertContains(response, 'id="cookie-consent-accept"')
        self.assertContains(response, 'id="related-visual-topics"')
        self.assertContains(response, 'data-related-topic', count=3)
        self.assertContains(response, '<h3 class="m-0">')
        self.assertContains(response, '<p class="m-0">')

        about_res = self.client.get(reverse('tutorials:about'))
        self.assertContains(about_res, 'codebujho.in')
        self.assertContains(about_res, 'Subinoy Das')
        self.assertContains(about_res, 'West Bengal, India')

        contact_res = self.client.get(reverse('tutorials:contact'))
        self.assertContains(contact_res, 'codebujho.in')
        self.assertContains(contact_res, 'mailto:subinoydas143@gmail.com')

        privacy_res = self.client.get(reverse('tutorials:privacy_policy'))
        self.assertContains(privacy_res, 'codebujho.in')
        self.assertContains(privacy_res, 'subinoydas143@gmail.com')

        terms_res = self.client.get(reverse('tutorials:terms'))
        self.assertContains(terms_res, 'codebujho.in')
        self.assertContains(terms_res, 'subinoydas143@gmail.com')

        disc_res = self.client.get(reverse('tutorials:disclaimer'))
        self.assertContains(disc_res, 'codebujho.in')
        self.assertContains(disc_res, 'Subinoy Das')
        # Empty AdSense boxes must be hidden when ENABLE_ADS = False (default)
        self.assertNotContains(response, 'id="ad-space-sidebar"')
        self.assertNotContains(response, 'id="ad-space-below-content"')
        self.assertNotContains(response, 'id="live-watch-card"')
        self.assertNotContains(response, 'id="custom-sandbox-panel"')
        # Verify @cache_page(60 * 15) sets max-age=900
        self.assertIn('max-age=900', response.get('Cache-Control', ''))

        # Enabling ENABLE_ADS reveals clean ad slots immediately
        cache.clear()
        with override_settings(ENABLE_ADS=True):
            ads_res = self.client.get(topic.get_absolute_url())
            self.assertContains(ads_res, 'id="ad-space-sidebar"')
            self.assertContains(ads_res, 'id="ad-space-below-content"')

        # Sitemap should also emit max-age=900 from @cache_page(60 * 15)
        sm_res = self.client.get(reverse('django.contrib.sitemaps.views.sitemap'))
        self.assertIn('max-age=900', sm_res.get('Cache-Control', ''))

        # Verify Pointer & Linked List topics enable hex addresses + SVG arrows
        ptr_topic = Topic.objects.get(slug='swapping-two-numbers-using-pointers')
        ptr_res = self.client.get(ptr_topic.get_absolute_url())
        self.assertContains(ptr_res, 'data-show-addresses="true"')
        self.assertContains(ptr_res, 'RAM Memory X-Ray View')
        self.assertTrue(bool(ptr_topic.bug_challenge_json.get('broken_code')))

        ll_topic = Topic.objects.get(slug='dsa-reverse-linked-list')
        ll_res = self.client.get(ll_topic.get_absolute_url())
        self.assertContains(ll_res, 'data-show-addresses="true"')

        # Verify Basic Loop / Variable topics hide addresses
        loop_topic = Topic.objects.get(slug='for-loop-dry-run')
        loop_res = self.client.get(loop_topic.get_absolute_url())
        self.assertContains(loop_res, 'data-show-addresses="false"')

        self.assertGreaterEqual(
            Topic.objects.exclude(bug_challenge_json={}).count(),
            20,
            'Expected curated bug challenges seeded across C, C++, and DSA',
        )

        for slug, expected_mode in [
            ('dsa-bubble-sort', 'bubble'),
            ('dsa-selection-sort', 'selection'),
            ('dsa-insertion-sort', 'insertion'),
            ('linear-search-program', 'linear'),
            ('dsa-binary-search', 'binary'),
        ]:
            t = Topic.objects.get(slug=slug)
            res = self.client.get(t.get_absolute_url())
            self.assertContains(res, f'data-sandbox-mode="{expected_mode}"')

    def test_cloud_deployment_readiness(self):
        from django.conf import settings

        self.assertIn('whitenoise.middleware.WhiteNoiseMiddleware', settings.MIDDLEWARE)
        self.assertTrue(str(settings.STATIC_ROOT).endswith('staticfiles'))
        self.assertFalse(settings.ENABLE_ADS)
        self.assertTrue(settings.SECURE_BROWSER_XSS_FILTER)
        self.assertEqual(settings.X_FRAME_OPTIONS, 'DENY')
        self.assertTrue(settings.SECURE_CONTENT_TYPE_NOSNIFF)
        for host in ('localhost', '127.0.0.1', 'codebujho.in', 'www.codebujho.in', '.onrender.com'):
            self.assertIn(host, settings.ALLOWED_HOSTS)
        for origin in ('https://codebujho.in', 'https://www.codebujho.in'):
            self.assertIn(origin, settings.CSRF_TRUSTED_ORIGINS)

        base_dir = settings.BASE_DIR
        procfile = (base_dir / 'Procfile').read_text(encoding='utf-8')
        build_sh = (base_dir / 'build.sh').read_text(encoding='utf-8')
        reqs = (base_dir / 'requirements.txt').read_text(encoding='utf-8')

        self.assertIn('web: gunicorn core.wsgi --log-file -', procfile)
        self.assertIn(
            'pip install -r requirements.txt && python manage.py migrate && python manage.py seed_full_c_syllabus && python manage.py seed_full_cpp_syllabus && python manage.py seed_full_dsa_syllabus && python manage.py collectstatic --noinput',
            build_sh,
        )
        for pkg in ('Django', 'gunicorn', 'whitenoise', 'dj-database-url'):
            self.assertIn(pkg, reqs)

    def test_search_api_and_topic_request_spam_protection(self):
        api_res = self.client.get(reverse('tutorials:search_api'), {'q': 'vector'})
        self.assertEqual(api_res.status_code, 200)
        results = api_res.json()['results']
        self.assertTrue(any(r['language_slug'] == 'cpp' for r in results))

        dsa_api = self.client.get(reverse('tutorials:search_api'), {'q': 'bubble'})
        self.assertEqual(dsa_api.status_code, 200)
        self.assertTrue(any(r['language_slug'] == 'dsa' for r in dsa_api.json()['results']))

        # Honeypot (website_url) filled by bot -> silently rejected without saving
        bot_res = self.client.post(
            reverse('tutorials:request_topic'),
            {'topic_name': 'Spam Bot Program', 'language_choice': 'DSA', 'website_url': 'http://spam.example'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(bot_res.status_code, 200)
        self.assertTrue(bot_res.json()['ok'])
        self.assertEqual(TopicRequest.objects.count(), 0)

        # Too long (>120 chars) -> blocked (400), not saved
        long_res = self.client.post(
            reverse('tutorials:request_topic'),
            {'topic_name': 'X' * 125, 'language_choice': 'DSA'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(long_res.status_code, 400)
        self.assertEqual(TopicRequest.objects.count(), 0)

        # Up to 2 valid requests allowed in 10-minute session window
        req_1 = self.client.post(
            reverse('tutorials:request_topic'),
            {'topic_name': 'Dijkstra Shortest Path', 'language_choice': 'DSA'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(req_1.status_code, 200)
        self.assertTrue(req_1.json()['ok'])

        req_2 = self.client.post(
            reverse('tutorials:request_topic'),
            {'topic_name': 'Topological Sort Graph', 'language_choice': 'DSA'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(req_2.status_code, 200)
        self.assertEqual(TopicRequest.objects.count(), 2)

        # 3rd request within 10 minutes -> rate limited (HTTP 429)
        req_3 = self.client.post(
            reverse('tutorials:request_topic'),
            {'topic_name': 'Segment Tree Range Sum', 'language_choice': 'DSA'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(req_3.status_code, 429)
        self.assertFalse(req_3.json()['ok'])
        self.assertEqual(TopicRequest.objects.count(), 2)

    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse('tutorials:contact'),
            {
                'name': 'Ananya Das',
                'email': 'ananya@makaut.edu',
                'subject': 'C++ STL Request',
                'message': 'Great RAM visualizer!',
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)
