from django.contrib import admin
from .models import ContactMessage, Language, Module, Topic, TopicRequest


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('order', 'name', 'slug', 'module_count')
    list_display_links = ('name',)
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}

    def module_count(self, obj):
        return obj.modules.count()

    module_count.short_description = "Modules"


class TopicInline(admin.StackedInline):
    model = Topic
    extra = 0
    fields = ('order', 'title', 'slug', 'content_type', 'is_premium')
    prepopulated_fields = {'slug': ('title',)}
    show_change_link = True


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('order', 'title', 'language', 'university_tags', 'topic_count')
    list_display_links = ('title',)
    list_filter = ('language',)
    list_editable = ('order',)
    search_fields = ('title', 'description', 'university_tags')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('language__order', 'order', 'id')
    inlines = [TopicInline]

    def topic_count(self, obj):
        return obj.topics.count()

    topic_count.short_description = "Topics"


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'module', 'content_type', 'difficulty', 'is_interview_must', 'order', 'is_premium', 'updated_at')
    list_filter = ('module__language', 'module', 'content_type', 'difficulty', 'is_interview_must', 'is_premium')
    list_editable = ('order', 'difficulty', 'is_interview_must', 'is_premium')
    search_fields = ('title', 'slug', 'english_explanation', 'bengali_explanation', 'code_snippet')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('module__language__order', 'module__order', 'order', 'id')
    save_on_top = True

    fieldsets = (
        (
            "Core Syllabus Metadata",
            {
                "fields": (
                    'module',
                    'title',
                    'slug',
                    ('content_type', 'difficulty', 'order'),
                    ('is_interview_must', 'is_premium'),
                    'meta_description',
                )
            },
        ),
        (
            "Bilingual Explanations (SEO & সহজ বাংলা)",
            {
                "fields": ('english_explanation', 'bengali_explanation'),
                "description": "Write 350+ words in English for Google SEO, plus a concise সহজ বাংলা summary.",
            },
        ),
        (
            "Code & Interactive RAM X-Ray Visualizer",
            {
                "fields": ('code_snippet', 'visual_config_json'),
            },
        ),
        (
            "Output Prediction Quiz, Bug Challenge & Viva Q&A",
            {
                "fields": ('quiz_json', 'bug_challenge_json', 'viva_questions'),
            },
        ),
    )


@admin.register(TopicRequest)
class TopicRequestAdmin(admin.ModelAdmin):
    list_display = ('topic_name', 'language_choice', 'created_at')
    list_filter = ('language_choice',)
    search_fields = ('topic_name',)
    readonly_fields = ('topic_name', 'language_choice', 'created_at')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')


admin.site.site_header = "CodeBujho Administration"
admin.site.site_title = "CodeBujho Admin"
admin.site.index_title = "Manage C & C++ Syllabus, RAM Visualizers & Quizzes"
