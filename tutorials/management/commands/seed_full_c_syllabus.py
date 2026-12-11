from django.core.management.base import BaseCommand
from django.db import transaction
from tutorials.management.syllabus_data.helpers import enrich_topic_explanations
from tutorials.management.syllabus_data.bug_challenges import BUG_CHALLENGES
from tutorials.management.syllabus_data.c_quizzes_and_errors import (
    C_ERROR_MODULE,
    C_MODULE_TAGS,
    C_QUIZZES,
)
from tutorials.management.syllabus_data.modules_1_2 import MODULES_1_2
from tutorials.management.syllabus_data.modules_3_4 import MODULES_3_4
from tutorials.management.syllabus_data.modules_5_6 import MODULES_5_6
from tutorials.management.syllabus_data.modules_7_8 import MODULES_7_8
from tutorials.models import Language, Module, Topic

C_INTERVIEW_META = {
    "c-compilation-process": (True, "Easy"),
    "variables-and-data-types": (True, "Easy"),
    "ternary-and-bitwise-operators": (True, "Medium"),
    "for-loop-dry-run": (True, "Easy"),
    "while-loop-reverse-number": (True, "Easy"),
    "1d-arrays-contiguous-ram-memory": (True, "Easy"),
    "linear-search-program": (True, "Easy"),
    "strings-and-null-terminator": (True, "Medium"),
    "call-by-value-vs-call-by-reference": (True, "Medium"),
    "recursion-call-stack-factorial": (True, "Medium"),
    "pointer-basics-address-of": (True, "Medium"),
    "pointer-arithmetic-in-c": (True, "Medium"),
    "pointers-with-arrays": (True, "Medium"),
    "swapping-two-numbers-using-pointers": (True, "Easy"),
    "union-vs-structure-memory-sharing": (True, "Medium"),
    "dynamic-memory-malloc-and-calloc": (True, "Medium"),
    "realloc-and-free-preventing-memory-leaks": (True, "Hard"),
    "c-error-segmentation-fault-null": (True, "Hard"),
}


class Command(BaseCommand):
    help = "Seed the full C Programming syllabus (8 modules / 32 topics + 4 Common C Errors Decoder) for CodeXRay Lab."

    @transaction.atomic
    def handle(self, *args, **options):
        c_lang, _ = Language.objects.update_or_create(
            slug="c",
            defaults={
                "name": "C Programming",
                "order": 1,
                "description": "Master pointers, loops, arrays, structs, dynamic heap memory, and common C crashes visually.",
            },
        )

        # Clean up legacy sample modules if present
        Module.objects.filter(
            slug__in=["basics-and-variables", "pointers-and-loops"]
        ).delete()

        all_modules = MODULES_1_2 + MODULES_3_4 + MODULES_5_6 + MODULES_7_8 + [C_ERROR_MODULE]
        total_topics = 0

        for mod_data in all_modules:
            mod_order = mod_data["order"]
            tags = mod_data.get("university_tags") or C_MODULE_TAGS.get(mod_order, "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma")
            module_obj, _ = Module.objects.update_or_create(
                slug=mod_data["slug"],
                defaults={
                    "language": c_lang,
                    "title": mod_data["title"],
                    "order": mod_order,
                    "description": mod_data["description"],
                    "university_tags": tags,
                },
            )

            for topic_data in mod_data["topics"]:
                slug = topic_data["slug"]
                code = topic_data.get("code_snippet") or topic_data.get("c_code_snippet", "")
                quiz = topic_data.get("quiz_json") or C_QUIZZES.get(slug, [])
                en_html, bn_html = enrich_topic_explanations(topic_data, "C")

                is_must, diff = C_INTERVIEW_META.get(slug, (False, "Easy"))

                Topic.objects.update_or_create(
                    slug=slug,
                    defaults={
                        "module": module_obj,
                        "title": topic_data["title"],
                        "content_type": topic_data["content_type"],
                        "difficulty": diff,
                        "is_interview_must": is_must,
                        "english_explanation": en_html,
                        "bengali_explanation": bn_html,
                        "code_snippet": code,
                        "visual_config_json": topic_data["visual_config_json"],
                        "quiz_json": quiz,
                        "viva_questions": topic_data["viva_questions"],
                        "bug_challenge_json": topic_data.get("bug_challenge_json") or BUG_CHALLENGES.get(slug, {}),
                        "is_premium": False,
                        "order": topic_data["order"],
                        "meta_description": topic_data["meta_description"][:165],
                    },
                )
                total_topics += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded C Programming: {len(all_modules)} modules and {total_topics} topics (including 4 Error Decoders)!"
            )
        )
