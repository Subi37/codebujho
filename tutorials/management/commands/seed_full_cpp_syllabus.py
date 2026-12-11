from django.core.management.base import BaseCommand
from django.db import transaction
from tutorials.management.syllabus_data.helpers import enrich_topic_explanations
from tutorials.management.syllabus_data.bug_challenges import BUG_CHALLENGES
from tutorials.management.syllabus_data.cpp_errors import CPP_ERROR_MODULE
from tutorials.management.syllabus_data.cpp_modules_1_2 import CPP_MODULES_1_2
from tutorials.management.syllabus_data.cpp_modules_3_4 import CPP_MODULES_3_4
from tutorials.management.syllabus_data.cpp_modules_5_6 import CPP_MODULES_5_6
from tutorials.management.syllabus_data.cpp_modules_7_8 import CPP_MODULES_7_8
from tutorials.models import Language, Module, Topic

CPP_INTERVIEW_META = {
    "cpp-references-vs-pointers": (True, "Easy"),
    "cpp-function-overloading-default-args": (True, "Easy"),
    "cpp-class-and-object-ram-layout": (True, "Easy"),
    "cpp-access-specifiers-encapsulation": (True, "Easy"),
    "cpp-constructors-and-destructors": (True, "Medium"),
    "cpp-this-pointer-and-static-members": (True, "Medium"),
    "cpp-single-multilevel-inheritance": (True, "Medium"),
    "cpp-operator-overloading": (True, "Medium"),
    "cpp-virtual-functions-runtime-polymorphism": (True, "Hard"),
    "cpp-abstract-classes-pure-virtual": (True, "Medium"),
    "cpp-new-delete-vs-malloc-free": (True, "Medium"),
    "cpp-raii-and-unique-ptr": (True, "Hard"),
    "cpp-std-vector-dynamic-resizing": (True, "Medium"),
    "cpp-std-map-and-unordered-map": (True, "Medium"),
    "cpp-std-priority-queue-heap": (True, "Medium"),
    "cpp-move-semantics-lvalue-rvalue": (True, "Hard"),
}


class Command(BaseCommand):
    help = "Seed the full C++ Programming syllabus (8 modules / 32 topics + 4 Common C++ Errors Decoder) for CodeXRay Lab."

    @transaction.atomic
    def handle(self, *args, **options):
        cpp_lang, _ = Language.objects.update_or_create(
            slug="cpp",
            defaults={
                "name": "C++ Programming",
                "order": 2,
                "description": "Master OOP, constructors, virtual functions, templates, RAII smart pointers, STL vectors/maps, and C++ error decoding visually.",
            },
        )

        all_modules = (
            CPP_MODULES_1_2
            + CPP_MODULES_3_4
            + CPP_MODULES_5_6
            + CPP_MODULES_7_8
            + [CPP_ERROR_MODULE]
        )
        total_topics = 0

        for mod_data in all_modules:
            module_obj, _ = Module.objects.update_or_create(
                slug=mod_data["slug"],
                defaults={
                    "language": cpp_lang,
                    "title": mod_data["title"],
                    "order": mod_data["order"],
                    "description": mod_data["description"],
                    "university_tags": mod_data.get(
                        "university_tags", "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma"
                    ),
                },
            )

            for topic_data in mod_data["topics"]:
                slug = topic_data["slug"]
                is_must, diff = CPP_INTERVIEW_META.get(slug, (False, "Medium" if topic_data["content_type"] == "Error Decoder" else "Easy"))
                en_html, bn_html = enrich_topic_explanations(topic_data, "C++")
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
                        "code_snippet": topic_data["code_snippet"],
                        "visual_config_json": topic_data["visual_config_json"],
                        "quiz_json": topic_data.get("quiz_json", []),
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
                f"Successfully seeded C++ Programming: {len(all_modules)} modules and {total_topics} topics (including 4 Error Decoders)!"
            )
        )
