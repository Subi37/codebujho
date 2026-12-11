import json
from django.db import models
from django.urls import reverse
from django.utils.html import strip_tags
from django.utils.text import slugify


class Language(models.Model):
    """Supported visual programming language track (e.g., C Programming, C++ Programming)."""

    name = models.CharField(max_length=80)
    slug = models.SlugField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0, db_index=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Programming Language"
        verbose_name_plural = "Programming Languages"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Module(models.Model):
    """Represents a syllabus module belonging to a programming language."""

    language = models.ForeignKey(
        Language,
        on_delete=models.CASCADE,
        related_name='modules',
    )
    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=160, unique=True)
    order = models.PositiveIntegerField(default=0, db_index=True)
    description = models.TextField(
        blank=True,
        help_text="Short overview of this syllabus module for SEO and landing cards.",
    )
    university_tags = models.CharField(
        max_length=200,
        blank=True,
        default="MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
        help_text='Comma-separated syllabus tags (e.g., "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma").',
    )

    class Meta:
        ordering = ['language__order', 'order', 'id']
        verbose_name = "Syllabus Module"
        verbose_name_plural = "Syllabus Modules"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[{self.language.slug.upper()}] {self.order}. {self.title}"


class Topic(models.Model):
    """Represents a visual concept, lab program, or common error decoder lesson."""

    class ContentType(models.TextChoices):
        CONCEPT = 'Concept', 'Concept'
        LAB_PROGRAM = 'Lab Program', 'Lab Program'
        ERROR_DECODER = 'Error Decoder', 'Error Decoder'

    class Difficulty(models.TextChoices):
        EASY = 'Easy', 'Easy'
        MEDIUM = 'Medium', 'Medium'
        HARD = 'Hard', 'Hard'

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name='topics',
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(
        max_length=220,
        unique=True,
        help_text="Unique SEO-friendly URL slug.",
    )
    content_type = models.CharField(
        max_length=20,
        choices=ContentType.choices,
        default=ContentType.CONCEPT,
        db_index=True,
    )
    english_explanation = models.TextField(
        help_text="Rich HTML/text explanation (350+ words recommended for Google SEO & AdSense)."
    )
    bengali_explanation = models.TextField(
        help_text="Simple Bengali (সহজ বাংলা) summary (~120 words)."
    )
    code_snippet = models.TextField(
        help_text="C or C++ source code displayed alongside the RAM Memory X-Ray View."
    )
    visual_config_json = models.JSONField(
        default=dict,
        blank=True,
        help_text='JSON storing step-by-step RAM X-Ray states ("steps", "active_line", "ram_blocks", "console_output").',
    )
    quiz_json = models.JSONField(
        default=list,
        blank=True,
        help_text='JSON list of 3 output-prediction MCQs: [{"question": "...", "options": [...], "correct_index": 0, "explanation": "..."}].',
    )
    viva_questions = models.JSONField(
        default=list,
        blank=True,
        help_text='JSON list of {"question": "...", "answer": "..."} objects for College Lab & Viva Q&A.',
    )
    bug_challenge_json = models.JSONField(
        default=dict,
        blank=True,
        help_text='JSON object {"broken_code": "...", "hint": "...", "expected_fix_substring": "..."} for "Fix This Bug!" challenge.',
    )
    is_premium = models.BooleanField(
        default=False,
        help_text="Future-ready flag; all topics are currently public with no login required.",
    )
    is_interview_must = models.BooleanField(
        default=False,
        db_index=True,
        help_text="Include this topic in the Top 50 Placement & Interview Sheet (/placement-sheet/).",
    )
    difficulty = models.CharField(
        max_length=15,
        choices=Difficulty.choices,
        default=Difficulty.EASY,
        db_index=True,
    )
    order = models.PositiveIntegerField(default=0, db_index=True)
    meta_description = models.CharField(
        max_length=165,
        blank=True,
        help_text="Optional custom SEO meta description (auto-generated if blank).",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['module__language__order', 'module__order', 'order', 'id']
        verbose_name = "Tutorial Topic"
        verbose_name_plural = "Tutorial Topics"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[{self.module.language.slug.upper()} | {self.content_type}] {self.title}"

    @property
    def c_code_snippet(self):
        """Backward-compatible alias for code_snippet."""
        return self.code_snippet

    def get_absolute_url(self):
        return reverse('tutorials:topic_detail', kwargs={'slug': self.slug})

    def get_seo_title(self):
        lang_name = self.module.language.name
        return f"{self.title} | {lang_name} Visual Tutorial - CodeBujho"

    def get_seo_description(self):
        if self.meta_description:
            return self.meta_description.strip()
        clean_text = " ".join(strip_tags(self.english_explanation).split())
        if len(clean_text) <= 155:
            return clean_text
        return clean_text[:152].rsplit(' ', 1)[0] + '...'

    def get_parsed_viva_questions(self):
        """Return viva questions normalized as a list of {'question': ..., 'answer': ...}."""
        data = self.viva_questions
        if isinstance(data, str):
            try:
                data = json.loads(data)
            except (ValueError, TypeError):
                lines = [ln.strip() for ln in data.splitlines() if ln.strip()]
                return [{"question": ln, "answer": ""} for ln in lines]
        if isinstance(data, list):
            normalized = []
            for item in data:
                if isinstance(item, dict) and item.get("question"):
                    normalized.append({
                        "question": str(item.get("question", "")),
                        "answer": str(item.get("answer", "")),
                    })
                elif isinstance(item, str) and item.strip():
                    normalized.append({"question": item.strip(), "answer": ""})
            return normalized
        return []


class TopicRequest(models.Model):
    """Stores student requests for new C or C++ topics/programs (no login required)."""

    class LanguageChoice(models.TextChoices):
        C = 'C Programming', 'C Programming'
        CPP = 'C++ Programming', 'C++ Programming'
        DSA = 'DSA', 'DSA'

    topic_name = models.CharField(max_length=200)
    language_choice = models.CharField(
        max_length=30,
        choices=LanguageChoice.choices,
        default=LanguageChoice.C,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Topic Request"
        verbose_name_plural = "Topic Requests"

    def __str__(self):
        return f"[{self.language_choice}] {self.topic_name}"


class ContactMessage(models.Model):
    """Stores inquiries submitted via the Contact Us page."""

    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.subject} ({self.email})"
