from django.core.management.base import BaseCommand
from django.db import transaction
from tutorials.management.syllabus_data.dsa_modules import DSA_MODULES
from tutorials.management.syllabus_data.helpers import enrich_topic_explanations
from tutorials.management.syllabus_data.bug_challenges import BUG_CHALLENGES
from tutorials.models import Language, Module, Topic


class Command(BaseCommand):
    help = "Seed the DSA (Data Structures & Algorithms) syllabus (4 modules / 16 interview-must topics) for CodeXRay Lab."

    @transaction.atomic
    def handle(self, *args, **options):
        dsa_lang, _ = Language.objects.update_or_create(
            slug="dsa",
            defaults={
                "name": "DSA",
                "order": 3,
                "description": "Master Sorting, Binary Search, Linked Lists, Stacks, Queues, Trees, and BFS/DFS visually for coding interviews.",
            },
        )

        total_topics = 0
        for mod_data in DSA_MODULES:
            module_obj, _ = Module.objects.update_or_create(
                slug=mod_data["slug"],
                defaults={
                    "language": dsa_lang,
                    "title": mod_data["title"],
                    "order": mod_data["order"],
                    "description": mod_data["description"],
                    "university_tags": mod_data.get(
                        "university_tags", "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma"
                    ),
                },
            )

            for topic_data in mod_data["topics"]:
                en_html, bn_html = enrich_topic_explanations(topic_data, "DSA (C/C++)")
                Topic.objects.update_or_create(
                    slug=topic_data["slug"],
                    defaults={
                        "module": module_obj,
                        "title": topic_data["title"],
                        "content_type": topic_data["content_type"],
                        "difficulty": topic_data.get("difficulty", "Easy"),
                        "is_interview_must": topic_data.get("is_interview_must", True),
                        "english_explanation": en_html,
                        "bengali_explanation": bn_html,
                        "code_snippet": topic_data["code_snippet"],
                        "visual_config_json": topic_data["visual_config_json"],
                        "quiz_json": topic_data.get("quiz_json", []),
                        "viva_questions": topic_data["viva_questions"],
                        "bug_challenge_json": topic_data.get("bug_challenge_json") or BUG_CHALLENGES.get(topic_data["slug"], {}),
                        "is_premium": False,
                        "order": topic_data["order"],
                        "meta_description": topic_data["meta_description"][:165],
                    },
                )
                total_topics += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded DSA: {len(DSA_MODULES)} modules and {total_topics} interview-ready topics!"
            )
        )
